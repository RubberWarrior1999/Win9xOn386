"""386 bit-vector SSA: partial registers and complete double-width products."""
from pathlib import Path
import sys,itertools,json,hashlib,functools,re
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');R8=P/'r8-prefix-movzx';O=P/'r9-maximum-performance';sys.path.insert(0,str(R8/'source'));import lea_sequences as L
Q=L.Q;A=L.A;C=A.C;z3=A.z3;ids=itertools.count();FLAGS=['CF','PF','AF','ZF','SF','OF'];BITS={'CF':0,'PF':2,'AF':4,'ZF':6,'SF':7,'OF':11}
SUPPORTED=L.ALLOWED|{'mul','shld','shrd','rol','ror','cmp','test'}
def unknown(w,tag):return z3.BitVec('undefined_'+tag+'_'+str(next(ids)),w)
def ub(tag):return z3.Bool('undefined_'+tag+'_'+str(next(ids)))
def parity(v):return z3.Not(functools.reduce(z3.Xor,[z3.Extract(n,n,v)==1 for n in range(8)]))
def szp(f,v):f.update(SF=z3.Extract(v.size()-1,v.size()-1,v)==1,ZF=v==0,PF=parity(v))
def val(i,o,state,w=None):return Q.operand(i,o,state,w)
def shift(i,state,f):
 ops=i.operands;w=ops[0].size*8;a=val(i,ops[0],state);m=i.mnemonic;double=m in['shld','shrd'];countop=ops[2]if double else ops[1];count=Q.resize(val(i,countop,state),w)&31;zero=count==0;old=dict(f)
 if double:
  b=val(i,ops[1],state,w);valid=z3.ULT(count,w);left=m=='shld';v=(a<<count)|z3.LShR(b,z3.BitVecVal(w,w)-count)if left else z3.LShR(a,count)|(b<<(z3.BitVecVal(w,w)-count));v=z3.If(valid,v,unknown(w,m+'_data'));cf=z3.Extract(0,0,z3.LShR(a,z3.BitVecVal(w,w)-count))==1 if left else z3.Extract(0,0,z3.LShR(a,count-1))==1
  szp(f,v);f['CF']=z3.If(valid,cf,ub(m+'_CF'));f['OF']=ub(m+'_OF');f['AF']=ub(m+'_AF')
  for k in FLAGS:f[k]=z3.If(valid,f[k],ub(m+'_'+k))
 elif m in['rol','ror']:
  n=count&(w-1);v=z3.RotateLeft(a,n)if m=='rol'else z3.RotateRight(a,n);f['CF']=z3.Extract(0,0,v)==1 if m=='rol'else z3.Extract(w-1,w-1,v)==1
  # Multi-wrap narrow rotates retain a conservative CF gate for the 386.
  f['CF']=z3.If(z3.ULT(count,w),f['CF'],ub(m+'_multiwrap_CF'));single=z3.Xor(z3.Extract(w-1,w-1,v)==1,f['CF'])if m=='rol'else z3.Extract(w-1,w-1,v)!=z3.Extract(w-2,w-2,v)
  f['OF']=z3.If(count==1,single,ub(m+'_OF'))
 else:
  left=m in['shl','sal'];v=a<<count if left else z3.LShR(a,count)if m=='shr'else a>>count;szp(f,v);cf=z3.Extract(0,0,z3.LShR(a,z3.BitVecVal(w,w)-count))==1 if left else z3.Extract(0,0,z3.LShR(a,count-1))==1;f['CF']=z3.If(z3.ULE(count,w),cf,ub(m+'_CF'));single=z3.Xor(z3.Extract(w-1,w-1,v)==1,f['CF'])if left else z3.Extract(w-1,w-1,a)==1 if m=='shr'else z3.BoolVal(False);f['OF']=z3.If(count==1,single,ub(m+'_OF'));f['AF']=ub(m+'_AF')
 v=z3.If(zero,a,v);Q.regwrite(state,i.reg_name(ops[0].reg),v)
 for k in FLAGS:f[k]=z3.If(zero,old[k],f[k])
 return state,f

def step(i,state,f):
 m=i.mnemonic;ops=i.operands
 if m not in SUPPORTED:raise ValueError('Unsupported instruction: '+m)
 if any(o.type==C.X86_OP_REG and i.reg_name(o.reg)not in Q.aliases for o in ops):raise ValueError('Non-GPR architectural state is not elided or modelled as a no-op')
 prefixes,_=A.prefixes(bytes(i.bytes))
 if any(p in prefixes for p in[0xf0,0xf2,0xf3])or any(prefixes.count(p)>1 for p in[0x66,0x67]):raise ValueError('Uncertified LOCK/REP/repeated-size prefix is a barrier')
 if any(o.type==C.X86_OP_MEM for o in ops)and m!='lea':raise ValueError('Operand memory is an exception/ordering barrier, not elided')
 if m in['mul','imul']and len(ops)==1:
  w=ops[0].size*8;a=Q.regread(state,'al'if w==8 else'ax'if w==16 else'eax');b=val(i,ops[0],state,w);signed=m=='imul';ext=z3.SignExt if signed else z3.ZeroExt;product=ext(w,a)*ext(w,b);low=z3.Extract(w-1,0,product);high=z3.Extract(2*w-1,w,product)
  if w==8:Q.regwrite(state,'ax',product)
  else:Q.regwrite(state,'ax'if w==16 else'eax',low);Q.regwrite(state,'dx'if w==16 else'edx',high)
  overflow=product!=z3.SignExt(w,low)if signed else high!=0;f.update(CF=overflow,OF=overflow)
  for k in['SF','ZF','AF','PF']:f[k]=ub(m+'_'+k)
  return state,f
 if m in['shl','sal','shr','sar','rol','ror','shld','shrd']:return shift(i,state,f)
 if m in['cmp','test']:
  a=val(i,ops[0],state);b=val(i,ops[1],state,a.size());v=a-b if m=='cmp'else a&b;Q.setflags(f,a,b,v,'sub'if m=='cmp'else'and');f['AF']=z3.Extract(4,4,a^b^v)==1 if m=='cmp'else ub('test_AF');return state,f
 return L.flags_step(i,state,f)[:2]

def evaluate(parts,mode):
 state=[z3.BitVec(n,32)for n in A.REG];flags={k:z3.Bool('initial_'+k)for k in FLAGS};trace=[];instructions=[]
 for raw in parts:
  i=next(A.MDS[mode].disasm(raw,0),None)
  if not i or i.size!=len(raw):raise ValueError('Instruction boundary decode failed')
  state,flags=step(i,list(state),dict(flags));state=[z3.simplify(x)for x in state];flags={k:z3.simplify(v)for k,v in flags.items()};trace.append((list(state),dict(flags)));instructions.append(i)
 return {'registers':state,'flags':flags,'trace':trace,'instructions':instructions}

def variables(expr):
 out={};todo=[expr];seen=set()
 while todo:
  e=todo.pop();ident=e.get_id()
  if ident in seen:continue
  seen.add(ident)
  if z3.is_const(e)and e.decl().kind()==z3.Z3_OP_UNINTERPRETED:out[str(e)]=e
  else:todo.extend(e.children())
 return out
def compare(old,new,mode,preconditions=(),live_registers=None,live_flags=None,timeout_ms=1500,save=True,maximum_SMT_bytes=262144,live_register_masks=None):
 a=evaluate(old,mode);b=evaluate(new,mode);registers=list(live_registers)if live_registers is not None else list(A.REG);flags=live_flags if live_flags is not None else FLAGS
 if'esp'not in registers:registers.append('esp')
 masks={k:(live_register_masks or{}).get(k,0xffffffff)for k in registers};masks['esp']=0xffffffff
 pre=z3.Solver();pre.set(timeout=timeout_ms);pre.add(*preconditions);feasible=str(pre.check());r={'preconditions_satisfiable':feasible,'live_registers':registers,'live_register_masks':{k:hex(v)for k,v in masks.items()},'live_flags':flags,'bits_checked':'full 32-bit parents and explicit observed masks; MUL/IMUL implicit products up to 64 bits are modelled before liveness','original_bytes':[x.hex()for x in old],'alternative_bytes':[x.hex()for x in new]}
 if feasible!='sat':return {**r,'equivalence':'not_proved','reason':'unsatisfiable or unknown precondition; no vacuous approval'}
 conditions=[((a['registers'][A.REG.index(k)]^b['registers'][A.REG.index(k)])&masks[k])!=0 for k in registers]+[a['flags'][k]!=b['flags'][k]for k in flags];s=z3.Solver();s.add(*preconditions,z3.Or(*conditions));query=s.to_smt2()
 # Alpha-normalize only fresh undefined choices, retaining their identities and
 # sorts. Preconditions and every observation stay inside the hashed query.
 names={}
 def normalized(match):
  name=match.group(0)
  if name not in names:names[name]='undefined_choice_'+str(len(names))
  return names[name]
 query=re.sub(r'\b(?:[A-Za-z0-9_]*_)?undefined_[A-Za-z0-9_]+\b',normalized,query)
 bindings={}
 def normalized_let(match):
  name=match.group(0)
  if name not in bindings:bindings[name]='local_binding_'+str(len(bindings))
  return bindings[name]
 query=re.sub(r'[?$]x[0-9]+',normalized_let,query)
 s=z3.Solver();s.set(timeout=timeout_ms);s.from_string(query);h=hashlib.sha256(query.encode()).hexdigest()
 if len(query.encode())>maximum_SMT_bytes:return {**r,'equivalence':'unknown','reason':'SMT_size_budget_exhausted','query_sha256':h,'query_bytes':len(query.encode()),'functional_local_proof':False,'integration_approved':False}
 cachedir=O/'superopt/proof-cache-v2';cachedir.mkdir(parents=True,exist_ok=True);cache=cachedir/(h+'.json');saved=json.loads(cache.read_text())if cache.exists()else None;reuse=saved and(saved['status']in['sat','unsat']or saved.get('timeout_ms',0)>=timeout_ms);status=saved['status']if reuse else str(s.check());r.update(equivalence=status,query_sha256=h,proof_cache_reused=bool(reuse),undefined_effects_requiring_liveness=sorted({n for e in a['registers']+b['registers']+list(a['flags'].values())+list(b['flags'].values())for n in variables(e)if n.startswith('undefined_')or'_undefined_'in n}))
 if save:
  d=O/'superopt/proofs';d.mkdir(parents=True,exist_ok=True);p=d/(h+'.smt2')
  if not p.exists():p.write_text(query)
 if status=='sat':
  if reuse:r.update({k:saved[k]for k in ['counterexample','counterexample_initial_flags','counterexample_undefined_choices']if k in saved})
  else:
   model=s.model();r['counterexample']={n:hex(model.eval(z3.BitVec(n,32),model_completion=True).as_long())for n in A.REG};r['counterexample_initial_flags']={k:z3.is_true(model.eval(z3.Bool('initial_'+k),model_completion=True))for k in FLAGS}
   choices={}
   for d in model.decls():
    if 'undefined'in d.name():
     v=model[d];choices[d.name()]={'sort':'Bool','value':z3.is_true(v)}if z3.is_bool(v)else{'sort':'BitVec','width':v.size(),'value':hex(v.as_long())}
   r['counterexample_undefined_choices']=choices
 if not reuse:cache.write_text(json.dumps({'status':status,'timeout_ms':timeout_ms,'solver':z3.get_version_string(),**{k:r[k]for k in ['counterexample','counterexample_initial_flags','counterexample_undefined_choices']if k in r}},indent=2))
 r['functional_local_proof']=status=='unsat';r['integration_approved']=False;return r

if __name__=='__main__':
 print('Full 386 SSA supports',sorted(SUPPORTED),'with double-width multiplication and conservative undefined-state gates')
