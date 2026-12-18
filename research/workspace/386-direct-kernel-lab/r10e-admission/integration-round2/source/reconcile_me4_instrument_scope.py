"""Quarantine startup instrumentation gaps; preserve valid later observations."""
from pathlib import Path
import sys,gzip,collections,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
case=E/'windows/me-apps-4';meta=read('windows/me-apps-4/generated-objects.json');qualified=set();preonly=set();other=[];phases=collections.Counter();totals=collections.Counter()
for obj in meta['objects']:
 i=obj['index'];ret=read(f'windows/me-apps-4/objects/retirement-{i:04}.json');freq=read(f'windows/me-apps-4/objects/frequency-{i:04}.json');good=not(ret['overflow']or freq['overflow']or obj['fetch_windows_mismatched']or obj['fetches_outside_snapshot'])and sum(n for p,n in freq['sites'])==ret['retired']and ret['pre_instruction_fetches']==ret['retired']+ret['aborted']+ret['partial_REP']
 if good:
  qualified.add(i)
  for k in['retired','aborted','partial_REP','pre_instruction_fetches']:totals[k]+=ret[k]
 elif ret['pre_instruction_fetches']and not(ret['retired']or ret['aborted']or ret['partial_REP']):preonly.add(i);phases[obj['phase']]+=1
 else:other.append(i)
pf=collections.Counter();unclassified=[]
for line in gzip.open(case/'full-generated-PF.jsonl.gz','rt'):
 r=json.loads(line)
 if r['return_kind']==1 and r['retry_seen']and r['retry_ok']:pf['returned_and_retry_observed']+=1
 elif r['return_kind']==1 and r['object']in preonly and not r['retry_seen']:pf['return_observed_startup_retry_instrument_disabled']+=1
 else:unclassified.append({'index':r['index'],'phase':r['phase'],'object':r['object'],'return_kind':r['return_kind'],'retry_seen':r['retry_seen'],'retry_ok':r['retry_ok']})
p5=read('integration-round2/Explorer-P5-existing-pattern-frequency.json');valid=[s for s in p5['sites']if s['object']in qualified];rejected=[s for s in p5['sites']if s['object']not in qualified]
source=Path(B/'emulator-trace/source/386.c').read_text();assert 'if(w9p_enabled) w9p_tick'in source
out={'UTC':now(),'workload':'Explorer, not game','all_objects':len(meta['objects']),'retirement_qualified_objects':len(qualified),'qualified_totals':dict(totals),'pre_only_startup_objects':len(preonly),'pre_only_phase_histogram':dict(phases),'other_accounting_failures':other,'PF_classification':dict(pf),'PF_still_unclassified':unclassified,'P5_valid_completed_starts':sum(s['completed_starts']for s in valid),'P5_unqualified_sites':rejected,'whole_workload_retirement_frequency_certificate':False,'new_protocol_defect':'R2 app controller enabled ml (pre-fetch observer) before w9p_on; CPU retirement callback is guarded by w9p_enabled. It also omitted registering w9p watches, so driver site zeros are invalid negatives.','guard_source':str(B/'emulator-trace/source/386.c'),'guard_source_sha256':sha(B/'emulator-trace/source/386.c'),'future_fix':'Register all watches and enable/assert w9p before ml and startup; assert after every reset. Do not infer a Windows failure from missing post-op telemetry.','invalid_API_zero_reason':'ml fastpath bypassed ea_pre; corrected observer still needs a native positive control.','original_raw_results_retained':True,'Me9_historical_qualified_results_unchanged':True}
write('integration-round2/Me4-instrument-scope-reconciliation.json',out);print(json.dumps(out,indent=2))
