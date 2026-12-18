from vm_support import P,O
from pathlib import Path
import json,hashlib,struct,statistics
def save(name,data):
 p=O/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,indent=2),encoding='utf-8')
def h(p):return hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
cat=json.loads((O/'priority-catalogue.json').read_text());cpus=cat['CPU_profiles'];timings={};measurements=[]
for folder,kind in [('USE16-timing','priority sequence'),('exact2194-timing','same-size C7 rejected'),('block2194-timing-r2','whole block with reinvested byte')]:
 for cpu in cpus:
  p=O/folder/cpu/'results.json'
  if not p.exists():continue
  d=json.loads(p.read_text())
  for t in d['tests']:
   row={'kind':kind,'sequence_id':t['name'],'CPU':cpu,'USE':16,'CS_D':0,'original_hex':t['old_bytes'],'alternative_hex':t['new_bytes'],'bytes_original':len(bytes.fromhex(t['old_bytes'])),'bytes_alternative':len(bytes.fromhex(t['new_bytes'])),'old_median_PIT_ticks':t['old_median'],'new_median_PIT_ticks':t['new_median'],'PIT_ticks_saved':t['PIT_ticks_saved'],'approx_86Box_cycles_saved_per_call':t['approx_interpreter_cycles_saved_per_call'],'old_min_PIT_ticks':min(t['old_PIT_ticks']),'old_max_PIT_ticks':max(t['old_PIT_ticks']),'new_min_PIT_ticks':min(t['new_PIT_ticks']),'new_max_PIT_ticks':max(t['new_PIT_ticks']),'samples_per_variant':d['samples_per_variant'],'calls_per_sample':d['iterations_per_sample'],'source':str(p),'scope':'PIT whole-sequence delta with common harness; not physical CPU cycles or measured Windows throughput.'};measurements.append(row)
   if kind=='priority sequence':timings[(t['name'],cpu)]=row
assert len(timings)==45 and len(measurements)==56
allocation=json.loads((O/'resource-allocation.json').read_text());frequency=[];profiles=[]
for s in ['98fe','me']:
 for rev in ['r3','r4','r5','r6','r7']:
  p=O/'windows-profiles'/(s+'-386-'+rev)/'profile-results.json'
  if not p.exists():continue
  d=json.loads(p.read_text());profiles.append({'system':s,'run':rev,'path':str(p),'sha256':h(p),'host_windows_visible':d['host_window_visible'],'phase_errors':[x['API_errors']for x in d['phases']]})
  for phase in [dict(phase='boot',sites=d['boot']['qualified'],API_errors=None,stats=d['boot']['stats'],start_emulated_ms=None,end_emulated_ms=d['boot']['stats']['ms'],operation_count=None)]+d['phases']:
   for site in phase['sites']:
    positive=sum(x['retired_entries']for x in phase['stats']['buckets']if x['id']==15)
    frequency.append({'system':s,'run':rev,'CPU':'386','phase':str(phase['phase']),'module':site['module'],'segment':site['segment'],'offset':site['offset'],'module_sha256':site['module_sha256'],'qualified_entries':site['retired_entries'],'module_resolved':site['resolved_loaded_code'],'aborted_opcode_attempts':site['aborted_opcode_attempts'],'API_errors_in_phase':phase['API_errors'],'API_operations':phase.get('operation_count'),'emulated_ms_start':phase.get('start_emulated_ms'),'emulated_ms_end':phase.get('end_emulated_ms'),'positive_USE16_control_entries':positive,'all_matching_signature_entries':sum(x['retired_entries']for x in phase['stats']['buckets']if x['id']==site['id']),'source':str(p),'qualified_frequency_is_not_fabricated_when_unresolved':True,'throughput_gain_measured':False})
priority=[]
for r in cat['selected_records']:
 g=next(g for g in cat['distinct_sequences']if g['original_parts']==r['original_parts']and g['alternative_parts']==r['alternative_parts']);source=Path(r['site']['source']);b=source.read_bytes();header=struct.unpack_from('<I',b,60)[0];seg=r['site']['object'];shift=struct.unpack_from('<H',b,header+0x32)[0];table=header+struct.unpack_from('<H',b,header+0x22)[0];segment_file=struct.unpack_from('<H',b,table+(seg-1)*8)[0]<<shift;start=r['site']['parts'][0]['address'];raw=bytes.fromhex(''.join(r['original_parts']));assert b[segment_file+start:segment_file+start+len(raw)]==raw
 peers=[x for x in cat['selected_records']if x['source_module_sha256']==r['source_module_sha256']and x['site']['object']==seg and x['site']['parts'][0]['address']==start]
 peers.sort(key=lambda x:(-timings[(next(g['id']for g in cat['distinct_sequences']if g['original_parts']==x['original_parts']and g['alternative_parts']==x['alternative_parts']),'386')]['approx_86Box_cycles_saved_per_call'],x['bytes_alternative']))
 row={'candidate_id':r['id'],'sequence_id':g['id'],'aliases':' | '.join(a['system']+':'+a['name']for a in r['aliases']),'source_sha256':r['source_module_sha256'],'segment':seg,'segment_offset':hex(start),'source_file_offset':hex(segment_file+start),'USE':16,'rank_within_same_source_site_386':peers.index(r)+1,'original_asm':' ; '.join(r['original_instructions']),'alternative_asm':' ; '.join(r['alternative_instructions']),'original_hex':raw.hex(),'alternative_hex':''.join(r['alternative_parts']),'bytes_original':r['bytes_original'],'bytes_alternative':r['bytes_alternative'],'byte_saving':r['bytes_original']-r['bytes_alternative'],'full_parent_GPR_and_six_flag_proof':g['full_state_proof']['equivalence'],'independent_USE16_machine_pairs':g['USE16_machine_pairs'],'Windows_integration_approved':False,'certified_bytes_recovered':0,'source_file':str(source)}
 for cpu in cpus:row['measured_delta_cycles_'+cpu]=timings[(g['id'],cpu)]['approx_86Box_cycles_saved_per_call']
 for s in ['98fe','98se','me']:
  a=next((x for x in allocation['items']if x.get('candidate_id')==r['id']and x['system']==s),None);count=a['frequency']if a else None;row['reference_trace_hits_'+s]=count;row['projected_cycles_'+s]=count*row['measured_delta_cycles_386']if count is not None else None
 row['projection_scope']='Am386 microsequence delta times actual reference trace count; conditional opportunity only, no Windows throughput gain measured.';priority.append(row)
assert len(priority)==22
priority.sort(key=lambda r:(-max([r['projected_cycles_'+s]for s in ['98fe','me']if r['projected_cycles_'+s]is not None]or[-1]),r['rank_within_same_source_site_386'],-r['measured_delta_cycles_386'],r['aliases']))
for n,r in enumerate(priority,1):r['review_order']=n
helper=json.loads((O/'helper-reintegration-queue.json').read_text());helperrows=[{k:(json.dumps(v)if isinstance(v,(dict,list))else v)for k,v in r.items()}for r in helper['pending_CMPXCHG']]
save('catalogue/priorities.json',priority);save('catalogue/measurements.json',measurements);save('catalogue/frequencies.json',frequency);save('catalogue/helper-queue.json',helperrows)
verify=[]
for name,sha in cat['prior_catalogue_hashes'].items():
 p=P/'r9-maximum-performance/catalog'/name;verify.append({'path':str(p),'sha256':h(p),'expected':sha,'unchanged':h(p)==sha})
for r in json.loads((P/'recovery-20261203/retained-media.json').read_text())['systems']:
 for key in ['ISO','disk']:
  if r[key]:verify.append({'system':r['system'],'kind':key,'path':r[key],'sha256':h(r[key]),'expected':r[key+'_sha256'],'unchanged':h(r[key])==r[key+'_sha256']})
build=json.loads((O/'emulator/build.json').read_text());exe=P.parent/'86box-eisa-master-local/app/86Box-EISA-master.exe';verify.append({'path':str(exe),'sha256':h(exe),'expected':build['baseline_executable_sha256'],'unchanged':h(exe)==build['baseline_executable_sha256']})
for r in build['changed_private_translation_units']:verify.append({'path':r['original'],'sha256':h(r['original']),'expected':r['original_sha256'],'unchanged':h(r['original'])==r['original_sha256']})
assert all(r['unchanged']for r in verify);save('preservation-verification.json',{'passed':True,'files':verify,'no_ISO_or_original_HDD_written_by_R10':True})
save('SE-status.json',{'installed_disk':None,'user_confirmed_not_available':True,'USE16_binary_measurements_complete':True,'Windows_execution_frequency':None,'new_installation_required_for_runtime_profile':True,'ISO_unchanged':True})
save('summary.json',{'selected_alternatives':22,'per_OS_source_alternatives':27,'unique_sequences':9,'full_state_proofs':9,'priority_machine_pairs':2304,'priority_CPU_measurements':45,'additional_CPU_measurements':11,'CPU_profiles':cpus,'Windows_profiles':profiles,'ME_SE_disk_note':'User confirmed SE installed disk unavailable; no SE runtime frequencies fabricated.','new_approved_Windows_binary_changes':0,'new_reusable_arithmetic_boolean_bytes':0,'new_helpers_reintegrated':0,'new_trampolines_eliminated':0,'resource_assignment':allocation['deployable_model'],'pending_exact_fit_CMPXCHG_payloads':6,'actual_Windows_variant_speedup_measured':False,'prior_media_hash_verification_passed':True})
print('Catalogue assembled: 22 priorities, 56 USE16 measurements,',len(frequency),'frequency rows; prior media and source hashes unchanged',flush=True)
