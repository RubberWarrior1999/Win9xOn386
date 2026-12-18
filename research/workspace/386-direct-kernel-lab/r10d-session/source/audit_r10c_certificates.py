"""Replay historical SMT obligations with a separate nonvacuity check; no new runtime claims."""
from pathlib import Path
import sys,json,time,hashlib,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';C=P/'r10c-generated-code-contracts';O=P/'r10d-session'
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'));import z3
sys.path.insert(0,str(O/'source'));from session import update,checkpoint
a=json.loads((B/'recipe-superopt/generated-retired-analysis.json').read_text());jobs={}
for r in a['SMT_proofs']:
    for q in r.get('proofs',[]):jobs[q['SMT']]={'original_result':q['result'],'observation':q['observation']}
rows=[];start=time.perf_counter();parse_seconds=solve_seconds=0
for n,(name,prior) in enumerate(sorted(jobs.items())):
    p=Path(name);t=time.perf_counter();expr=z3.parse_smt2_file(str(p));parse_seconds+=time.perf_counter()-t
    assert len(expr)>=1
    feasible=z3.Solver();feasible.set(timeout=5000);feasible.add(*list(expr)[:-1]);t=time.perf_counter();f=str(feasible.check());solve_seconds+=time.perf_counter()-t
    s=z3.Solver();s.set(timeout=10000);s.add(*expr);t=time.perf_counter();status=str(s.check());elapsed=time.perf_counter()-t;solve_seconds+=elapsed
    record={'source':str(p),'SHA256':hashlib.sha256(p.read_bytes()).hexdigest(),'feasibility_without_final_counterexample_assertion':f,'query_result':status,**prior,'milliseconds':round(elapsed*1000,3),'historical_result_reproduced':status==prior['original_result'],'local_approval':f=='sat' and status=='unsat','coverage_reachability_observers_concurrency_approval':False}
    if status=='sat':record['counterexample']=str(s.model())[:12000]
    rows.append(record)
    if n%20==0:
        (O/'verifier-audit-progress.json').write_text(json.dumps({'done':n+1,'total':len(jobs),'rows':rows},indent=2),encoding='utf-8');print('SMT audit',n+1,'/',len(jobs),flush=True)
# Non-vacuity regression: a contradictory domain must never certify an arbitrary change.
x=z3.BitVec('domain_x',32);reg=[]
for label,pre in [('contradictory_domain',[x==0,x==1]),('feasible_domain',[x==0]),('DF_contradiction',[z3.Bool('DF'),z3.Not(z3.Bool('DF'))])]:
    q=z3.Solver();q.add(*pre);f=str(q.check());eq=z3.Solver();eq.add(*pre,x!=x+1);e=str(eq.check());reg.append({'name':label,'feasibility':f,'equivalence_difference':e,'approved':f=='sat' and e=='unsat'})
assert not any(r['approved'] for r in reg)
result={'historical_query_count':len(rows),'runtime_tests_new':0,'replayed_historical_obligations':rows,'nonvacuity_regressions':reg,'precondition_unsat_or_unknown':sum(r['feasibility_without_final_counterexample_assertion']!='sat' for r in rows),'historical_results_changed':sum(not r['historical_result_reproduced'] for r in rows),'parse_seconds':parse_seconds,'solver_seconds':solve_seconds,'wall_seconds':time.perf_counter()-start,'results':dict(collections.Counter(r['query_result'] for r in rows)),'scope':'SMT replay and feasibility only; these are not new Windows tests or complete block certificates.'}
(O/'verifier-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8');update('verifier',result='verifier-audit.json',closed='Comprobación SAT de dominios históricos y regresiones que rechazan equivalencias vacuas.');checkpoint('SMT-replay-nonvacuity')
print({k:v for k,v in result.items() if k not in ['replayed_historical_obligations','nonvacuity_regressions']},flush=True)
