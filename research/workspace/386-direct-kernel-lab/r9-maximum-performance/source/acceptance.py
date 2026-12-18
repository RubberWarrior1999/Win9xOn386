"""Independent strict and maximum-performance acceptance; unknown is not pass."""
from pathlib import Path
import json
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r9-maximum-performance'
FUNCTIONAL_GATES=['functional_equivalence','needed_values','atomicity_memory_order','permissions_COW','exception_recovery','calling_convention_stack','ring_isolation','all_entries_and_references','relocations','preconditions_all_entries','CPU_profile_and_native_route','debugger_works_on_new_code']
PROMOTION_GATES=['component_tests','concurrency','exceptions','installation','boot','desktop','applications','extended_stability','reproducible_same_config_gain']
def decision(gates,line='maximum_performance',promote=False):
 failed=[k for k in FUNCTIONAL_GATES if gates.get(k)=='failed'];pending=[k for k in FUNCTIONAL_GATES if gates.get(k)!='passed'and k not in failed]
 if failed:return {'status':'rejected-functional-or-safety','failed':failed,'pending':pending}
 if line=='strict'and gates.get('strict_debug_equivalence')!='passed':return {'status':'rejected-or-pending-strict-debug','pending':pending}
 if pending:return {'status':'pending-mandatory-proofs','pending':pending}
 if gates.get('profile_gain')!='passed':return {'status':'retain-original-no-demonstrated-profile-gain'}
 if promote:
  remaining=[k for k in PROMOTION_GATES if gates.get(k)!='passed']
  if remaining:return {'status':'experimental-not-promoted','pending_validation':remaining}
  return {'status':'eligible-for-promotion'}
 return {'status':'eligible-for-isolated-binary-experiment','debug_trace_changes_accepted':line=='maximum_performance'and gates.get('strict_debug_equivalence')!='passed'}
def tests():
 good={k:'passed'for k in FUNCTIONAL_GATES};good.update(profile_gain='passed',strict_debug_equivalence='failed');rows=[]
 assert decision(good)['status']=='eligible-for-isolated-binary-experiment';assert decision(good,'strict')['status']=='rejected-or-pending-strict-debug';rows.append({'name':'debug-only-difference','maximum':decision(good),'strict':decision(good,'strict')})
 for gate in FUNCTIONAL_GATES:
  g={**good,gate:'failed'};assert decision(g)['status']=='rejected-functional-or-safety';rows.append({'name':gate,'result':decision(g)})
 assert decision({**good,'preconditions_all_entries':'unknown'})['status']=='pending-mandatory-proofs'
 assert decision({**good,'profile_gain':'unknown'})['status']=='retain-original-no-demonstrated-profile-gain'
 assert decision(good,promote=True)['status']=='experimental-not-promoted';rows.append({'name':'no-promotion-without-Windows-validation','result':decision(good,promote=True)})
 (O/'acceptance-tests.json').write_text(json.dumps({'cases':rows,'failures':0},indent=2));print('Acceptance policy tests passed',len(rows),flush=True)
if __name__=='__main__':tests()
