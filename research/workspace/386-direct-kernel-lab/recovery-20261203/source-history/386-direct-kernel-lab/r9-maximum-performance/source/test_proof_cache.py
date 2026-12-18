"""Replay permanent counterexamples from the exact saved SMT query."""
import full_ssa as S
import json
z=S.z3
def code(text):return [bytes(S.L.KS[32].asm(x)[0])for x in text]
def main():
 rows=[]
 cases=[('overflow-is-observable',code(['imul eax,ebx,2']),code(['lea eax,[ebx+ebx]'])),('undefined-choice-is-not-debug-only',code(['shl eax,1']),code(['add eax,eax']))]
 for name,a,b in cases:
  first=S.compare(a,b,32);again=S.compare(a,b,32)
  assert first['equivalence']==again['equivalence']=='sat'
  assert first['query_sha256']==again['query_sha256']and again['proof_cache_reused']
  query=(S.O/'superopt/proofs'/(first['query_sha256']+'.smt2')).read_text();solver=z.Solver();solver.from_string(query)
  for k,v in first['counterexample'].items():solver.add(z.BitVec(k,32)==int(v,16))
  for k,v in first['counterexample_initial_flags'].items():solver.add(z.Bool('initial_'+k)==v)
  for k,v in first.get('counterexample_undefined_choices',{}).items():solver.add((z.Bool(k)if v['sort']=='Bool'else z.BitVec(k,v['width']))==(v['value']if v['sort']=='Bool'else int(v['value'],16)))
  assert str(solver.check())=='sat'
  rows.append({'name':name,'query_sha256':first['query_sha256'],'normalized_cache_reused':True,'saved_witness_replayed':'sat'})
 a=code(['lea eax,[ebx+ebx]']);b=code(['mov eax,0']);ebx=z.BitVec('ebx',32)
 unconditional=S.compare(a,b,32);conditional=S.compare(a,b,32,preconditions=[ebx==0]);infeasible=S.compare(a,b,32,preconditions=[ebx==0,ebx==1])
 assert unconditional['equivalence']=='sat'and conditional['equivalence']=='unsat'and unconditional['query_sha256']!=conditional['query_sha256']
 assert infeasible['equivalence']=='not_proved'
 stack=S.compare([],code(['add esp,4']),32,live_registers=['eax'],live_flags=[]);assert stack['equivalence']=='sat'
 report={'counterexample_replays':rows,'preconditions_separate_cache_keys':True,'infeasible_preconditions_not_approved':True,'ESP_forced_live':True,'Windows_changes':0}
 (S.O/'proof-cache-tests.json').write_text(json.dumps(report,indent=2));print('Normalized proof cache and permanent counterexample replay passed',flush=True)
if __name__=='__main__':main()
