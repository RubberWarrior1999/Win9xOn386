"""Fail-closed prefix domain and explicit USE16/32 replay of the local SSA model."""
from pathlib import Path
import sys,json,types,hashlib,time
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10d-session'
sys.path.insert(0,str(B/'source'))
s=(B/'source/recipe_superopt.py').read_text().replace('from lab import *','from lab import *\nO=Path('+repr(str(O))+')',1)
s=s.replace("F=O/'recipe-superopt'","F=O/'model-obligations'")
s=s.replace('    for i in ins:\n',"    for i in ins:\n        if any(p in [0xf0,0xf2,0xf3] for p in i.prefix):raise ValueError('LOCK/REP require a separate atomic or string-iteration model')\n",1)
s=s.replace("segment='DS';address=z3.BitVec('DS_base',32)+offset","segment={0x26:'ES',0x2e:'CS',0x36:'SS',0x3e:'DS',0x64:'FS',0x65:'GS'}.get(i.prefix[1],'DS');address=z3.BitVec(segment+'_base',32)+offset")
R=types.ModuleType('r10d_model');R.__file__=str(O/'source/model_review.py');exec(compile(s,'r10d-local-model','exec'),R.__dict__)
z3=R.z3
def evaluate(raw,mode=32):
 R.MD=R.S.A.MDS[mode];return R.evaluate(raw)
def check(old,new,mode=32,pre=()):
 feasible=z3.Solver();feasible.set(timeout=10000);feasible.add(*pre);f=feasible.check()
 if f!=z3.sat:return {'preconditions':str(f),'accepted':False,'reason':'infeasible_or_unknown_domain'}
 a=evaluate(bytes.fromhex(old),mode);b=evaluate(bytes.fromhex(new),mode)
 conditions=[x!=y for x,y in zip(a['registers'],b['registers'])]+[a['memory']!=b['memory']]
 undef=[]
 for flag in R.S.FLAGS:
  if R.defined(a['flags'][flag]):conditions.append(a['flags'][flag]!=b['flags'][flag])
  else:undef.append(flag)
 same=len(a['accesses'])==len(b['accesses']);fault=[]
 if same:
  for x,y in zip(a['accesses'],b['accesses']):
   if (x['kind'],x['segment'],x['width'])!=(y['kind'],y['segment'],y['width']):same=False;break
   conditions.extend([x['offset']!=y['offset'],x['linear']!=y['linear']])
   fault.extend([v!=w for v,w in zip(x['registers'],y['registers'])]+[x['memory']!=y['memory'],x['offset']!=y['offset'],x['linear']!=y['linear']])
   for flag in R.S.FLAGS:
    if R.defined(x['flags'][flag]):fault.append(x['flags'][flag]!=y['flags'][flag])
 result={'preconditions':'sat','mode':mode,'old':old,'new':new,'undefined_original_flags':undef,'memory_trace_shape_equal':same,'integration_approved':False}
 for name,cc in [('normal_exit',conditions),('operand_fault',fault)]:
  q=z3.Solver();q.set(timeout=10000);q.add(*pre,z3.Or(*cc) if same else z3.BoolVal(True));r=q.check();result[name]=str(r)
  query=q.to_smt2();digest=hashlib.sha256(query.encode()).hexdigest();dest=O/'model-obligations'/f'{digest}.smt2'
  if not dest.exists():dest.write_text(query)
  result[name+'_SMT']=str(dest)
  if r==z3.sat:result[name+'_counterexample']=str(q.model())
 return result
def main():
 tests=[];DF=z3.Bool('initial_DF')
 for mode,old,new,pre in [
  (16,'f7d86bc00603f0','6bc0fa03f0',[]),
  (32,'26890783c70483c608','ab83c608',[z3.Not(DF)]),
  (32,'8b0683c60483c608268907','ad83c608268907',[z3.Not(DF)]),
  (32,'8d7f03268947fd83ef0483c608','8d7f038d7ffdab8d7f0383c608',[DF]),
  (32,'268947fd83ef0483c608','8d7ffdab8d7f0383c608',[DF]),
  (16,'8b0483c60283c608268905','ad83c608268905',[z3.Not(DF)]),
  (32,'648b068d7604','64ad',[z3.Not(DF)]),
 ]:
  tests.append(check(old,new,mode,pre))
 negatives=[]
 for raw in ['f00106','f087c0','f3ad','f2ab']:
  try:evaluate(bytes.fromhex(raw));negatives.append({'bytes':raw,'rejected':False})
  except (ValueError,KeyError) as e:negatives.append({'bytes':raw,'rejected':True,'reason':str(e)})
 assert all(x['rejected'] for x in negatives)
 # Unequal FS and DS contents must remain observably distinct.
 a=evaluate(bytes.fromhex('64ad'));b=evaluate(bytes.fromhex('ad'));q=z3.Solver();q.add(a['registers'][0]!=b['registers'][0]);assert q.check()==z3.sat
 contradictions=check('31c0','31c9',pre=[z3.BitVec('x',32)==0,z3.BitVec('x',32)==1]);assert contradictions['preconditions']=='unsat' and not contradictions['accepted']
 report={'tests':tests,'invalid_or_unmodeled_prefix_controls':negatives,'segment_override_FS_vs_DS_counterexample':str(q.model()),'contradictory_preconditions':contradictions,'historical_current_157_inputs_not_claimed_invalid':True,'separate_unclosed_gates':['instruction_fetch','segmentation_descriptor_permissions','partial_memory_write_restart','concurrency','code_observers','all_entries','measured_profitability'],'raw_flags_capture_caveat':'Observer cpu_state.flags may contain lazy arithmetic flags; treat as raw until lazy-state audit is closed.'}
 (O/'model-domain-review.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print([(x['mode'],x['normal_exit'],x['operand_fault']) for x in tests],flush=True)
if __name__=='__main__':main()
