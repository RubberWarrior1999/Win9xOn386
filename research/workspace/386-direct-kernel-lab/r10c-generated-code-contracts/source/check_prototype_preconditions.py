from pathlib import Path
import json,gzip,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts'
a=json.loads((B/'recipe-superopt/generated-retired-analysis.json').read_text());rows=[r for r in a['objects'] if r['case'].startswith('retired-')];proto=[r for r in rows if 'compact_prototype' in r];bad=[r for r in proto if not r['DF0_observed_at_entry']]
print('Old prototype entry DF0:',len(proto)-len(bad),'DF1:',len(bad),'all original DF1:',sum(not r['DF0_observed_at_entry'] for r in rows),flush=True)
oldmeta=json.loads((B/'generated-block-retired/original-am386/generated-objects.json').read_text())['objects'];newmeta=json.loads((O/'windows/original-am386/generated-objects.json').read_text())['objects']
records=[]
for r in proto:
    b=oldmeta[r['record']];body=(B/'generated-block-retired/original-am386/objects'/f"object-{r['record']:04}.bin").read_bytes();cp=r['compact_prototype'];start=cp.get('old_start',b['entry']);end=cp.get('old_end')
    records.append({'object':r['record'],'DF0_observed':r['DF0_observed_at_entry'],'code_and_data_segments_disjoint':all(s['disjoint_from_generated_object'] for s in r['data_segments']),'projected_cycles':sum(x.get('projected_model_cycles_saved_if_microcost_transfers') or 0 for x in r['approved_replacement_chunks']),'assumption_checked_only_at_entry':True})
flags=collections.Counter(bool(b['first_entry'][7]&0x400) for b in newmeta)
instructions={}
for line in gzip.open(B/'recipe-superopt/generated-instruction-map.jsonl.gz','rt'):
    r=json.loads(line)
    if r['case'].startswith('retired-'):instructions[r['object']]=r['instructions']
for r in records:
    ii=instructions[r['object']];barriers=[i for i in ii if i['instruction'].split()[0] in ['std','cld','popf','popfd','iret','iretd','call','lcall','int','sysenter','sysexit','syscall','sysret']]
    r['DF_or_unknown_call_barriers']=barriers;r['no_synchronous_DF_write_or_opaque_call_in_complete_CFG']=not barriers
result={'old_prototypes':len(proto),'old_prototypes_with_DF0_at_entry':len(proto)-len(bad),'old_prototypes_violating_DF0_at_entry':len(bad),'new_original_DF_entry_counts':{str(k):v for k,v in flags.items()},'prototype_CFGs_without_DF_write_or_opaque_call':sum(r['no_synchronous_DF_write_or_opaque_call_in_complete_CFG'] for r in records),'records':records,'exception_flag_restoration_contract_still_required':True,'no_false_global_approval':True}
(O/'prototype-precondition-review.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print('New original DF flags:',dict(flags),'cycle projection on DF1 prototypes',sum(r['projected_cycles'] for r in records if not r['DF0_observed']),flush=True)
