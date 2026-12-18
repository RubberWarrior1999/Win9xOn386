"""Conservative all-predecessor symbolic contexts. No partial-path approvals."""
from pathlib import Path
import sys,json,collections,itertools,types,pickle,hashlib,functools
import lea67_audit as A
z3=A.z3;C=A.C;R=A.R;P=A.P;O=A.O
serial=itertools.count();names=A.REG
aliases={r:(n,32,0) for n,r in enumerate(names)}
for n,r in enumerate(names):aliases[r[1:]]=(n,16,0)
for n in range(4):aliases[['al','cl','dl','bl'][n]]=(n,8,0);aliases[['ah','ch','dh','bh'][n]]=(n,8,8)
def fresh(w,why='unknown'):return z3.BitVec(why+'_'+str(next(serial)),w)
def initial():return [fresh(32,n)for n in names],{f:z3.Bool(f+'_'+str(next(serial)))for f in ['CF','ZF','SF','OF','PF']}
def resize(v,w,signed=False):return z3.Extract(w-1,0,v)if v.size()>w else(z3.SignExt if signed else z3.ZeroExt)(w-v.size(),v)if v.size()<w else v
def regread(state,r):
 n,w,sh=aliases[r];return z3.Extract(sh+w-1,sh,state[n])if w<32 else state[n]
def regwrite(state,r,v):
 n,w,sh=aliases[r];v=resize(v,w)
 state[n]=v if w==32 else (state[n]&z3.BitVecVal(~(((1<<w)-1)<<sh)&0xffffffff,32))|(z3.ZeroExt(32-w,v)<<sh)
def operand(i,o,state,w=None):
 bits=w or o.size*8
 if o.type==C.X86_OP_REG:
  r=i.reg_name(o.reg);return resize(regread(state,r),bits)if r in aliases else fresh(bits,'other_register')
 if o.type==C.X86_OP_IMM:return z3.BitVecVal(o.imm,bits)
 return fresh(bits,'successful_memory_read')
def setflags(f,a,b,v,kind,keepcf=False):
 w=v.size();zero=z3.BitVecVal(0,w);sign=lambda x:z3.Extract(w-1,w-1,x)==1
 f.update(ZF=v==zero,SF=sign(v),PF=z3.Not(functools.reduce(z3.Xor,[z3.Extract(n,n,v)==1 for n in range(8)])))
 if kind in ['and','or','xor']:f.update(CF=z3.BoolVal(False),OF=z3.BoolVal(False))
 elif kind in ['add','sub']:
  if not keepcf:f['CF']=z3.ULT(v,a)if kind=='add'else z3.ULT(a,b)
  f['OF']=z3.And(sign(a)==sign(b),sign(v)!=sign(a))if kind=='add'else z3.And(sign(a)!=sign(b),sign(v)!=sign(a))
 else:f.update(CF=z3.Bool('CF_'+str(next(serial))),OF=z3.Bool('OF_'+str(next(serial))))
def step(i,state,f):
 m=i.mnemonic;ops=i.operands
 if i.group(A.capstone.CS_GRP_CALL)or m in ['VxDCall']:
  # Deliberately stronger havoc than the ABI: cannot prove from stale call inputs.
  return initial()
 if not ops:return state,f
 dst=i.reg_name(ops[0].reg)if ops[0].type==C.X86_OP_REG else None;w=ops[0].size*8
 a=operand(i,ops[0],state);b=operand(i,ops[1],state,w)if len(ops)>1 else None;v=None
 if m=='mov'and b is not None:v=b
 elif m in ['movzx','movsx']and len(ops)>1:v=resize(operand(i,ops[1],state),w,m=='movsx')
 elif m=='lea':v=resize(A.expr(i,state),w)
 elif m in ['and','or','xor','add','sub','cmp','test']and b is not None:
  kind={'cmp':'sub','test':'and'}.get(m,m);v=a&b if kind=='and'else a|b if kind=='or'else a^b if kind=='xor'else a+b if kind=='add'else a-b;setflags(f,a,b,v,kind)
  if m in ['cmp','test']:return state,f
 elif m in ['inc','dec']:
  b=z3.BitVecVal(1,w);v=a+b if m=='inc'else a-b;setflags(f,a,b,v,'add'if m=='inc'else'sub',True)
 elif m=='not':v=~a
 elif m=='neg':v=-a;setflags(f,z3.BitVecVal(0,w),a,v,'sub')
 elif m in ['shl','sal','shr','sar']and len(ops)>1 and ops[1].type==C.X86_OP_IMM:
  k=ops[1].imm&31
  if not k:return state,f
  v=a<<k if m in ['shl','sal']else z3.LShR(a,k)if m=='shr'else a>>k;setflags(f,a,z3.BitVecVal(k,w),v,'shift')
 elif m in ['cmpxchg','xadd']:v=None
 if v is not None and dst in aliases:regwrite(state,dst,z3.simplify(v));return state,f
 # All unmodelled writes become independent unknowns, including partial writes.
 for rr in i.regs_access()[1]:
  r=i.reg_name(rr)
  if r in aliases:regwrite(state,r,fresh(aliases[r][1],m))
  if r=='eflags':f={k:z3.Bool(k+'_'+str(next(serial)))for k in f}
 return state,f
def branch(m,f):
 c,z,s,o,p=[f[k]for k in ['CF','ZF','SF','OF','PF']]
 return {'je':z,'jz':z,'jne':z3.Not(z),'jnz':z3.Not(z),'jb':c,'jnae':c,'jae':z3.Not(c),'jnb':z3.Not(c),'jbe':z3.Or(c,z),'ja':z3.Not(z3.Or(c,z)),'jl':s!=o,'jge':s==o,'jle':z3.Or(z,s!=o),'jg':z3.And(z3.Not(z),s==o),'js':s,'jns':z3.Not(s),'jo':o,'jno':z3.Not(o),'jp':p,'jnp':z3.Not(p)}.get(m,z3.Bool('unknown_guard_'+str(next(serial))))

def formal():
 proofs=[]
 for terms in A.A16:
  for bits in [0,8,16]:
   state=[z3.BitVec(r,32)for r in names];d=fresh(bits,'disp')if bits else None;small=z3.SignExt(16-bits,d)if bits and bits<16 else d if bits else z3.BitVecVal(0,16);wide=z3.SignExt(32-bits,d)if bits else z3.BitVecVal(0,32)
   for n in terms:small+=z3.Extract(15,0,state[n]);wide+=state[n]
   same=z3.ZeroExt(16,small)==wide;wp=z3.Extract(31,16,wide)==0;s=z3.Solver();s.add(same!=wp);assert s.check()==z3.unsat
   proofs.append({'terms':[names[n]for n in terms],'displacement_bits':bits,'necessary_and_sufficient_WP':'high16(native_32bit_sum)==0','status':'unsat'})
 ebx,esi=z3.BitVecs('EBX ESI',32);wide=ebx+esi;old=z3.ZeroExt(16,z3.Extract(15,0,ebx)+z3.Extract(15,0,esi));tests=[]
 for name,cond,expected in [('upper-zero-only',z3.And(z3.ULT(ebx,65536),z3.ULT(esi,65536)),'sat'),('two-SHR17-ranges',z3.And(z3.ULE(ebx,32767),z3.ULE(esi,32767)),'unsat'),('guarded-MOVZX-AND',z3.And(z3.ULE(ebx,0xff00),z3.ULE(esi,0xff)),'unsat'),('correlated-high-half-cancellation',esi==0x1234-ebx,'unsat'),('partial-BX-zero-not-EBX',z3.Extract(15,0,ebx)==0,'sat')]:
  s=z3.Solver();s.add(cond,wide!=old);status=str(s.check());assert status==expected
  r={'name':name,'status':status}
  if status=='sat':r['counterexample']={str(v):hex(s.model().eval(v,model_completion=True).as_long())for v in [ebx,esi]}
  tests.append(r)
 s=z3.Solver();s.add(z3.ULT(ebx,65536),ebx==0,z3.ZeroExt(16,z3.Extract(15,0,ebx)-1)!=ebx-1);assert s.check()==z3.sat;tests.append({'name':'negative-disp-underflow-with-zero-upper','EBX':'0','disp':-1,'old':'0000ffff','new':'ffffffff','status':'sat'})
 (O/'context-formal.json').write_text(json.dumps({'z3_version':z3.get_version_string(),'weakest_precondition_families':proofs,'regressions':tests,'memory_extension':'EA equality alone is insufficient: same actual segment/default segment, base/limit/access permissions, width/order/atomicity/fault PCs and instruction boundaries must also hold. No memory rewrite integrated.'},indent=2));print('Context formal',len(proofs),'WP proofs;',len(tests),'regressions',flush=True)

def local_paths(target,seen,pred,roots,depth=32,budget=48):
 paths=[];cut=[];todo=[(target,[],set())]
 while todo:
  at,suffix,visited=todo.pop()
  if len(paths)+len(todo)>=budget:return [([], 'path-budget-havoc')]
  if at in roots or at in visited or len(suffix)>=depth or not pred.get(at):
   why='declared-entry'if at in roots else'cycle-havoc'if at in visited else'depth-havoc'if len(suffix)>=depth else'no-known-predecessor'
   paths.append((suffix,why));continue
  for prev in pred[at]:todo.append((prev,[(prev,at)]+suffix,visited|{at}))
 return paths

def graph_dominators(seen,pred,roots):
 """Cooper-style immediate dominators with an explicit multi-entry root."""
 virtual=-1;succ=collections.defaultdict(list);pp=collections.defaultdict(list)
 for at,values in pred.items():
  if at not in seen:continue
  for v in values:
   if v in seen:succ[v].append(at);pp[at].append(v)
 for r in roots:
  if r in seen:succ[virtual].append(r);pp[r].append(virtual)
 visited={virtual};stack=[(virtual,iter(succ[virtual]))];post=[]
 while stack:
  node,it=stack[-1]
  try:
   nxt=next(it)
   if nxt not in visited:visited.add(nxt);stack.append((nxt,iter(succ[nxt])))
  except StopIteration:post.append(node);stack.pop()
 order=list(reversed(post));rank={x:n for n,x in enumerate(order)};idom={virtual:virtual}
 def intersect(a,b):
  while a!=b:
   while rank[a]>rank[b]:a=idom[a]
   while rank[b]>rank[a]:b=idom[b]
  return a
 changed=True;rounds=0
 while changed and rounds<128:
  changed=False;rounds+=1
  for at in order[1:]:
   parents=[p for p in pp[at]if p in idom]
   if not parents:continue
   v=parents[0]
   for p in parents[1:]:v=intersect(v,p)
   if idom.get(at)!=v:idom[at]=v;changed=True
 return idom,not changed

def known_bits(values,only=None):
 rows={}
 for name,v in zip(names,values):
  if only is not None and name not in only:continue
  mask=value=0
  for bit in range(32):
   b=z3.simplify(z3.Extract(bit,bit,v))
   if z3.is_bv_value(b):mask|=1<<bit;value|=b.as_long()<<bit
  if mask:rows[name]={'known_mask':hex(mask),'known_value':hex(value),'unsigned_range_from_known_bits':[value,value|(~mask&0xffffffff)]}
 return rows

def context_scan():
 reader=types.ModuleType('reader');exec((P/'r6/source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__)
 reports=json.loads((O/'inventory.json').read_text());result=[];counts=collections.Counter()
 for module in reports:
  relevant=[s for s in module['sites']if s['operand_bits']==32]
  if not relevant:continue
  sha=module['sha256'];row=module['aliases'][0];data=Path(row['path']).read_bytes();blocks={b['label']:b for b in reader.blocks(row,data)};graphs={};entries={};fix={}
  cf=P/'r6/arithmetic'/row['format']/(sha+'.pickle')
  if cf.exists():cache=pickle.loads(cf.read_bytes());entries=cache.get('entries',{});fix=cache.get('fix',{})
  for site in relevant:
   counts['decoded_LEA32_sites']+=1;label=site['block'];block=blocks[label];mode=block['mode'];md=A.MDS[mode];buf=block['buffer'];base=block['base'];addr=site['address']
   if not site['strong_boundary']and row['format']!='PE':
    counts['unconfirmed-execution-boundary']+=1;result.append({'sha256':sha,'aliases':module['aliases'],'site':site,'decision':'unconfirmed-execution-boundary','integration_approved':False});continue
   if label not in graphs:
    seen={};pred=collections.defaultdict(list);roots={base};cursor=0
    for a,n,m,op in reader.mds[mode].disasm_lite(buf,base):
     if cursor>a:continue
     cursor=a+n
     if row['format']in['LE','W3']and buf[a-base:a-base+2]==b'\xcd\x20':cursor=a+6;roots.add(cursor);continue
     i=next(md.disasm(buf[a-base:a-base+n],a),None)
     if not i:roots.add(a+n);continue
     seen[a]=i
     if i.group(A.capstone.CS_GRP_RET)or m in['iret','iretd','hlt','int3','ud2']:continue
     if i.group(A.capstone.CS_GRP_JUMP)and i.operands and i.operands[0].type==C.X86_OP_IMM:pred[i.operands[0].imm].append(a)
     if i.group(A.capstone.CS_GRP_CALL):
      if i.operands and i.operands[0].type==C.X86_OP_IMM:roots.add(i.operands[0].imm)
     if m not in['jmp','ljmp']:pred[a+n].append(a)
    for key,value in entries.items():
     target=key if isinstance(key,tuple)and len(key)==2 else value
     if isinstance(target,(tuple,list))and len(target)>=2 and target[0]==block.get('object'):roots.add(target[1])
    if row['format']=='PE':
     pe=reader.pefile.PE(data=data);ib=pe.OPTIONAL_HEADER.ImageBase;image=pe.get_memory_mapped_image();roots.add(pe.OPTIONAL_HEADER.AddressOfEntryPoint)
     roots.update(e.address for e in getattr(getattr(pe,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[]))
     for bb in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]):
      for e in bb.entries:
       if e.type==3 and e.rva+4<=len(image):roots.add(int.from_bytes(image[e.rva:e.rva+4],'little')-ib)
    # Every cross-object address-taken target is also an unconstrained entry.
    for value in fix.values():
     if isinstance(value,dict):value=value.get('target')
     if isinstance(value,(list,tuple))and len(value)==2 and value[0]==block.get('object'):roots.add(value[1])
    dom,converged=graph_dominators(seen,pred,roots);graphs[label]=(seen,pred,roots,dom,converged)
   seen,pred,roots,dom,converged=graphs[label];local=[];all_unsat=True
   original_i=next(md.disasm(bytes.fromhex(site['original']),addr));source_terms,_=A.signature(original_i);source_names={names[n]for n in source_terms}
   # Unknown entry closure remains an independent gate; never hide it in local proofs.
   for path,cut in local_paths(addr,seen,pred,roots):
    state,f=initial();constraints=[];instructions=[]
    for at,nxt in path:
     i=seen.get(at)
     if not i:state,f=initial();continue
     if i.group(A.capstone.CS_GRP_JUMP)and i.mnemonic not in ['jmp','ljmp']:
      cond=branch(i.mnemonic,f);constraints.append(cond if i.operands and i.operands[0].type==C.X86_OP_IMM and nxt==i.operands[0].imm else z3.Not(cond))
     elif any(t in block['covered']for t in range(at,at+i.size)):
      # Treat every relocation-sensitive incoming instruction as an unrestricted
      # cutpoint rather than proving a property only at the preferred load base.
      state,f=initial()
     else:state,f=step(i,state,f)
     instructions.append({'at':at,'instruction':i.mnemonic+' '+i.op_str})
    checks=[]
    for alt in site['alternatives']:
     if not alt['same_size']:continue
     a=next(md.disasm(bytes.fromhex(site['original']),addr));b=next(md.disasm(bytes.fromhex(alt['bytes']),addr));x=A.expr(a,state);y=A.expr(b,state);x=resize(x,32);y=resize(y,32)
     solver=z3.Solver();solver.set(timeout=1500);solver.add(*constraints,x!=y);status=str(solver.check());check={'alternative':alt['bytes'],'status':status}
     if status=='sat':check['counterexample_at_LEA']={r:hex(solver.model().eval(v,model_completion=True).as_long())for r,v in zip(names,state)}
     checks.append(check)
    passed=bool(checks)and any(c['status']=='unsat'for c in checks);all_unsat &= passed
    local.append({'cutpoint':cut,'instructions':instructions,'known_bits_of_LEA_sources':known_bits(state,source_names),'relocation_sensitive_incoming_instructions_havoced':True,'checks':checks})
   # One encoding must work on ALL paths; per-path choices do not establish this.
   encodings=set(a['bytes']for a in site['alternatives']if a['same_size'])
   proved=[e for e in encodings if local and all(any(c['alternative']==e and c['status']=='unsat'for c in path['checks'])for path in local)]
   decision='local-all-predecessor-proof-only'if proved else'counterexample-or-unproved-context'
   counts[decision]+=1
   chain=[];at=addr
   while at in dom and at!=-1 and len(chain)<4096:
    chain.append(at);at=dom[at]
   result.append({'sha256':sha,'aliases':module['aliases'],'site':site,'paths':local,'local_graph_dominator_chain':chain,'dominator_algorithm_converged':converged,'dominator_scope':'Declared local linear CFG plus multi-entry roots; not certification of opaque indirect entries','same_encoding_proved_on_every_analyzed_predecessor_path':proved,'decision':decision,'integration_approved':False,'unresolved_gate':'Complete direct/indirect entry closure, actual execution boundary, relocations and exception/timing checks are separate. Linear CFG includes data ambiguities; path cutpoints are unrestricted, never assumed initial values.'})
  print('LEA32 context module',module['aliases'][0]['name'],'sites',len(relevant),flush=True)
 (O/'context-inventory.json').write_text(json.dumps(result,indent=2));(O/'context-summary.json').write_text(json.dumps({'counts':dict(counts),'approved':0,'active_ISO_changes':0},indent=2));print(dict(counts),flush=True)

if __name__=='__main__':
 if len(sys.argv)==1:formal()
 else:context_scan()
