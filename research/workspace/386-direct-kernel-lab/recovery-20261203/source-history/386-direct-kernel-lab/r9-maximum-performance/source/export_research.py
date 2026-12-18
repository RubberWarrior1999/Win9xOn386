"""Build machine-readable research records; CSV is authored separately with Artifact Tool."""
import beam_superopt as B
from pathlib import Path
import json,hashlib,collections,datetime
P=B.S.P;R=B.S.O;OUT=R/'catalog';OUT.mkdir(exist_ok=True)
def load(p):return json.loads(p.read_text())
def main():
 records=[];flat=[];counts=collections.Counter();sources=[];evidence=[]
 dibeng_timing={p.parent.name:(p,load(p))for p in(R/'dibeng-use16-timing').glob('*/results.json')}
 for p in sorted((B.O/'modules-v3').glob('*.json')):
  if p.name.endswith('.discovery.json'):continue
  module=load(p);sources.append({'sha256':module['sha256'],'aliases':module['aliases'],'source':str(p),'discovery':module['discovery_counts']})
  old=B.S.R8/'lea-sequences/modules'/(module['sha256']+'.json')
  if old.exists():
   for w in load(old)['windows']:
    for loc in w.get('locations',[]):evidence.append({'key':w['key'],'sha256':module['sha256'],'aliases':module['aliases'],'mode':w['mode'],'block':loc['block'],'object':w.get('object'),'actual_strong_location':loc['address'],'relocation_overlap':loc['relocation_overlap'],'indirect_closure_proved':False,'scope':'Actual strong location, not the possibly unconfirmed first global shape example.'})
  for stage in module['stages']:
   for ww in stage['windows']:
    w=ww['window'];unique={}
    for search in ww['searches']:
     for a in search.get('alternatives',[]):
      counts['solver_'+a['proof'].get('equivalence','not_proved')]+=1;key=tuple(a['parts'])
      if key not in unique or a['proof'].get('equivalence')=='unsat':unique[key]=(a,search)
    oldparts=[bytes.fromhex(x['bytes'])for x in w['parts']]
    for key,(a,search)in unique.items():
     item={'id':hashlib.sha256((module['sha256']+w['key']+''.join(key)).encode()).hexdigest(),'kind':'Windows candidate','source_module_sha256':module['sha256'],'aliases':module['aliases'],'site':w,'original_parts':[x.hex()for x in oldparts],'alternative_parts':list(key),'original_instructions':search['original_instructions'],'alternative_instructions':a['instructions'],'original_SSA':{'registers':search.get('SSA_registers'),'flags':search.get('SSA_flags')},'preconditions':search.get('preconditions'),'observations':search.get('observation'),'proof':a['proof'],'bytes_original':sum(map(len,oldparts)),'bytes_alternative':a['bytes'],'CPU_profiles':{},'integration_approved':False,'remaining_gates':['all direct/indirect/shared entries','relocations and references','instruction fetch residency or correct Windows handler recovery through continuation witness','whole sequence PIT per CPU','installed Windows behavior and stability'],'applied_Windows_bytes_recovered':0}
     for cpu in B.CPU_KEYS:
      oldcost=sum(B.estimate(x,w['mode'],cpu)for x in oldparts);newcost=sum(B.estimate(bytes.fromhex(x),w['mode'],cpu)for x in key);functional=a['proof'].get('equivalence')=='unsat';improves=functional and(newcost<oldcost-0.25 or a['bytes']<item['bytes_original']);dominates=functional and newcost<=oldcost+0.25 and a['bytes']<=item['bytes_original']and improves
      profile={'estimated_original_cycles':oldcost,'estimated_alternative_cycles':newcost,'estimated_only':True,'estimate_resolution_cycles':0.25,'improves_at_least_one_objective':improves,'dominates_original_cycles_and_bytes':dominates,'whole_sequence_measured_cycles':None,'selected_for_Windows':False};item['CPU_profiles'][cpu]=profile
      profile['whole_sequence_model_cycles_saved_per_call']=None;profile['whole_sequence_PIT_source']=None
      if item['original_parts']==['668bf0','6681e6000000e0','6681fe000000c0']and list(key)==['66be000000e0','6621c6','6681fe000000c0']and cpu in dibeng_timing:
       tp,tr=dibeng_timing[cpu];t=tr['tests'][0];profile.update(estimated_only=False,whole_sequence_model_cycles_saved_per_call=t['approx_interpreter_cycles_saved_per_call'],whole_sequence_PIT_source=str(tp),measured_in_correct_USE16_context=True,nonoverlapping_PIT_improvement=max(t['new_PIT_ticks'])<min(t['old_PIT_ticks']),selected_for_Windows=False)
      flat.append({'candidate_id':item['id'],'system':','.join(sorted({x['system']for x in module['aliases']})),'module':','.join(sorted({x['name']for x in module['aliases']})),'module_sha256':module['sha256'],'CPU':cpu,'mode':w['mode'],'stage':stage['stage'],'block':w['block'],'object':w.get('object'),'site':hex(w['parts'][0]['address']),'original_hex':' '.join(item['original_parts']),'alternative_hex':' '.join(key),'original_asm':'; '.join(item['original_instructions']),'alternative_asm':'; '.join(a['instructions']),'original_bytes':item['bytes_original'],'alternative_bytes':a['bytes'],'proposed_byte_delta':item['bytes_original']-a['bytes'],'Z3_status':a['proof'].get('equivalence'),'query_sha256':a['proof'].get('query_sha256'),'preconditions':'true; liveness masks require continuation and exception certificate','live_GPR_masks':json.dumps(a['proof'].get('live_register_masks',{}),sort_keys=True),'live_flags':','.join(a['proof'].get('live_flags',[])),**profile,'execution_frequency':None,'integration_approved':False,'actual_Windows_bytes_recovered':0,'evidence_JSON':str(p)})
     records.append(item)
 counts['unique_candidates']=len(records);counts['unique_local_unsat_candidates']=sum(x['proof'].get('equivalence')=='unsat'for x in records);counts['unique_cycles_and_bytes_dominators_any_CPU']=sum(any(p['dominates_original_cycles_and_bytes']for p in x['CPU_profiles'].values())for x in records)
 measurements=[]
 roots=[('instruction empty-control',R/'cost-catalog'),('whole sequence control',R/'sequence-controls'),('automatic synthesis fixture before noise-aware ranking',R/'generated-timing'),('automatic synthesis fixture',R/'generated-timing-v2'),('actual DIBENG USE16 byte sequence',R/'dibeng-use16-timing'),('extended component fixture',R/'extended-profile-timing')]
 for domain,root in roots:
  for path in sorted(root.glob('*/results.json')):
   j=load(path)
   for t in j['tests']:measurements.append({'kind':domain,'CPU':j['cpu'],'Hz':j['info']['cpu_hz'],'name':t['name'],'original_hex':t['old_bytes'],'alternative_hex':t['new_bytes'],'original_bytes':len(bytes.fromhex(t['old_bytes'])),'alternative_bytes':len(bytes.fromhex(t['new_bytes'])),'old_PIT_median':t['old_median'],'new_PIT_median':t['new_median'],'interpreter_cycles_saved_per_call':t['approx_interpreter_cycles_saved_per_call'],'harness_percent_reduction':t['harness_percent_reduction'],'iterations_per_sample':j['iterations_per_sample'],'samples_per_variant':j['samples_per_variant'],'original_sample_min':min(t['old_PIT_ticks']),'original_sample_max':max(t['old_PIT_ticks']),'alternative_sample_min':min(t['new_PIT_ticks']),'alternative_sample_max':max(t['new_PIT_ticks']),'nonoverlapping_improvement':max(t['new_PIT_ticks'])<min(t['old_PIT_ticks']),'hidden':not j['host_window_visible'],'emulator_sha256':j['emulator_sha256'],'source':str(path),'scope':j['scope'],'Windows_speedup_measured':False})
 summary={'created_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'counts':dict(counts),'progressive_module_summary':load(B.O/'module-summary-v3.json'),'source_modules':sources,'measured_records':len(measurements),'measurement_CPUs':sorted({x['CPU']for x in measurements}),'actual_Windows_bytes_recovered':0,'actual_Windows_trampolines_removed':0,'ISOs_modified':0,'standalone_component_code_bytes_saved_per_profile':5,'standalone_component_RAM_pages_saved':0,'promotion':'not_promoted','scope':'Bounded representative module search. UNSAT is a local masked endpoint proof, not integration approval, profitability or an exhaustive result. Duplicate cost-guided searches are reported separately from unique candidates.'}
 (OUT/'candidates.json').write_text(json.dumps({'summary':summary,'candidates':records},indent=2));(OUT/'candidate-table.json').write_text(json.dumps(flat));(OUT/'measurements.json').write_text(json.dumps(measurements,indent=2));(OUT/'source-evidence-index.json').write_text(json.dumps({'scope':'Priority modules only. Each address comes from actual per-module strong locations. It is not a complete indirect-entry proof.','locations':evidence},indent=2));(OUT/'summary.json').write_text(json.dumps(summary,indent=2))
 # Region accounting never treats possible shortening of overlapping proposals
 # as an already free or summable address range.
 regions={'modules':[{'sha256':s['sha256'],'aliases':s['aliases'],'newly_certified_free_regions':[],'newly_reused_regions':[],'actual_bytes_recovered':0,'trampolines_removed':0,'reason':'No vendor binary integration; prior occupied/helper regions remain reserved until complete reference and exception certification.'}for s in sources],'reuse_priority':['BSWAP','XADD','CMPXCHG','CMPXCHG8B only after first three','INVLPG only after first three'],'component_profiles':[{'profile':p.name,'strict_bytes':len((p/'strict.bin').read_bytes()),'maximum_bytes':len((p/'maximum.bin').read_bytes()),'standalone_only':True}for p in sorted((R/'components').iterdir())if(p/'manifest.json').exists()]};(OUT/'space-accounting.json').write_text(json.dumps(regions,indent=2));print(json.dumps(summary['counts']),flush=True)
if __name__=='__main__':main()
