"""Reconcile the retained finite Me7 control scope; never hide observer saturation."""
from pathlib import Path
import sys, gzip, collections, zlib
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
case=E/'windows/me-apps-7'
meta=read('windows/me-apps-7/generated-objects.json')
index=read('windows/me-apps-7/generated-object-index.json')
assert sha(case/'generated-object-bytes.zlibpack')==index['pack_sha256']
pattern=bytes.fromhex('6626890783c70281c770020000')
totals=collections.Counter();good=[];bad=[];sites=[];contents={}
with (case/'generated-object-bytes.zlibpack').open('rb') as pack:
 for obj in meta['objects']:
  n=obj['index'];ret=read(f'windows/me-apps-7/objects/retirement-{n:04}.json');freq=read(f'windows/me-apps-7/objects/frequency-{n:04}.json')
  valid=not(ret['overflow']or freq['overflow']or obj['fetch_windows_mismatched']or obj['fetches_outside_snapshot'])and sum(v for pc,v in freq['sites'])==ret['retired']and ret['pre_instruction_fetches']==ret['retired']+ret['aborted']+ret['partial_REP']
  if not valid:bad.append(n);continue
  good.append(n)
  for name in ['retired','aborted','partial_REP','pre_instruction_fetches']:totals[name]+=ret[name]
  digest=obj['content_sha256']
  if digest not in contents:
   row=index['hashes'][digest];pack.seek(row['pack_offset']);b=zlib.decompress(pack.read(row['compressed_bytes']))
   assert len(b)==row['bytes']and hashlib.sha256(b).hexdigest()==digest;contents[digest]=b
  b=contents[digest];frequencies=dict(freq['sites']);start=0
  while (at:=b.find(pattern,start))>=0:
   start=at+1
   if frequencies.get(at,0):sites.append({'object':n,'phase':obj['phase'],'PC':hex(at),'content_SHA256':digest,'retired_store_starts':frequencies[at],'following_ADD2_retired':frequencies.get(at+4,0),'following_ADD270_retired':frequencies.get(at+7,0)})
faults=[json.loads(line)for line in gzip.open(case/'full-generated-PF.jsonl.gz','rt')]
out={'UTC':now(),'UID':read('windows/me-apps-7/preparation.json')['run_id'],'workload':'Cx486DLC control, native PnP/desktop/private diagnostics; no actual game',
 'retained_objects':len(meta['objects']),'dropped_objects':meta['dropped'],'qualified_retained_objects':len(good),'failed_accounting_objects':bad,'qualified_totals':dict(totals),
 'retained_content_hashes':len(index['hashes']),'qualified_content_hashes':len(contents),
 'PF_records':len(faults),'PF_return_and_retry_observed':sum(bool(x['return_kind']==1 and x['retry_seen']and x['retry_ok'])for x in faults),
 'existing_P5_pattern_retired_store_starts':sum(x['retired_store_starts']for x in sites),'existing_P5_sites':sites,
 'scope_censored':bool(meta['dropped']),'whole_workload_coverage_certified':False,
 'limitations':['Dropped885 objects remain missing, not zero work','Retired first-store frequency is not proof of complete region invocations or full lifetimes','These control-CPU frequencies are not Am386 gameplay performance','No new optimization candidates, no Windows integration']}
write('integration-round2/Me7-instrument-scope-reconciliation.json',out)
print({k:v for k,v in out.items()if k not in ['existing_P5_sites','limitations']})
