"""Separate endpoint equality, common fetch fault and strict debug equivalence."""
from pathlib import Path
import json
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r8-prefix-movzx/lea-sequences';CPUS=['386','dx2','dx4','am5x86']
def norm(x):
 y=list(x);y[14]&=65535;return y
def main():
 rows=[];timing=[]
 for cpu in CPUS:
  r=json.loads((O/'exception-lab'/cpu/'results.json').read_text());assert r['status']==1 and not r['host_window_visible'];assert len(r['cases'])==24
  for at in range(0,24,2):
   a,b=r['cases'][at:at+2];ae=[norm(x)for x in a['events']];be=[norm(x)for x in b['events']];af=norm(a['final_state']);bf=norm(b['final_state']);family=a['family'];mode=a['mode'];assert len(af)==len(bf)==21
   # Every final full GPR agrees, even in transformations rejected for TF/AF.
   assert af[6:14]==bf[6:14],(cpu,family,'GPR endpoint mismatch')
   strict=ae==be and af==bf;faults_a=[x for x in ae if x[0]==14];faults_b=[x for x in be if x[0]==14]
   if mode==2:
    assert len(ae)==len(be)==1 and ae[0][5]&1 and be[0][5]&1
    assert ae[0][20]&1 and be[0][20]&1 # DR7 local enable at fault.
    assert ae[0][2]&0x10000 and be[0][2]&0x10000 # saved RF for restart.
   if mode==1:assert all(x[0]==1 and x[2]&0x100 and x[5]&0x4000 for x in ae+be)
   if mode==10:assert len(faults_a)==len(faults_b)==1 and faults_a==faults_b
   if family in ['LEA-LEA-fusion','MOV-LEA-fusion']and mode in [1,10]:assert not strict and len(ae)==len(be)+1
   if family=='two-exact-size-prefix-removals':assert strict,(cpu,family,mode,'strict trace mismatch')
   rows.append({'cpu':cpu,'family':family,'mode':mode,'original_vectors':[x[0]for x in ae],'alternative_vectors':[x[0]for x in be],'full_GPR_endpoint_equal':True,'final_EFLAGS_xor':hex(af[2]^bf[2]),'recorded_full_context_and_trace_equal':strict,'common_first_fetch_fault_equal':bool(faults_a)and faults_a==faults_b,'all_possible_memory_fault_contexts_certified':False,'saved_RF_TF_DR6_DR7_checked':True,'integration_approved':False})
  t=json.loads((O/'timing'/cpu/'results.json').read_text());assert not t['host_window_visible']
  for q in t['tests']:timing.append({'cpu':cpu,**{k:q[k]for k in ['name','old_bytes','new_bytes','old_median','new_median','PIT_ticks_saved','approx_interpreter_cycles_saved_per_call','harness_percent_reduction']}})
 report={'paired_real_IDT_cases':len(rows),'cases':rows,'timing_comparisons':timing,'scope':'Synthetic complete sequences on pinned 86Box interpreter. CS normalized to its defined 16-bit selector; all eight full GPRs, EFLAGS, EIP, CR2/error, DR6, DR7 and other segments retained. Same-count alternative still requires same size, PCs and every boundary state. A common fetch fault is not all possible intermediate faults. No Windows binary or ISO modified.'};(O/'verified-experiments.json').write_text(json.dumps(report,indent=2));(O/'permanent-regression-fixtures.json').write_text(json.dumps({'expected_rejections':[x for x in rows if not x['recorded_full_context_and_trace_equal']],'strict_positive_control':[x for x in rows if x['family']=='two-exact-size-prefix-removals'],'source_replay':'source/lea_sequence_exceptions.py; source/verify_lea_sequences.py'},indent=2));print('Verified',len(rows),'paired sequence cases and',len(timing),'CPU timing comparisons',flush=True)
if __name__=='__main__':main()
