"""Append-only checkpoint validation with explicit historical snapshot/archive resolution."""
from pathlib import Path
import sys,json,hashlib,zlib,datetime,re
N=Path(__file__).resolve().parents[1]
assert len(sys.argv)==2 and re.fullmatch('[A-Za-z0-9_-]+',sys.argv[1])
out=N/(sys.argv[1]+'.json');assert not out.exists()
cache={};errors=[];rows=[];resolved=[];links=[]
sha=lambda b:hashlib.sha256(b).hexdigest()
def data(p):
 key=str(p.resolve()).casefold()
 if key not in cache:cache[key]=p.read_bytes()
 return cache[key]
archive=json.loads((N/'LE-v3-reused-report-archive.json').read_text());packed=data(Path(archive['store']))
assert sha(packed)==archive['store_SHA256'];archived={}
for item in archive['files']:
 b=zlib.decompress(packed[item['offset']:item['offset']+item['compressed_bytes']]);assert len(b)==item['bytes'] and sha(b)==item['SHA256']
 archived[(str(Path(item['old_path']).resolve()).casefold(),item['SHA256'])]=b
override=json.loads((N/'checkpoints/pin-resolution-003.json').read_text())
assert sha(data(Path(override['checkpoint'])))==override['checkpoint_sha256']
for path in sorted((N/'checkpoints').glob('checkpoint-[0-9][0-9][0-9].json')):
 r=json.loads(data(path));assert r['number']==int(path.stem.split('-')[-1]);count=0
 prev=r.get('previous_checkpoint')
 if prev:
  p=N/prev['path'];ok=sha(data(p))==prev['sha256'];links.append(dict(checkpoint=r['number'],passed=ok))
  if not ok:errors.append(dict(checkpoint=r['number'],kind='chain_link'))
 for pin in r['pins']:
  p=N/pin['path'];expected=pin['sha256'];where='physical';count+=1
  if r['number']==3 and pin['path']==override['mutable_alias']:
   assert expected==override['pinned_sha256'];p=N/override['immutable_snapshot'];where='approved_immutable_runtime_snapshot'
  try:b=data(p)
  except FileNotFoundError:b=None
  if (b is None or sha(b)!=expected) and (str(p.resolve()).casefold(),expected) in archived:
   b=archived[str(p.resolve()).casefold(),expected];where='verified_lossless_archive'
  if b is None or sha(b)!=expected:errors.append(dict(checkpoint=r['number'],path=pin['path'],kind='missing_or_changed_pin'))
  elif where!='physical':resolved.append(dict(checkpoint=r['number'],path=pin['path'],resolution=where))
 rows.append(dict(number=r['number'],checkpoint_SHA256=sha(data(path)),pins=count))
result=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),checkpoints=rows,
 pin_references=sum(x['pins'] for x in rows),unique_physical_inputs_read=len(cache),chain_links=links,
 verified_archive_members=len(archived),historical_resolutions=resolved,invalid_pins=errors,
 originals_rewritten=False,Windows_failure_inferred=False)
out.open('x',encoding='utf-8').write(json.dumps(result,indent=2))
print(json.dumps(dict(checkpoints=len(rows),pins=result['pin_references'],chain_links=len(links),archive_members=len(archived),invalid_pins=errors)))
assert not errors
