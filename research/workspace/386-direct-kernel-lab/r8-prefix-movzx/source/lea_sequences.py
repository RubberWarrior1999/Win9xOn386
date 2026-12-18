"""LEA windows and bounded symbolic superoptimization. No binary mutations."""
from pathlib import Path
import sys,json,types,collections,hashlib,gzip,itertools,functools,time
import lea67_context as Q
import lea_mov_audit as M
A=Q.A;z3=A.z3;C=A.C;O=A.O.parent/'lea-sequences';O.mkdir(exist_ok=True)
ALLOWED={'lea','mov','movzx','movsx','add','sub','inc','dec','shl','sal','shr','sar','imul','neg','not','and','or','xor'}
PRIORITY={'gdi32.dll','gdi.exe','vga.drv','dibeng.dll','msvcrt.dll','kernel32.dll','opengl32.dll','ddraw.dll','msvfw32.dll'}
sys.path.insert(0,str(A.R/'nt4-386-audit/tools/python'));import keystone
KS={m:keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32 if m==32 else keystone.KS_MODE_16)for m in [16,32]}

def flags_step(i,state,f):
 """Extend the shared SSA with AF, precise constant shifts, and narrow IMUL."""
 before=list(state);prior=dict(f);m=i.mnemonic;ops=i.operands;undefined=set();w=ops[0].size*8 if ops else 32
 if m=='imul'and len(ops)in [2,3]and ops[0].type==C.X86_OP_REG:
  a=Q.operand(i,ops[0]if len(ops)==2 else ops[1],state,w);b=Q.operand(i,ops[1]if len(ops)==2 else ops[2],state,w);full=z3.SignExt(w,a)*z3.SignExt(w,b);v=z3.Extract(w-1,0,full);Q.regwrite(state,i.reg_name(ops[0].reg),v);overflow=full!=z3.SignExt(w,v);f.update(CF=overflow,OF=overflow)
  for k in ['ZF','SF','PF','AF']:f[k]=z3.Bool(k+'_undefined_'+str(next(Q.serial)));undefined.add(k)
  return state,f,undefined
 state,f=Q.step(i,state,f)
 if not ops:return state,f,undefined
 if m in ['add','sub','inc','dec','neg']:
  a=Q.operand(i,ops[0],before,w);b=Q.operand(i,ops[1],before,w)if len(ops)>1 else z3.BitVecVal(1,w)
  if m=='neg':b=a;a=z3.BitVecVal(0,w)
  v=a+b if m in ['add','inc']else a-b;f['AF']=z3.Extract(4,4,a^b^v)==1
 elif m in ['and','or','xor']:
  f['AF']=z3.Bool('AF_undefined_'+str(next(Q.serial)));undefined.add('AF')
 elif m in ['shl','sal','shr','sar']and len(ops)==2 and ops[1].type==C.X86_OP_IMM:
  n=ops[1].imm&31
  if not n:return state,prior,set()
  a=Q.operand(i,ops[0],before,w);f['AF']=z3.Bool('AF_undefined_'+str(next(Q.serial)));undefined.add('AF')
  if n<=w:
   f['CF']=z3.Extract(w-n,w-n,a)==1 if m in ['shl','sal']else z3.Extract(n-1,n-1,a)==1
  else:undefined.add('CF')
  if n==1:
   if m in ['shl','sal']:f['OF']=z3.Xor(z3.Extract(w-1,w-1,a<<n)==1,f['CF'])
   elif m=='shr':f['OF']=z3.Extract(w-1,w-1,a)==1
   else:f['OF']=z3.BoolVal(False)
  else:undefined.add('OF')
 return state,f,undefined

def evaluate(parts,mode,initial=None):
 if initial is None:return evaluate_cached(tuple(parts),mode)
 return evaluate_uncached(parts,mode,initial)

@functools.lru_cache(maxsize=4096)
def evaluate_cached(parts,mode):return evaluate_uncached(parts,mode)

def evaluate_uncached(parts,mode,initial=None):
 state=[z3.BitVec(n,32)for n in A.REG]if initial is None else list(initial);f={n:z3.Bool('initial_'+n)for n in ['CF','OF','ZF','SF','PF','AF']};undefined=set();traces=[];instructions=[]
 for raw in parts:
  i=next(A.MDS[mode].disasm(raw,0),None)
  if not i or i.size!=len(raw)or i.mnemonic not in ALLOWED:return None
  if any(o.type==C.X86_OP_MEM for o in i.operands)and i.mnemonic!='lea':return None
  if i.mnemonic=='imul'and len(i.operands)==1:return None # double-width is excluded.
  oldf=dict(f);state,f,u=flags_step(i,state,f)
  for k in f:
   if str(f[k])!=str(oldf.get(k)):
    if k in u:undefined.add(k)
    else:undefined.discard(k)
  traces.append((list(state),dict(f),set(undefined)));instructions.append(i)
 return state,f,undefined,traces,instructions

def affine(v,vars,width):
 """Extract a modular affine form from a Z3 bit-vector DAG, after rewriting."""
 v=z3.simplify(v);mask=(1<<width)-1;zero=(0,)*len(vars)
 if z3.is_bv_value(v):return zero,v.as_long()&mask
 for n,r in enumerate(vars):
  if z3.eq(v,r):return tuple(1 if k==n else 0 for k in range(len(vars))),0
 k=v.decl().kind();children=v.children()
 if k==z3.Z3_OP_EXTRACT:
  hi,lo=v.params()
  if lo==0 and hi==width-1:
   for n,r in enumerate([z3.BitVec(x,32)for x in A.REG]):
    if z3.eq(children[0],r):return tuple(1 if j==n else 0 for j in range(len(vars))),0
 if k in [z3.Z3_OP_BADD,z3.Z3_OP_BSUB,z3.Z3_OP_BNEG]:
  items=[affine(c,vars,width)for c in children]
  if any(x is None for x in items):return None
  if k==z3.Z3_OP_BNEG:items=[(tuple(-x for x in items[0][0]),-items[0][1])]
  elif k==z3.Z3_OP_BSUB:items=[items[0],(tuple(-x for x in items[1][0]),-items[1][1])]
  return tuple(sum(x[0][j]for x in items)&mask for j in range(len(vars))),sum(x[1]for x in items)&mask
 if k in [z3.Z3_OP_BMUL,z3.Z3_OP_BSHL]:
  if k==z3.Z3_OP_BSHL:
   if not z3.is_bv_value(children[1]):return None
   factor=1<<children[1].as_long();item=affine(children[0],vars,width)
  else:
   constants=[c for c in children if z3.is_bv_value(c)];others=[c for c in children if not z3.is_bv_value(c)]
   if len(constants)!=1 or len(others)!=1:return None
   factor=constants[0].as_long();item=affine(others[0],vars,width)
  if item:return tuple((x*factor)&mask for x in item[0]),(item[1]*factor)&mask
 return None

def lea32(dst,base,index,scale,d):
 # No index may use ESP. Displacements are explicit and no prefixes pad space.
 for mod,n in [(0,0),(1,1),(2,4)]:
  if base is None:
   if mod!=0:continue
   n=4
  elif mod==0 and(d or base==5):continue
  if n==1 and not-128<=d<=127:continue
  sib=index is not None or base==4 or base is None and index is not None
  if base is None and index is None:
   yield bytes([0x8d,(dst<<3)|5])+A.disp_bytes(d,4);continue
  if sib:
   ss={1:0,2:1,4:2,8:3}[scale];yield bytes([0x8d,(mod<<6)|(dst<<3)|4,(ss<<6)|((index if index is not None else 4)<<3)|(base if base is not None else 5)])+A.disp_bytes(d,n)
  else:
   yield bytes([0x8d,(mod<<6)|(dst<<3)|base])+A.disp_bytes(d,n)
   yield bytes([0x8d,(mod<<6)|(dst<<3)|4,0x20|base])+A.disp_bytes(d,n)

@functools.lru_cache(maxsize=32768)
def lea_forms(coef,constant,dst,width,mode):
 mask=(1<<width)-1;p=b'\x66'if width!=mode else b'';d=constant if constant<1<<(width-1)else constant-(1<<width);out=set()
 for base in [None]+list(range(8)):
  for index in [None]+[r for r in range(8)if r!=4]:
   for scale in([1]if index is None else[1,2,4,8]):
    c=[0]*8
    if base is not None:c[base]+=1
    if index is not None:c[index]+=scale
    if tuple(c)!=tuple(coef):continue
    for body in lea32(dst,base,index,scale,d):out.add(p+(b'\x67'if mode==16 else b'')+body)
 if width==16:
  for rm,terms in enumerate(A.A16):
   c=[0]*8
   for t in terms:c[t]+=1
   if tuple(c)==tuple(coef):
    for body,_ in A.encode16(dst,terms,d):out.add(p+(b'\x67'if mode==32 else b'')+body)
  if not any(coef):out.add(p+(b'\x67'if mode==32 else b'')+b'\x8d'+bytes([(dst<<3)|6])+A.disp_bytes(d,2))
 return out

@functools.lru_cache(maxsize=4096)
def grammar(target,dst,width,mode):
 coef,k=target;mask=(1<<width)-1;name=A.REG[dst]if width==32 else A.REG[dst][1:];out={ (b,):'one-LEA-affine'for b in lea_forms(coef,k,dst,width,mode)};p=b'\x66'if width!=mode else b''
 if not any(coef):
  imm=k.to_bytes(width//8,'little');out[(p+bytes([0xb8+dst])+imm,)]= 'constant-MOV';out[(p+bytes([0xc7,0xc0|dst])+imm,)]= 'constant-MOV-ModR/M'
 for src in range(8):
  if coef==tuple(1 if j==src else 0 for j in range(8))and k==0:out[(p+bytes([0x8b,0xc0|(dst<<3)|src]),)]='register-MOV'
 # Grammar for two LEAs, with a shared destination and available source registers.
 relevant=sorted({n for n,c in enumerate(coef)if c}|{dst});first=[]
 for base in[None]+relevant:
  for index in[None]+[r for r in relevant if r!=4]:
   for scale in([1]if index is None else[1,2,4,8]):
    c=[0]*8
    if base is not None:c[base]+=1
    if index is not None:c[index]+=scale
    if any(c):first.append(tuple(c))
 first=list(set(first))
 for c1 in first:
  for c2 in first:
   if not c2[dst]:continue
   combined=tuple((c2[dst]*c1[j]+(c2[j]if j!=dst else 0))&mask for j in range(8))
   if combined!=coef:continue
   # Zero displacement first; all constant work is done by the second LEA.
   a=lea_forms(c1,0,dst,width,mode);b=lea_forms(c2,k,dst,width,mode)
   if a and b:
    aa=min(a,key=len);bb=min(b,key=len);out[(aa,bb)]='two-LEA-affine-grammar'
 # Arithmetic alternatives are encoded by the assembler and proved, not assumed.
 assemblies=[]
 if coef==tuple(2 if j==dst else 0 for j in range(8))and k==0:assemblies.append('add '+name+','+name)
 if coef==tuple(mask if j==dst else 0 for j in range(8))and k==0:assemblies.append('neg '+name)
 if coef==tuple(mask if j==dst else 0 for j in range(8))and k==mask:assemblies.append('not '+name)
 if not any(coef)and k==0:assemblies.append('xor '+name+','+name)
 if coef==tuple(1 if j==dst else 0 for j in range(8)):
  if k==1:assemblies.append('inc '+name)
  if k==mask:assemblies.append('dec '+name)
  if k:assemblies.append('add '+name+','+hex(k))
 for shift in range(1,width):
  if coef==tuple((1<<shift)&mask if j==dst else 0 for j in range(8))and k==0:assemblies.append('shl '+name+','+str(shift))
 for asm in assemblies:
  try:out[(bytes(KS[mode].asm(asm)[0]),)]='arithmetic-grammar'
  except keystone.KsError:pass
 return out

def proof(parts,new,mode):
 a=evaluate(parts,mode);b=evaluate(new,mode)
 if a is None or b is None:return {'decision':'unsupported-or-memory-effects'}
 s=z3.Solver();s.set(timeout=1500);s.add(z3.Or(*[x!=y for x,y in zip(a[0],b[0])]));g=str(s.check())
 if g!='unsat':return {'GPR_equivalence':g,'decision':'rejected-GPR'}
 keys=[k for k in a[1]if k not in a[2]and k not in b[2]];s=z3.Solver();s.set(timeout=1500);s.add(z3.Or(*[a[1][k]!=b[1][k]for k in keys]));f=str(s.check());same_sizes=[len(x)for x in parts]==[len(x)for x in new];strict=same_sizes and not a[2]and not b[2];point=[]
 if same_sizes:
  for x,y in zip(a[3],b[3]):
   q=z3.Solver();q.set(timeout=1000);q.add(z3.Or(*[u!=v for u,v in zip(x[0],y[0])],*[x[1][k]!=y[1][k]for k in x[1]if k not in x[2]and k not in y[2]]));status=str(q.check());point.append(status);strict &= status=='unsat'and not x[2]and not y[2]
 record={'GPR_equivalence':g,'defined_flag_equivalence':f,'undefined_original_flags':sorted(a[2]),'undefined_alternative_flags':sorted(b[2]),'original_sizes':[len(x)for x in parts],'alternative_sizes':[len(x)for x in new],'same_individual_sizes_and_PCs':same_sizes,'pointwise_queries':point,'strict_local_equivalence':strict and f=='unsat','operand_memory_accesses':0,'integration_approved':False}
 if f=='sat':record['flag_counterexample']={str(v):str(s.model().eval(v,model_completion=True))for v in [z3.BitVec(n,32)for n in A.REG]}
 if not same_sizes:record['strict_rejection']='Retirement count or individual boundaries change; final-state equality cannot certify TF/#DB equivalence.'
 if a[2]or b[2]:record['undefined_flag_gate']='Observable undefined flag values are not certified equal; not promoted under strict debugging criterion.'
 return record

@functools.lru_cache(maxsize=60000)
def instruction_variants(raw,mode):return frozenset({raw}|{bytes.fromhex(r['bytes'])for r in A.alternatives(raw,mode)if r['same_size']}|{bytes.fromhex(r['bytes'])for r in M.alternatives(raw,mode)if r['same_size']})

def synthesize(parts,mode):return synthesize_cached(tuple(parts),mode)

@functools.lru_cache(maxsize=20000)
def synthesize_cached(parts,mode):
 original=evaluate(parts,mode)
 if original is None:return {'decision':'memory-or-unsupported-kept','alternatives':[]}
 initial=[z3.BitVec(n,32)for n in A.REG];changed=[n for n,(a,b)in enumerate(zip(original[0],initial))if not z3.is_true(z3.simplify(a==b))]
 candidates={};decision='bounded-affine-and-compositional-grammar-reviewed'
 # Independent same-length alternatives can be combined without losing any
 # instruction boundary. Z3 still checks the whole trace, not only endpoints.
 choices=[]
 for raw in parts:
  choices.append(instruction_variants(raw,mode))
 for combination in itertools.product(*choices):
  if tuple(combination)!=parts:candidates[tuple(combination)]='same-boundary-encoding-grammar'
 if len(parts)>2:
  for r in synthesize(parts[:-1],mode).get('alternatives',[]):candidates[tuple(bytes.fromhex(x)for x in r['parts'])+(parts[-1],)]='simplified-prefix-plus-original-final-operation'
  for r in synthesize(parts[1:],mode).get('alternatives',[]):candidates[(parts[0],)+tuple(bytes.fromhex(x)for x in r['parts'])]='original-first-operation-plus-simplified-suffix'
 if len(changed)!=1:
  out=[]
  for new,family in candidates.items():
   if sum(map(len,new))>sum(map(len,parts)):continue
   result=proof(list(parts),list(new),mode)
   if result.get('GPR_equivalence')=='unsat':out.append({'family':family,'parts':[p.hex()for p in new],'bytes_saved_if_repacked':sum(map(len,parts))-sum(map(len,new)),**result})
  return {'decision':'compositional-grammar-multiple-or-zero-live-GPR-writes','alternatives':out}
 dst=changed[0];last=next((i for i in reversed(original[4])if i.operands and i.operands[0].type==C.X86_OP_REG and Q.aliases.get(i.reg_name(i.operands[0].reg),(None,))[0]==dst),None)
 if last is None:return {'decision':'unmodelled-destination','alternatives':[]}
 width=last.operands[0].size*8
 if width not in [16,32]:return {'decision':'8bit-window-outside-LEA-destination-grammar','alternatives':[]}
 target=original[0][dst]if width==32 else z3.Extract(15,0,original[0][dst]);variables=initial if width==32 else[z3.Extract(15,0,v)for v in initial];form=affine(target,variables,width)
 if form is not None:candidates.update(grammar(form,dst,width,mode))
 else:decision='nonaffine-expression-with-pointwise-or-compositional-alternatives'
 out=[]
 for candidate,family in candidates.items():
  if tuple(candidate)==parts or sum(map(len,candidate))>sum(map(len,parts)):continue
  result=proof(list(parts),list(candidate),mode)
  if result.get('GPR_equivalence')=='unsat':out.append({'family':family,'parts':[p.hex()for p in candidate],'bytes_saved_if_repacked':sum(map(len,parts))-sum(map(len,candidate)),**result})
 return {'decision':decision,'modular_width':width,'affine_coefficients':list(form[0])if form else None,'affine_constant':form[1]if form else None,'alternatives':out,'scope':'One destination affine grammar plus same-boundary and prefix/suffix composition. Register-only successful execution; memory/undefined flags/entries/relocations remain independent gates. No claim of exhaustive x86 superoptimization.'}

def seeds():
 cases=[('LEA-LEA-fusion',['8d447308','8d4004'],['8d44730c']),('MOV-LEA-fusion',['8bc3','8d04b0'],['8d04b3']),('SHL1-ADD-undefined-AF',['8d045b','d1e0'],['8d045b','01c0']),('two-exact-size-prefix-removals',['66678d00','66678d407f'],['668d0433','668d44337f'])];out=[]
 for name,a,b in cases:
  pr=proof([bytes.fromhex(x)for x in a],[bytes.fromhex(x)for x in b],32);out.append({'name':name,'original':a,'alternative':b,'proof':pr});assert pr['GPR_equivalence']=='unsat'
 assert not out[0]['proof']['strict_local_equivalence']and not out[1]['proof']['strict_local_equivalence'];assert out[3]['proof']['strict_local_equivalence']
 # Discover alternatives without an input pattern table.
 discovery=synthesize([bytes.fromhex(x)for x in cases[0][1]],32);assert any(len(x['parts'])==1 and x.get('defined_flag_equivalence')=='unsat'for x in discovery['alternatives'])
 (O/'seed-proofs.json').write_text(json.dumps({'cases':out,'symbolic_discovery':discovery,'regression_counterexamples_retained':True},indent=2));print('LEA sequence seed proofs',len(out),'passed',flush=True)

def pe_boundaries(row,data):
 """Entry/export and direct flow only. Opaque indirect targets stay unclosed."""
 pe=__import__('pefile').PE(data=data);image=pe.get_memory_mapped_image();sections=[s for s in pe.sections if s.Characteristics&0x20000000];valid=lambda a:any(s.VirtualAddress<=a<s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData)for s in sections)
 todo=[pe.OPTIONAL_HEADER.AddressOfEntryPoint]+[e.address for e in getattr(getattr(pe,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])];seen=set();md=A.MDS[32]
 while todo:
  a=todo.pop()
  if a in seen or not valid(a):continue
  i=next(md.disasm(image[a:a+15],a),None)
  if not i:continue
  seen.add(a)
  if i.group(A.capstone.CS_GRP_RET)or i.mnemonic in['hlt','int3','iret','iretd','ud2']:continue
  if i.group(A.capstone.CS_GRP_JUMP)or i.group(A.capstone.CS_GRP_CALL):
   if i.operands and i.operands[0].type==C.X86_OP_IMM:todo.append(i.operands[0].imm)
   if i.mnemonic in['jmp','ljmp']:continue
  todo.append(a+i.size)
 return seen

def inventory():
 reader=types.ModuleType('reader');exec((A.P/'r6/source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__);dest=O/'modules';dest.mkdir(exist_ok=True);counts=collections.Counter();shapes={};start=time.monotonic()
 for num,(sha,aliases)in enumerate(reader.groups.items(),1):
  resultpath=dest/(sha+'.json')
  if resultpath.exists():
   r=json.loads(resultpath.read_text());counts.update(r['counts'])
  else:
   row=aliases[0];data=Path(row['path']).read_bytes();local=collections.Counter();windows=[];stored={};raw_examples=0;pe_strong=None
   if row['format']=='PE'and any(a['name'].lower()in PRIORITY for a in aliases):pe_strong=pe_boundaries(row,data)
   try:
    for block in reader.blocks(row,data):
     mode=block['mode'];buf=block['buffer'];base=block['base'];history=collections.deque(maxlen=4);cursor=0
     while cursor<len(buf):
      restart=False
      for a,n,m,op in reader.mds[mode].disasm_lite(buf[cursor:],base+cursor):
       off=a-base;cursor=off+n
       if row['format']in['LE','W3']and buf[off:off+2]==b'\xcd\x20':cursor=off+6;history.clear();restart=True;break
       if m not in ALLOWED:history.clear();continue
       history.append({'address':a,'size':n,'mnemonic':m,'operands':op,'bytes':buf[off:off+n].hex()})
       seq=list(history)
       for length in range(2,len(seq)+1):
        w=seq[-length:]
        if not any(i['mnemonic']=='lea'for i in w):continue
        local['windows_'+str(length)]+=1;memory=any('['in i['operands']and i['mnemonic']!='lea'for i in w);evidence=block['strong']if block['strong']is not None else pe_strong;strong=evidence is not None and all(i['address']in evidence for i in w);local['memory_windows']+=int(memory);local['strong_windows']+=int(strong);local['family_'+'+'.join(i['mnemonic']for i in w)]+=1
        # Every raw window is counted; keep all strong register-only shapes and
        # at most sixteen unconfirmed examples per module, rather than gigabytes
        # of misleading byte-hit records that cannot pass the entry gate.
        if memory:continue
        if not strong and raw_examples>=16:continue
        if not strong:raw_examples+=1
        overlap=any(t in block['covered']for i in w for t in range(i['address'],i['address']+i['size']));key=hashlib.sha256(bytes([mode])+b''.join(bytes.fromhex(i['bytes'])for i in w)+bytes(i['size']for i in w)).hexdigest()
        if key in stored:
         old=stored[key];old['occurrences']+=1;old['strong_occurrences']+=int(strong)
         if strong:old['locations'].append({'block':block['label'],'address':w[0]['address'],'relocation_overlap':overlap})
        else:
         rec={'key':key,'block':block['label'],'object':block.get('object'),'mode':mode,'parts':w,'strong_boundary':strong,'relocation_overlap':overlap,'real_memory_access':memory,'occurrences':1,'strong_occurrences':int(strong),'locations':[{'block':block['label'],'address':w[0]['address'],'relocation_overlap':overlap}]if strong else[]};stored[key]=rec;windows.append(rec)
      if not restart:break
    r={'sha256':sha,'aliases':aliases,'counts':dict(local),'windows':windows}
   except Exception as e:r={'sha256':sha,'aliases':aliases,'counts':dict(local),'windows':windows,'error':repr(e)};local['errors']+=1;r['counts']=dict(local)
   resultpath.write_text(json.dumps(r,separators=(',',':')));counts.update(local)
  for w in r['windows']:
   if w['key']not in shapes:shapes[w['key']]={'key':w['key'],'mode':w['mode'],'parts':[p['bytes']for p in w['parts']],'occurrences':0,'strong_occurrences':0,'real_memory_access':w['real_memory_access'],'priority':any(a['name'].lower()in PRIORITY for a in r['aliases']),'example':{'sha256':sha,'aliases':[{'system':a['system'],'name':a['name']}for a in r['aliases']],'block':w['block'],'address':w['parts'][0]['address'],'relocation_overlap':w['relocation_overlap']}}
   shapes[w['key']]['occurrences']+=w['occurrences'];shapes[w['key']]['strong_occurrences']+=w['strong_occurrences']
  if num%250==0:print('LEA sequence modules',num,'/',len(reader.groups),'shapes',len(shapes),'seconds',round(time.monotonic()-start),flush=True)
 (O/'shapes.json').write_text(json.dumps(list(shapes.values()),separators=(',',':')));summary={'modules':len(reader.groups),'counts':dict(counts),'stored_shapes':len(shapes),'strong_nonmemory_shapes':sum(s['strong_occurrences']>0 and not s['real_memory_access']for s in shapes.values()),'approved':0,'scope':'All overlapping two/three/four-instruction windows counted in declared code. All strong register-only shapes and locations retained; unconfirmed examples capped at sixteen/module. Priority PE entry/export/direct flow added; other PE indirect/code evidence remains open. These are not executed-frequency profiles or exhaustive x86 synthesis.'};(O/'inventory-summary.json').write_text(json.dumps(summary,indent=2));print({k:v for k,v in summary.items()if k!='counts'},flush=True)

def solve_shapes(available=False):
 if available:
  bykey={}
  for p in(O/'modules').glob('*.json'):
   try:r=json.loads(p.read_text())
   except json.JSONDecodeError:continue
   for w in r['windows']:
    if not w['strong_occurrences']or w['real_memory_access']:continue
    if w['key']not in bykey:bykey[w['key']]={'key':w['key'],'mode':w['mode'],'parts':[p['bytes']for p in w['parts']],'occurrences':0,'strong_occurrences':0,'real_memory_access':False,'priority':any(a['name'].lower()in PRIORITY for a in r['aliases']),'example':{'sha256':r['sha256'],'aliases':[{'system':a['system'],'name':a['name']}for a in r['aliases']],'block':w['block'],'address':w['parts'][0]['address'],'relocation_overlap':w['relocation_overlap']}}
    bykey[w['key']]['occurrences']+=w['occurrences'];bykey[w['key']]['strong_occurrences']+=w['strong_occurrences']
  shapes=list(bykey.values())
 else:shapes=json.loads((O/'shapes.json').read_text())
 shapes.sort(key=lambda s:(not s['priority'],-s['strong_occurrences']));dest=O/'proofs';dest.mkdir(exist_ok=True);counts=collections.Counter();print('LEA sequence proof queue',len(shapes),'available snapshot'if available else'final catalogue',flush=True)
 for n,s in enumerate(shapes,1):
  if not s['strong_occurrences']or s['real_memory_access']:continue
  path=dest/(s['key']+'.json')
  if path.exists():r=json.loads(path.read_text())
  else:
   try:r={**s,**synthesize([bytes.fromhex(x)for x in s['parts']],s['mode'])}
   except Exception as e:r={**s,'decision':'unsupported-retained','error':repr(e),'alternatives':[]}
   path.write_text(json.dumps(r,indent=2))
  counts['shapes_reviewed']+=1;counts[r['decision']]+=1;counts['alternatives']+=len(r['alternatives']);counts['defined_flag_endpoint_equivalences']+=sum(a.get('defined_flag_equivalence')=='unsat'for a in r['alternatives']);counts['strict_local_equivalences']+=sum(a.get('strict_local_equivalence',False)for a in r['alternatives'])
  if counts['shapes_reviewed']%100==0:print('LEA sequence shapes',counts['shapes_reviewed'],'alternatives',counts['alternatives'],flush=True)
 (O/('proof-summary-available.json'if available else'proof-summary.json')).write_text(json.dumps({'counts':dict(counts),'integration_approved':0,'catalogue_complete':not available,'scope':'Bounded-grammar pass over stored strong nonmemory shapes; unknown/unsupported expressions retained, not inferred safe. Indirect entries/relocations and measured profitability still mandatory.'},indent=2));print(dict(counts),flush=True)

if __name__=='__main__':
 if len(sys.argv)==1:seeds()
 elif sys.argv[1]=='inventory':inventory()
 elif sys.argv[1]=='available':solve_shapes(True)
 else:solve_shapes()
