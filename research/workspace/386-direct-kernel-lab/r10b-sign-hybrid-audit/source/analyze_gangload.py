from pathlib import Path
import json,hashlib,struct
from ne_fastload import parse,audit,sha
O=Path(__file__).resolve().parent.parent
result={}
for tag in ['original','reconstructed','conventional']:
    case=O/'gangload-controls'/tag
    if not (case/'results.json').exists():print(tag,'pending',flush=True);continue
    prep=json.loads((case/'preparation.json').read_text());raw=Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes();a=audit(raw)
    run=json.loads((case/'results.json').read_text());snap=json.loads((case/'gangload-snapshots.json').read_text());cache_reports=[]
    for c in snap['caches']:
        live=(case/'snapshots'/f"cache-{c['index']:03}.bin").read_bytes();expected=raw[a['fastload_start']:a['fastload_end']]
        differences=[i for i,(x,y) in enumerate(zip(live,expected)) if x!=y]
        cache_reports.append({**c,'live_sha256':sha(live),'file_sha256':sha(expected),
          'full_area_exact':live==expected,'different_bytes':len(differences),'first_difference_offsets':differences[:24],
          'fully_present':c['first_unmapped']==0xffffffff})
    copies=[];covered=set()
    for c in snap['records']:
        live=(case/'snapshots'/f"copy-{c['index']:03}.bin").read_bytes();d=c['context'];source=d[13];n=c['length']
        matches=[s for s in a['segments'] if s['file_start'] and s['file_body_size']==n and raw[s['file_start']:s['file_start']+n]==live]
        owners=[x for x in cache_reports if x['full_area_exact'] and x['base']<=source and source+n<=x['base']+x['length']]
        correct=[]
        for s in matches:
            for owner in owners:
                if source-owner['base']==s['file_start']-a['fastload_start']:
                    correct.append({'segment':s['index'],'cache_index':owner['index'],'cache_offset':source-owner['base']});covered.add(s['index'])
        # Size matches alone are not evidence that this is DIBENG code.
        copies.append({'record':c['index'],'candidate_mask':c['candidate_segment_mask'],'bytes':n,'source':source,
          'destination':d[16],'fully_present':c['first_unmapped']==0xffffffff,'fast_limit_match':bool(c['fast_limit_match']),
          'matching_file_segments':[s['index'] for s in matches],'certified_DIBENG_fastload_copies':correct,'source_sha256':sha(live)})
    preload=[s for s in a['segments'] if s['file_start'] and s['preload']]
    out={'run_outcome':run['outcome'],'completed_phases':run['completed_phases'],'API_errors':run['API_errors'],
      'module_sha256':sha(raw),'header_audit':a,'cache_snapshots':cache_reports,'copies':copies,
      'runtime_certified_copy_segments':sorted(covered),'static_file_backed_preload_segments':[s['index'] for s in preload],
      'all_static_preload_bodies_and_fixups_in_bounds':all(s['inside_fastload'] for s in preload) if a['fastload_enabled'] else None,
      'copies_dropped':snap['copies_dropped'],'cache_dropped':snap['cache_dropped'],
      'conventional_configuration':not a['fastload_enabled'] and a['gangstart_units']==0 and a['ganglength_units']==0,
      'PTEs_repaired_or_exceptions_suppressed':False,'runtime_scope':'All captured candidates during this finite boot/workload, not a proof of all future execution paths.'}
    result[tag]=out
    print(tag,run['outcome'],'phases',run['completed_phases'],'cache full matches',sum(c['full_area_exact'] for c in cache_reports),'of',len(cache_reports),'certified segments',sorted(covered),'drops',snap['copies_dropped'],snap['cache_dropped'],flush=True)
(O/'gangload-comparison.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
