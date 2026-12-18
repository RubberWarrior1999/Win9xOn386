"""Per-prototype obligations: local SMT is not global integration authority."""
from pathlib import Path
import json,csv,collections
from model_review import check,z3,P,B,O
C=P/'r10c-generated-code-contracts'
def main():
 a=json.loads((B/'recipe-superopt/generated-retired-analysis.json').read_text());old=[r for r in a['objects'] if r['case']=='retired-original-am386' and 'compact_prototype' in r];assert len(old)==157
 pre={r['object']:r for r in json.loads((C/'prototype-precondition-review.json').read_text())['records']};memo={};rows=[]
 for r in old:
  closed=[];failed=[];blocked=[];proofs=[]
  for chunk in r['approved_replacement_chunks']:
   p=chunk['proof'];key=(p['original'],p['alternative']);
   if key not in memo:memo[key]=check(*key,32,[z3.Not(z3.Bool('initial_DF'))])
   proofs.append(memo[key])
  if all(x['preconditions']=='sat' and x['normal_exit']=='unsat' and x['operand_fault']=='unsat' and x['memory_trace_shape_equal'] for x in proofs):closed+=['local_feasible_DF0','local_normal_exit','local_operand_fault_registers_flags','local_memory_width_segment_order']
  else:failed.append('local_model_replay')
  if pre[r['record']]['no_synchronous_DF_write_or_opaque_call_in_complete_CFG']:closed.append('synchronous_DF_invariance_in_known_CFG')
  if r['snapshot_and_observed_instruction_starts_valid']:closed.append('observed_instruction_starts_in_CFG')
  if all(x['disjoint_from_generated_object'] and x['no32bit_linear_wrap'] for x in r['data_segments']):closed.append('observed_entry_data_code_separation')
  # These are obligations, not facts inferred from having seen one run.
  blocked+=['all_far_and_indirect_entries_after_compaction','all_code_read_copy_alias_observers','full_buffer_lifetime_and_concurrent_consumers','Windows_handler_restart_and_DF_restoration','partial_store_and_segment_fault_contract','486_native_generation_path_selection','new_protocol_cost_in_this_block','experimental_installation_and_stability']
  rows.append({'object':r['record'],'entry_hex':hex(r['entry']),'source_sha256':r['object_sha256'],'prototype_sha256':r['compact_prototype']['sha256'],'potential_bytes':r['compact_prototype']['gross_bytes_recovered'],'certified_persistent_free_bytes':0,'historical_projected_cycles_unvalidated':sum(c.get('projected_model_cycles_saved_if_microcost_transfers') or 0 for c in r['approved_replacement_chunks']),'closed':closed,'failed':failed,'blocked':blocked,'proofs':proofs,'integration_approved':False})
 report={'prototype_count':len(rows),'unique_local_chunk_pairs':len(memo),'local_replay_failed':sum(bool(x['failed']) for x in rows),'fully_certified':0,'new_Windows_integrations':0,'potential_bytes':sum(x['potential_bytes'] for x in rows),'certified_persistent_free_bytes':0,'recovered_bytes_assigned_to_helpers':0,'rows':rows,'SCC_is_not_a_proof':True,'finite_trace_does_not_close_all_reachable_paths':True}
 (O/'acceptance-157.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 with (O/'acceptance-157.csv').open('w',newline='',encoding='utf-8') as f:
  fields=['object','entry_hex','source_sha256','potential_bytes','certified_persistent_free_bytes','historical_projected_cycles_unvalidated','closed','failed','blocked','integration_approved'];w=csv.DictWriter(f,fields,extrasaction='ignore');w.writeheader()
  for r in rows:w.writerow({**r,**{k:'; '.join(r[k]) for k in ['closed','failed','blocked']}})
 print({k:v for k,v in report.items() if k!='rows'},flush=True)
if __name__=='__main__':main()
