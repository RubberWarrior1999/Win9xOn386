"""Fresh only the five relevant local certificates; preserve all R10d artifacts."""
from common import *
import sys,types
sys.path.insert(0,str(B/'source'))
s=(D/'source/model_review.py').read_text().replace("O=P/'r10d-session'","O=P/'r10e-admission'");m=types.ModuleType('e_model');exec(compile(s,'private-R10e-proof-model','exec'),m.__dict__)
rows=[]
for c in read('five-candidates.json')['selected']:
 r=m.check(c['old'],c['new'],c['mode'],[m.z3.Not(m.z3.Bool('initial_DF'))]);assert r['preconditions']=='sat' and r['normal_exit']=='unsat' and r['operand_fault']=='unsat';rows.append({'id':c['id'],**r})
write('fresh-five-local-proofs.json',{'rows':rows,'all_five_domains_feasible':True,'only_selected_existing_pairs_reproved':True,'global_admission':False});print('Fresh5selected pair certificates:SAT domains,normal/faultUNSAT;global gates remain separate.',flush=True)
