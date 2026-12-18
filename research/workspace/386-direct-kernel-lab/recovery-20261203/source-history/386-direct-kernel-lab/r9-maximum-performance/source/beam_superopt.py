"""Bounded instruction-grammar beam search, using Z3 only to verify candidates."""
import full_ssa as S
from pathlib import Path
import json,time,random,collections,functools,hashlib,itertools,math
z3=S.z3;A=S.A;Q=S.Q;L=S.L;O=S.O/'superopt';O.mkdir(exist_ok=True);MASK=0xffffffff
CPU_KEYS={'386':'386','dx2':'dx2','dx4':'dx4','am5x86':'am5x86','am5x86_160':'am5x86_160'}

def signature(raw,mode):
 i=next(A.MDS[mode].disasm(raw,0));return(i.mnemonic,tuple(i.opcode),tuple(i.prefix),tuple((o.type,o.size)for o in i.operands),i.imm_size,i.disp_size,len(raw))
@functools.lru_cache(maxsize=1)
def costs():
 out={}
 for cpu in CPU_KEYS:
  p=S.O/'cost-catalog'/cpu/'results.json'
  if not p.exists():continue
  r=json.loads(p.read_text());items={}
  for q in r['tests']:
   raw=bytes.fromhex(q['new_bytes']);cycles=(q['new_median']-q['old_median'])*r['info']['cpu_hz']/1193182/r['iterations_per_sample'];items[signature(raw,32)]={'cycles':cycles,'source':str(p),'samples':r['samples_per_variant']}
  out[cpu]=items
 return out
def estimate(raw,mode,cpu):
 sig=signature(raw,mode);table=costs().get(cpu,{})
 # PIT quantization and common-harness layout noise must not make an otherwise
 # identical opcode a "winner" by a few thousandths of one model cycle.
 if sig in table:return round(table[sig]['cycles']*4)/4
 i=next(A.MDS[mode].disasm(raw,0));prefixes=sum(x!=0 for x in i.prefix);base=2 if cpu=='386'else 1
 if i.mnemonic in['movzx','movsx','shl','sal','shr','sar','shld','shrd','rol','ror']:base=3
 if i.mnemonic in['mul','imul']:base=20
 # Search-only fallback. Longer encodings are retained on the byte/cycle front.
 return base+prefixes*2

def decode_parts(parts,mode):return[next(A.MDS[mode].disasm(p,0))for p in parts]
def initial_samples():
 rng=random.Random(0x986486);samples=[]
 for n in range(8):
  if n<4:values=[0 if n==0 else MASK if n==1 else 0x80000000 if n==2 else 0x0000ffff for _ in range(8)]
  else:values=[rng.getrandbits(32)for _ in range(8)]
  samples.append(values)
 return samples
SAMPLES=initial_samples()
def concrete(exprs):
 out=[]
 for sample in SAMPLES:
  subs=[(z3.BitVec(k,32),z3.BitVecVal(v,32))for k,v in zip(A.REG,sample)];row=[]
  for e in exprs:
   v=z3.simplify(z3.substitute(e,*subs))
   if not z3.is_bv_value(v):return None
   row.append(v.as_long())
  out.append(row)
 return out

def pool(dst,last_alias,sources,constants,mode,profile):
 aliases=[last_alias]
 if last_alias!=A.REG[dst]:aliases.append(A.REG[dst])
 out={};source_names=sorted(set(sources)|{A.REG[dst]});parents=sorted({Q.aliases[x][0]for x in source_names if x in Q.aliases});ks=L.KS[mode]
 def add(text,op,w,sh=0,src=None,k=0,base=None,index=None,scale=1):
  try:raw=bytes(ks.asm(text)[0])
  except Exception:return
  if raw in out:return
  i=next(A.MDS[mode].disasm(raw,0),None)
  if not i or i.size!=len(raw):return
  out[raw]={'raw':raw,'op':op,'width':w,'shift':sh,'src':src,'k':k,'base':base,'index':index,'scale':scale,'cycles':estimate(raw,mode,profile),'text':text}
 for dest in aliases:
  _,w,sh=Q.aliases[dest];widthmask=(1<<w)-1;regs=[]
  for n in parents:
   if w==32:regs.append(A.REG[n])
   elif w==16:regs.append(A.REG[n][1:])
   elif n<4:regs += [['al','cl','dl','bl'][n],['ah','ch','dh','bh'][n]]
  for src in regs:
   spec=Q.aliases[src]
   for op in['mov','add','sub','and','or','xor']:add(op+' '+dest+','+src,op,w,sh,spec)
  for k in constants:
   k &= widthmask
   for op in['mov','add','sub','and','or','xor']:add(op+' '+dest+','+hex(k),op,w,sh,None,k)
  for op in['inc','dec','neg','not']:add(op+' '+dest,op,w,sh)
  for n in sorted({1,2,3,4,8,16}|{(k&31)for k in constants if 0<k<32}):
   for op in['shl','shr','sar','rol','ror']:add(op+' '+dest+','+str(n),op,w,sh,None,n)
  if w in[16,32]:
   for src in regs:
    for count in[1,2,4,8]:
     if count<w:
      for op in['shld','shrd']:add(op+' '+dest+','+src+','+str(count),op,w,sh,Q.aliases[src],count)
    add('imul '+dest+','+src,'imulreg',w,sh,Q.aliases[src])
   for n in parents:
    for other in parents:
     if other==4:continue
     for scale in[1,2,4,8]:
      for k in[0]+[x for x in constants if -128<=x<=127 and x!=0]:
       address=A.REG[n]+'+'+A.REG[other]+'*'+str(scale)+(('+'+str(k))if k>0 else str(k)if k<0 else'');add('lea '+dest+',['+address+']','lea',w,sh,base=n,index=other,scale=scale,k=k)
   for k in sorted(set(constants)|{2,3,5,7,9}):add('imul '+dest+','+dest+','+str(k),'imul',w,sh,None,k)
  if w==32:
   for src in regs:
    if src not in Q.aliases:continue
   for n in parents:
    word=A.REG[n][1:]
    for op in['movzx','movsx']:add(op+' '+dest+','+word,op,w,sh,(n,16,0))
 # Keep a bounded, deterministic instruction alphabet. Source constants and LEA
 # forms get priority; the search explores compositions, not a sequence template.
 return sorted(out.values(),key=lambda d:(d['cycles'],len(d['raw']),d['raw']))[:384]

def transition(node,d,base_values,dst):
 values,flagkeys,parts,cycles,size=node;w=d['width'];sh=d['shift'];wm=(1<<w)-1;field=wm<<sh;new=[];sourcevec=[]
 for n,a32 in enumerate(values):
  a=(a32>>sh)&wm
  if d['src']is None:b=d['k']&wm
  else:
   parent,bits,shift=d['src'];v=values[n]if parent==dst else base_values[n][parent];b=(v>>shift)&((1<<bits)-1)
  sourcevec.append(b);op=d['op']
  if op=='mov':v=b
  elif op=='movzx':v=b
  elif op=='movsx':v=b-(1<<d['src'][1])if b&(1<<(d['src'][1]-1))else b
  elif op=='add':v=a+b
  elif op=='sub':v=a-b
  elif op=='and':v=a&b
  elif op=='or':v=a|b
  elif op=='xor':v=a^b
  elif op=='inc':v=a+1
  elif op=='dec':v=a-1
  elif op=='neg':v=-a
  elif op=='not':v=~a
  elif op in['imul','imulreg']:v=a*b
  elif op=='shld':v=(a<<d['k'])|(b>>(w-d['k']))
  elif op=='shrd':v=(a>>d['k'])|(b<<(w-d['k']))
  elif op=='shl':v=a<<(d['k']&31)
  elif op=='shr':v=a>>(d['k']&31)
  elif op=='sar':v=(a-(1<<w)if a&(1<<(w-1))else a)>>(d['k']&31)
  elif op in['rol','ror']:
   k=(d['k']&31)%w;v=a if not k else(a<<k)|(a>>(w-k))if op=='rol'else(a>>k)|(a<<(w-k))
  elif op=='lea':
   v=0
   for parent,scale in[(d['base'],1),(d['index'],d['scale'])]:
    if parent is not None:v+=(values[n]if parent==dst else base_values[n][parent])*scale
   v+=d['k']
  else:return None
  new.append(((a32&~field)|((v&wm)<<sh))&MASK)
 token=hash((d['raw'],values,tuple(sourcevec)));keys=list(flagkeys)
 if d['op']not in['mov','movzx','movsx','lea','not']:
  written=['CF','OF']if d['op']in['rol','ror']else S.FLAGS
  if d['op']in['inc','dec']:written=[k for k in written if k!='CF']
  if d['op']in['shl','shr','sar','rol','ror']and not(d['k']&31):written=[]
  for k in written:keys[S.FLAGS.index(k)]=token
 return(tuple(new),tuple(keys),parts+(d['raw'],),cycles+d['cycles'],size+len(d['raw']))

def search_accumulator(start_expr,target_expr,dst,alias,sources,constants,mode,profile,budget,observed_mask=MASK):
 base=concrete(start_expr);target=concrete([target_expr])
 if base is None or target is None:return [],{'status':'undefined-data-expression-not-searched'}
 target=tuple(v[0]for v in target);initial=tuple(v[dst]for v in base);alphabet=pool(dst,alias,sources,constants,mode,profile);beam=[(initial,(0,)*6,tuple(),0.0,0)];visited={};found={};expansions=0;started=time.monotonic();stopped='depth_limit'
 distance=lambda values:sum(((a^b)&observed_mask).bit_count()for a,b in zip(values,target))
 for depth in range(budget['max_depth']):
  next_nodes={}
  for node in beam:
   for operation in alphabet:
    if expansions>=budget['max_expansions']or time.monotonic()-started>=budget['seconds_per_window']:stopped='budget_exhausted';break
    expansions+=1;new=transition(node,operation,base,dst)
    if new[4]>budget.get('max_bytes',64):continue
    key=(new[0],new[1]);prior=visited.get(key)
    if prior is not None and prior[0]<=new[3]and prior[1]<=new[4]:continue
    visited[key]=(new[3],new[4]);next_nodes[key]=new
    if all(((a^b)&observed_mask)==0 for a,b in zip(new[0],target)):found[new[2]]={'parts':new[2],'estimated_cycles':new[3],'bytes':new[4]}
   if stopped=='budget_exhausted':break
  if not next_nodes or stopped=='budget_exhausted':break
  nodes=list(next_nodes.values());near=sorted(nodes,key=lambda n:(distance(n[0]),n[3],n[4],n[2]));cheap=sorted(nodes,key=lambda n:(n[3],n[4],distance(n[0]),n[2]));width=budget['beam_width'];beam=[];seen=set()
  for n in near[:width//2]+cheap:
   key=(n[0],n[1])
   if key not in seen:beam.append(n);seen.add(key)
   if len(beam)>=width:break
 out=sorted(found.values(),key=lambda x:(x['estimated_cycles'],x['bytes'],x['parts']))
 return out,{'status':stopped,'expansions':expansions,'seconds':time.monotonic()-started,'alphabet_size':len(alphabet),'matching_sample_programs':len(out),'sample_match_is_proof':False}

def pareto(items,cycle_key='estimated_cycles'):
 return[x for x in items if not any(y[cycle_key]<=x[cycle_key]and y['bytes']<=x['bytes']and(y[cycle_key]<x[cycle_key]or y['bytes']<x['bytes'])for y in items if y is not x)]

def signed_arithmetic_seeds(form,dst,width,mode):
 """Generate corrections around representable SIB forms and signed binary chains."""
 coef,constant=form;mask=(1<<width)-1;name=A.REG[dst]if width==32 else A.REG[dst][1:];out=set();ks=L.KS[mode]
 for source in range(8):
  if source==dst:continue # The first instruction would destroy this original input.
  sr=A.REG[source]if width==32 else A.REG[source][1:]
  for correction in[-1,1]:
   first=list(coef);first[source]=(first[source]-correction)&mask
   for raw in L.lea_forms(tuple(first),constant,dst,width,mode):
    op='add'if correction==1 else 'sub'
    try:out.add((raw,bytes(ks.asm(op+' '+name+','+sr)[0])))
    except Exception:pass
 # Non-adjacent signed binary representation for every actual coefficient.
 nonzero=[n for n,c in enumerate(coef)if c]
 for source in nonzero:
  # Also synthesize a multiply with unchanged additive inputs. All inputs must
  # survive the accumulator write; the final full-state proof is mandatory.
  others=[n for n in nonzero if n!=source]
  if source==dst or dst in others:continue
  k=coef[source];k=k-(1<<width)if k&(1<<(width-1))else k;digits=[];n=abs(k)
  while n:
   digit=2-(n&3)if n&1 else 0;digits.append(digit);n=(n-digit)//2
  if digits:
   sr=A.REG[source]if width==32 else A.REG[source][1:]
   if source!=dst:
    assembly=['mov '+name+','+sr];top=len(digits)-1;last=top
    for bit in range(top-1,-1,-1):
     if digits[bit]:assembly += ['shl '+name+','+str(last-bit),('add'if digits[bit]>0 else 'sub')+' '+name+','+sr];last=bit
    if last:assembly.append('shl '+name+','+str(last))
    if k<0:assembly.append('neg '+name)
    possible=True
    for other in others:
     c=coef[other];c=c-(1<<width)if c&(1<<(width-1))else c
     if c not in[-1,1]:possible=False;break
     reg=A.REG[other]if width==32 else A.REG[other][1:];assembly.append(('add'if c==1 else'sub')+' '+name+','+reg)
    signed_constant=constant-(1<<width)if constant&(1<<(width-1))else constant
    if signed_constant:assembly.append('add '+name+','+str(signed_constant))
    if not possible:continue
    try:out.add(tuple(bytes(ks.asm(x)[0])for x in assembly))
    except Exception:pass
 return out

def optimize(parts,mode,profile,budget=None,observation=None):
 window_started=time.monotonic();budget=dict(budget or{'beam_width':32,'max_expansions':25000,'seconds_per_window':5.0,'search_seconds':1.5,'proof_seconds':3.0,'max_depth':6});budget['max_bytes']=sum(map(len,parts))+12;model=S.evaluate(parts,mode);initial=[z3.BitVec(n,32)for n in A.REG];ins=model['instructions'];sources=sorted({i.reg_name(r)for i in ins for r in i.regs_access()[0]if i.reg_name(r)in Q.aliases});constants={0,1,-1}
 for i in ins:
  for op in i.operands:
   if op.type==S.C.X86_OP_IMM:constants.add(op.imm)
   elif op.type==S.C.X86_OP_MEM:constants.add(op.mem.disp)
  if i.mnemonic in['shl','sal','shr','sar']and len(i.operands)==2 and i.operands[1].type==S.C.X86_OP_IMM:
   w=i.operands[0].size*8;n=i.operands[1].imm&31
   if 0<n<w:constants|={(1<<(w-n))-1,((1<<w)-1)^((1<<n)-1)}
 constants|={(1<<n)-1 for n in[8,16]};proposals={};searches=[];observation=observation or{'register_masks':{k:MASK for k in A.REG},'flags':S.FLAGS};masks=observation['register_masks'];liveflags=observation['flags']
 # Reuse an unchanged suffix so original flag-producing operations are retained.
 cases=[(keep,suffix)for keep in range(min(3,len(parts)))for suffix in range(min(3,len(parts)-keep))if keep+suffix<len(parts)]
 for keep,suffix in cases:
  start_model=S.evaluate(parts[:keep],mode);start_state=start_model['registers'];end=len(parts)-suffix if suffix else len(parts);middle=parts[keep:end];prefix_model=S.evaluate(parts[:end],mode);changed=[n for n,(a,b)in enumerate(zip(prefix_model['registers'],start_state))if not z3.is_true(z3.simplify(((a^b)&masks[A.REG[n]])==0))]
  head=tuple(parts[:keep]);tail=tuple(parts[end:])
  if not changed:
   codes=head+tail
   if codes!=tuple(parts):proposals[codes]={'parts':codes,'estimated_cycles':sum(estimate(x,mode,profile)for x in codes),'bytes':sum(map(len,codes))}
   continue
  if len(changed)!=1:continue
  dst=changed[0];last=next((i for i in reversed(prefix_model['instructions'])if i.operands and i.operands[0].type==S.C.X86_OP_REG and Q.aliases.get(i.reg_name(i.operands[0].reg),(None,))[0]==dst),None)
  if not last:continue
  alias=last.reg_name(last.operands[0].reg);slice_budget={**budget,'seconds_per_window':budget.get('search_seconds',1.5)/len(cases)};found,search=search_accumulator(start_state,prefix_model['registers'][dst],dst,alias,sources,constants,mode,profile,slice_budget,masks[A.REG[dst]]);search.update(unchanged_prefix_instructions=keep,unchanged_suffix_instructions=suffix);searches.append(search)
  # The affine grammar is an additional seed, independently checked below.
  width=last.operands[0].size*8
  if width in[16,32]:
   fresh_middle=S.evaluate(middle,mode);target=fresh_middle['registers'][dst]if width==32 else z3.Extract(15,0,fresh_middle['registers'][dst]);variables=initial if width==32 else[z3.Extract(15,0,x)for x in initial];form=L.affine(target,variables,width)
   if form:
    for codes in set(L.grammar(form,dst,width,mode))|signed_arithmetic_seeds(form,dst,width,mode):found.append({'parts':codes,'estimated_cycles':sum(estimate(x,mode,profile)for x in codes),'bytes':sum(map(len,codes))})
  for candidate in found:
   codes=head+tuple(candidate['parts'])+tail
   if codes==tuple(parts)or sum(map(len,codes))>budget['max_bytes']:continue
   proposals[codes]={'parts':codes,'estimated_cycles':sum(estimate(x,mode,profile)for x in codes),'bytes':sum(map(len,codes))}
 selected=pareto(list(proposals.values()));fast=sorted(proposals.values(),key=lambda x:(x['estimated_cycles'],x['bytes']));compact=sorted(proposals.values(),key=lambda x:(x['bytes'],x['estimated_cycles']));queue=[];used=set()
 # A data-only Pareto screen must not discard the flag-producing suffix before
 # its full-state proof. Reserve verifier slots for preserved-tail candidates.
 tail_preserved=[x for x in fast if x['parts']and x['parts'][-1]==parts[-1]][:4]
 for x in tail_preserved+selected+fast[:4]+compact[:4]:
  if x['parts']not in used:queue.append(x);used.add(x['parts'])
  if len(queue)>=12:break
 verified=[];proof_started=time.monotonic();proof_budget_exhausted=False
 for x in queue:
  if time.monotonic()-proof_started>budget.get('proof_seconds',3.0)or time.monotonic()-window_started>budget['seconds_per_window']:proof_budget_exhausted=True;break
  check=S.compare(parts,list(x['parts']),mode,timeout_ms=1500,live_register_masks=masks,live_flags=liveflags);verified.append({'parts':[c.hex()for c in x['parts']],'instructions':[i.mnemonic+' '+i.op_str for i in decode_parts(x['parts'],mode)],'bytes':x['bytes'],'estimated_cycles':x['estimated_cycles'],'whole_sequence_measured_cycles':None,'proof':check,'integration_approved':False})
 valid=[x for x in verified if x['proof'].get('equivalence')=='unsat'];baseline={'bytes':sum(map(len,parts)),'estimated_cycles':sum(estimate(p,mode,profile)for p in parts)}
 improving=[x for x in valid if x['estimated_cycles']<baseline['estimated_cycles'] or x['bytes']<baseline['bytes']]
 record={'mode':mode,'profile':profile,'original_parts':[p.hex()for p in parts],'original_instructions':[i.mnemonic+' '+i.op_str for i in ins],'original_bytes':baseline['bytes'],'original_estimated_cycles':baseline['estimated_cycles'],'SSA_registers':{k:e.sexpr()for k,e in zip(A.REG,model['registers'])},'SSA_flags':{k:e.sexpr()for k,e in model['flags'].items()},'observation':observation,'preconditions':{'SMT':'true','satisfiable':'sat','scope':'Unrestricted input registers; observation masks require their actual continuation witness and a separate exception/fetch certificate. All-entry/relocation gates remain mandatory.'},'searches':searches,'alternatives':verified,'estimated_Pareto_indices':[n for n,x in enumerate(verified)if x in pareto(improving+[baseline])],'measured_Pareto_indices':[],'proof_budget_exhausted':proof_budget_exhausted,'wall_seconds':time.monotonic()-window_started,'scratch_registers':0,'promotion':'not_promoted'};return record

if __name__=='__main__':
 import sys
 mode=32;asm=L.KS[32];texts=['imul eax,ebx,7','add eax,esi','cmp eax,16'];parts=[bytes(asm.asm(t)[0])for t in texts];r=optimize(parts,mode,sys.argv[1]if len(sys.argv)>1 else'386');(O/'beam-example.json').write_text(json.dumps(r,indent=2));print('Beam example alternatives',len(r['alternatives']),'functional proofs',sum(a['proof'].get('equivalence')=='unsat'for a in r['alternatives']),flush=True)
