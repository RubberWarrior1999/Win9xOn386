"""Final metadata watch; rehash only evidence newer than its completed hash pass."""
from pathlib import Path
import json,datetime,hashlib,gzip
N=Path(__file__).resolve().parents[1]
def read(name):return json.loads((N/name).read_text())
main=read('protected-integrity-closeout.json');instruments=read('instrument-executables-closeout-integrity.json');me10=read('Me10-preservation-closeout.json')
items=[]
for row in main['files']:
 items.append(dict(path=row['path'],bytes=row['bytes'],expected=row['expected'],hash_pass_UTC=main['completed_UTC'],mode='file'))
for row in main['Strict_streams']:
 items.append(dict(path=row['path'],bytes=None,expected=row['expected_SHA256'],expected_uncompressed_bytes=row['expected_bytes'],hash_pass_UTC=main['completed_UTC'],mode='gzip'))
for row in instruments['executables']:
 items.append(dict(path=row['path'],bytes=row['bytes'],expected=row['expected'],hash_pass_UTC=instruments['UTC'],mode='file'))
items.append(dict(path=me10['delta_pack'],bytes=me10['pack_bytes'],expected=me10['expected_pack_SHA256'],hash_pass_UTC=me10['UTC'],mode='file'))
checks=[];seen=set()
for item in items:
 p=Path(item['path']);key=(str(p),item['mode'])
 if key in seen:continue
 seen.add(key);st=p.stat();stamp=datetime.datetime.fromisoformat(item['hash_pass_UTC']).timestamp()
 newer=st.st_mtime>stamp;size_ok=item['bytes'] is None or st.st_size==item['bytes']
 row=dict(path=str(p),mode=item['mode'],size_bytes=st.st_size,mtime_ns=st.st_mtime_ns,
          preceding_hash_pass_UTC=item['hash_pass_UTC'],newer_mtime_detected=newer,size_matches=size_ok,content_rehashed=False)
 if newer or not size_ok:
  h=hashlib.sha256();count=0
  opener=gzip.open if item['mode']=='gzip' else open
  with opener(p,'rb') as f:
   while block:=f.read(1024*1024):h.update(block);count+=len(block)
  end=p.stat();assert (st.st_mtime_ns,st.st_size)==(end.st_mtime_ns,end.st_size)
  row.update(content_rehashed=True,actual_SHA256=h.hexdigest(),expected_SHA256=item['expected'],content_matches=h.hexdigest()==item['expected'])
  if item['mode']=='gzip':row['uncompressed_size_matches']=count==item['expected_uncompressed_bytes']
  else:row['content_size_matches']=count==item['bytes']
 row['passed']=size_ok and row.get('content_matches',True) and row.get('uncompressed_size_matches',True) and row.get('content_size_matches',True)
 checks.append(row)
result=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),checks=checks,
            changed_metadata_files=sum(r['newer_mtime_detected'] or not r['size_matches'] for r in checks),
            content_rehashes=sum(r['content_rehashed'] for r in checks),passed=all(r['passed'] for r in checks),
            scope='Metadata watch after fresh full hashes; unchanged metadata is not a second cryptographic read. No own Windows/ISO writes or VM experiments occurred after closeout.',
            no_image_reconstruction=True,no_protected_writes=True)
p=N/'closeout-reference-metadata-stability.json';assert not p.exists();p.write_text(json.dumps(result,indent=2))
print(json.dumps(dict(unique_inputs=len(checks),changed_metadata_files=result['changed_metadata_files'],content_rehashes=result['content_rehashes'],passed=result['passed'])))
assert result['passed']
