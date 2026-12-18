"""Keep CPU choices separate; local RAM/REP costs are not a Windows speedup."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
cpus=['386','dx2','dx4','am5x86','am5x86_160'];out=[]
for cpu in cpus:
 name=f'integration-round2/timing-P5-local-r1/{cpu}/results.json';d=read(name)
 assert d['model_only'] and d['body_mode']==32 and not d['host_window_visible'] and all(c['expected_full_registers_and_memory_verified'] for c in d['untimed_native_full_state_controls'])
 rows=[s for s in d['summary']if s['case']in ['P5','COPY7_to2']]
 exec16=next(s['cycles_saved_per_operation']for s in rows if s['case']=='P5'and s['unroll']==16)
 copy16=next(s['cycles_saved_per_operation']for s in rows if s['case']=='COPY7_to2'and s['unroll']==16)
 out.append({'cpu':cpu,'source':name,'source_sha256':sha(E/name),'rows':rows,'u16_conditional_236_execution_local_budget':236*exec16+copy16,'actual_full_generator_cost_measured':False,'actual_Windows_AB_measured':False,'native_route_policy':'Retain native 486 path: local execution regresses'if exec16<0 else'386 candidate only, subject to open functional contracts and actual Windows cost','note':'REP7→2 comparison changes the generated payload/count intentionally; not a same-output standalone generator equivalence proof.'})
write('integration-round2/P5-five-profile-cost-ledger.json',{'UTC':now(),'profiles':out,'amortization':'Local model budget = N * execution_cycles_saved + copy_cycles_saved - additional_generator_overhead. Unknown last term and real memory type prohibit declaring an actual Windows break-even.','selected_FE_observed_starts':236,'measurement_scope':'86Box interpreter PIT, RAM word store at odd address, USE32; generation microcopy is address16 REP MOVSB. Not Intel documented timings, MMIO/banked timing, full generation, or Windows performance.','Windows_admission':False,'Windows_optimizations_integrated':0})
print([(r['cpu'],round(r['u16_conditional_236_execution_local_budget'],3))for r in out])
