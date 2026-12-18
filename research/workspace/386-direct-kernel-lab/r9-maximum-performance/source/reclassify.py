"""Remove only the debug veto. Keep every independent functional/entry veto."""
from pathlib import Path
import json,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r9-maximum-performance';R7=P/'r7-exception-audit';R8=P/'r8-prefix-movzx'
def main():
 exact=json.loads((R7/'exact-size-sites.json').read_text());review=[]
 for s in exact['sites']:
  blockers=[]
  if not s['strong_boundary']:blockers.append('execution boundary not confirmed')
  if s['known_interior_entries']:blockers.append('known interior/shared entry remains')
  if s['fixup_overlap']:blockers.append('relocation mapping remains')
  blockers += ['complete indirect-entry closure not proved','instruction-fetch residency or correct relocated-code recovery not proved','per-CPU installed-component performance and stability not proved']
  review.append({**s,'removed_veto':'old TF/#DB trace mismatch','remaining_blockers':blockers,'new_status':'local-functional-candidate-only','binary_change_applied':False,'promotion':'not_promoted'})
 bswap=json.loads((R7/'bswap-summary.json').read_text())['counts'];boolean=json.loads((R7/'boolean-summary.json').read_text())
 sequences=json.loads((R8/'lea-sequences/seed-proofs.json').read_text());seed=[]
 for r in sequences['cases']:
  proof=r['proof'];flag_problem=proof['undefined_original_flags']or proof['undefined_alternative_flags']or proof['defined_flag_equivalence']!='unsat'
  seed.append({'name':r['name'],'original':r['original'],'alternative':r['alternative'],'GPR_proof':proof['GPR_equivalence'],'defined_flag_proof':proof['defined_flag_equivalence'],'status':'needs-flag-liveness-not-debug-only'if flag_problem else'eligible-for-isolated-register-component-experiment','removed_veto':'retirement count/internal PCs/TF trace'if not proof['same_individual_sizes_and_PCs']else None,'Windows_integration_approved':False})
 corpus=[]
 for p in(R8/'lea-sequences/proofs').glob('*.json'):
  try:r=json.loads(p.read_text())
  except json.JSONDecodeError:continue
  for a in r.get('alternatives',[]):
   if a.get('GPR_equivalence')!='unsat'or a.get('defined_flag_equivalence')!='unsat':continue
   if a.get('undefined_original_flags')or a.get('undefined_alternative_flags'):status='pending-undefined-flag-liveness'
   elif a.get('strict_local_equivalence'):status='strict-local-reference-candidate'
   else:status='debug-veto-removed-functional-local-candidate'
   corpus.append({'shape':r['key'],'legacy_example_not_independent_code_evidence':r['example'],'all_architectural_state_requires_new_full_SSA_revalidation':True,'parts':r['parts'],'alternative_parts':a['parts'],'bytes_available_only_after_verified_relayout':a['bytes_saved_if_repacked'],'status':status,'integration_approved':False})
 report={'policy':'max-performance-1','strict_reference_unchanged':True,'bswap_retained_rejections':bswap,'bswap_628_operand_fault_counterexamples_not_recovered':bswap['counterexample_at_intermediate_exception'],'boolean_prior_counts':boolean,'exact_size_boolean_review':review,'sequence_component_review':seed,'available_sequence_catalogue_snapshot':corpus,'snapshot_counts':dict(collections.Counter(x['status']for x in corpus)),'other_families':{'IMUL':'Two withdrawn GLU sites remain rejected for CF/OF visible before a memory fault; not a debug-only rejection. Existing validated arithmetic remains the reference.','XADD_CMPXCHG':'No atomic or concurrency rejection is overridden; ordinary RAM, LOCK, return-value liveness and ring/IF constraints remain mandatory.','prefixes':'All-entry range/known-bit conditions, segments and memory exceptions remain mandatory. Raw jump-table pseudo-instructions remain rejected.','helpers':'Byte budgets may be reused only after all references, permissions and fault recovery are proved.'},'actual_Windows_bytes_recovered':0,'actual_Windows_trampolines_removed':0,'promotion':'not_promoted'}
 (O/'reclassification-final.json').write_text(json.dumps(report,indent=2));print('Reclassified',len(review),'Boolean exact-size proposals and',len(corpus),'available sequence proposals; BSWAP fault vetoes retained',flush=True)
if __name__=='__main__':main()
