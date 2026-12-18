"""Fresh bounded-memory hashes; no image rebuilding or protected-file writes."""
from pathlib import Path
import sys,json,hashlib,gzip,datetime
N=Path(__file__).resolve().parents[1];E=N.parent
label=sys.argv[1];out=N/(label+'.json');assert not out.exists()
baseline=N/'baseline-verification.json';b=json.loads(baseline.read_text())
cache={};rows=[]
def sha(p):
 p=Path(p);a=p.stat();key=(a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns)
 if key in cache:return cache[key]
 h=hashlib.sha256()
 with p.open('rb') as f:
  while block:=f.read(4*1024*1024):h.update(block)
 z=p.stat();assert (a.st_size,a.st_mtime_ns)==(z.st_size,z.st_mtime_ns),str(p)
 cache[key]=h.hexdigest();return cache[key]
def add(p,expected,scope):
 p=Path(p);actual=sha(p)
 rows.append(dict(path=str(p),scope=scope,bytes=p.stat().st_size,expected=expected,actual=actual,passed=actual==expected))
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
for x in b['Me11_manifest']:add(E/x['path'],x['expected'],'Me11 closed manifest')
for kind in ['protected_files','frozen_masters']:
 for x in b[kind]:add(x['path'],x['expected'],kind)
for tag in ['me-apps-11','fe-appdata-8']:
 case=E/'windows'/tag;c=json.loads((case/'disk-checkpoint-closed.json').read_text())
 add(case/'disk.img',c['target_sha256'],'closed private target')
 add(c['base_path'],c['base_sha256'],'closed delta base')
 add(case/'disk-checkpoint.zlibdelta',c['pack_sha256'],'closed delta pack')
streams=[]
for x in b['Strict_streams']:
 p=Path(x['path']);before=p.stat();h=hashlib.sha256();count=0
 with gzip.open(p,'rb') as f:
  while block:=f.read(1024*1024):h.update(block);count+=len(block)
 after=p.stat();assert (before.st_size,before.st_mtime_ns)==(after.st_size,after.st_mtime_ns)
 streams.append(dict(path=str(p),expected_SHA256=x['expected'],actual_SHA256=h.hexdigest(),expected_bytes=x['expected_bytes'],actual_bytes=count,
                     passed=h.hexdigest()==x['expected'] and count==x['expected_bytes']))
result=dict(start_UTC=start,completed_UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 baseline_SHA256=sha(baseline),files=rows,Strict_streams=streams,unique_file_hashes=len(cache),
 reconstruction_not_repeated='Initial full byte equality remains supported by fresh unchanged base/pack/target hashes; no RAW reconstruction or duplicate accepted test.',
 max_hash_buffer_bytes=4*1024*1024,no_protected_writes=True,no_VM_started_or_stopped=True,
 passed=all(x['passed'] for x in rows+streams))
out.write_text(json.dumps(result,indent=2));print(json.dumps(dict(path=str(out),files=len(rows),Strict_streams=len(streams),passed=result['passed'])),flush=True)
assert result['passed']
