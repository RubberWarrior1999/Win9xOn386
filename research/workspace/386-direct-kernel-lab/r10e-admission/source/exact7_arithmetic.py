"""Two bounded same-size alternatives for09C3; no new generated-code prototypes."""
from common import *
import sys,types
sys.path.insert(0,str(B/'source'));s=(D/'source/model_review.py').read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission'");m=types.ModuleType('e_exact7_model');exec(compile(s,'e-exact7-model','exec'),m.__dict__)
old='f7d86bc00603f0';variants=[('LEA_join','6bc0fa678d3406'),('CS_IMULimm16','2e69c0faff03f0')];rows=[]
for name,new in variants:
 assert len(bytes.fromhex(new))==7
 # ADD DL,22h at09CA is the original, shared flag-convergence join.
 r=m.check(old+'80c222',new+'80c222',16,[]);assert r['preconditions']=='sat' and r['normal_exit']=='unsat';rows.append({'name':name,'window_old':old,'window_new':new,'window_bytes':7,'proof_end':'09CDh,after original ADD DL,22h','proof':r,'integration_approved':False,'not_another_DF0_prototype':True})
write('exact7-arithmetic-proofs.json',{'rows':rows,'next_memory_access_after_flag_convergence':True,'relayout_or_NOP_required':False,'entries09C5_and09C8_require_closure':True,'same_size_does_not_prove_profitability':True});print('Proved2same-size arithmetic candidates through original flag join;measure before admission.',flush=True)
