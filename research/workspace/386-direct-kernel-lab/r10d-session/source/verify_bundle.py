"""Read-only integrity check of the frozen R10d artifact manifest."""
from resources import O
import json,hashlib
m=json.loads((O/'bundle-manifest.json').read_text());checked=0
for r in m['files']:
 p=O/r['path'];assert p.is_file() and p.stat().st_size==r['bytes'],r['path']
 with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
 assert actual==r['sha256'],r['path'];checked+=1
print('Verified',checked,'artifact sizes and SHA256 digests; no new images or archives created.',flush=True)
