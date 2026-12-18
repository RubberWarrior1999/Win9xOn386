"""Bounded interpretation of the existing complete FE-A3 evidence."""
from common import *
import gzip,collections
from resources import require,sample
require('hot-path-and-selected-lifetime-composition',5_000_000)
hot=read('hot-form-reconstruction.json');indices=set(hot['object_indices']);objects=json.loads((D/'windows/fe-A3/generated-objects.json').read_text())['objects'];counts=collections.Counter();sources=collections.Counter();examples=[];copycounts=collections.Counter()
for line in gzip.open(D/'windows/fe-A3/full-generated-PF.jsonl.gz','rt'):
 r=json.loads(line)
 if r['object'] not in indices:continue
 pre,ret=r['pre'],r['first_return'];changed=pre[13]!=ret[13] or pre[16]!=ret[16];counts['bank_update_with_segment_base_change' if changed else 'no_segment_base_change']+=1;counts['error_'+str(r['error'])]+=1;counts['same_GPR_at_first_return']+=pre[22:30]==ret[22:30];counts['same_DF_at_first_return']+=(pre[7]&0x400)==(ret[7]&0x400)
 assert r['reentry_completed'] if 'reentry_completed' in r else True
for line in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt'):
 r=json.loads(line)
 if not r['completed'] or not r['bytes_match']:continue
 # Copy indices delimit observed epochs; ranges are not global ownership claims.
 owners=[o for o in objects if o['index'] in indices and o['first_copy']<=r['index']<=o['last_copy'] and o['base']==r['destination_base']]
 if not owners:continue
 sources[(r['source_segment'],r['source'],r['length'])]+=1;copycounts['completed_matching_copy_events']+=1
instructions=hot['instructions'];groups=collections.Counter()
for i in instructions:
 text=i['instruction'];n=i['completed_count']
 if text.startswith('mov al,') or text.startswith('mov ah,'):groups['source_byte_loads']+=n
 elif text.startswith('mov ecx, dword ptr es:'):groups['destination_DWORD_reads']+=n
 elif text.startswith('mov dword ptr es:'):groups['destination_DWORD_writes']+=n
 elif text.startswith('dec dword ptr ss:'):groups['stack_row_counter_RMW']+=n
 elif text.startswith(('jne ','ljmp ')):groups['control_transfers']+=n
 else:groups['register_arithmetic_and_setup']+=n
assert sum(groups.values())==456980
result={'evidence_origin':'Frozen R10d FE-A3, newly classified in R10e; no new execution frequency asserted.','objects':sorted(indices),'phase':1,'semantic_operation':'Descending source-byte assembly and destination DWORD XOR read/modify/write in32DWORD row bodies.','rows_executed':1280,'DWORD_updates_completed':40960,'inner_iterations':20480,'source_read_order_relative_to_old_ESI':[-1,0,-3,-2],'source_and_destination_inner_stride':-4,'inner_unroll':2,'inner_iterations_per_row':16,'row_adjust_after_inner_bytes':-512,'total_row_stride_bytes':-640,'instruction_groups':dict(groups),'PF_classification':dict(counts),'copy_sources':[{'segment':s,'offset':hex(o),'length':n,'events':k} for (s,o,n),k in sources.items()],'legitimate_bank_recovery_not_removed':True,'cycle_time_split_available':False,'not_a_time_percentage':'19.74percent counts retired generated instructions;99.01percent counts recorded generated PF events, not Windows wall time.','rejected_shortcuts':[{'proposal':'Widen4byte loads into1DWORD load','reason':'Changes width/order and intermediate fault contexts; no VRAM/bank/COW proof.'},{'proposal':'Biased EDI store/STOS fusion','reason':'Existing operand-fault counterexample retained; not reopened.'},{'proposal':'Remove PF by remapping or writable PTE','reason':'Violates original bank protection protocol; not performed.'}],'remaining_local_opportunity':'Only address/arithmetic work with preserved access protocol and proven exceptional states; no new synthesized prototype added.'}
assert counts['bank_update_with_segment_base_change']==25640 and counts['same_GPR_at_first_return']==25640
write('hot-form-contract-decision.json',result)
selected=read('selected-copy-provenance.json')['candidates'];lifetime=[]
for r in selected:
 bases={x['CS_base'] for x in r['bindings']};assert bases=={2149152192}
 lifetime.append({'candidate':r['id'],'observed_sites':len(r['bindings']),'all_observed_code_base':hex(next(iter(bases))),'source_bindings_resolved':bool(r['source_templates']),'decision':'PER_GENERATION_MUTABLE_CODE_ONLY_NOT_PERSISTENT_SPACE','proof_scope':'Existing same-base/sameCR3 reset boundaries and matching copies. Does not prove every alias or a generation-wide lock.','needed_for_compaction':['incoming generated interior offsets','code bytes read/copied after generation','branch and patch arithmetic after shorter copies','reentry during generation/execution','perCPU generation selection']})
write('selected-object19-lifetime-decision.json',{'candidates':lifetime,'prior_unique_pixel_copies':4635,'prior_complete_zero_resets':209,'prior_first_window_changes':519,'prior_completed_REP_stores':3900,'fresh_analysis_not_new_runtime':True,'persistent_free_bytes':0,'global_lifetime_contract':'NOT_CLOSED','scoped_reset_epoch_contract':'RETAINED','unrelated_static_optimizations_not_blocked_by_this_global_contract':True,'code_and_data_aliases_must_remain_protected':True})
update('hot','scoped_classification_closed','hot-form-contract-decision.json',closed='All25640 hot PF are bank-update events with GPR/DF restoration; exact work and access order classified without deleting any fault.')
update('object19','scoped_decision_recorded','selected-object19-lifetime-decision.json',closed='All five selected code ranges tied to the same mutable object19 base; no persistent space certified.',remaining='Compaction needs per-generation entries/readers/patches and reentry lock proof, not merely reset coverage.')
checkpoint('hot-path-and-selected-lifetime-scopes');sample('hot-path-closed',True);print('Hot PF classification and5scoped lifetime decisions complete.',flush=True)
