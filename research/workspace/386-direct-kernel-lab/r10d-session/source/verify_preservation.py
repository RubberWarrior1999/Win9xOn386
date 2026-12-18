"""Final read-only reference hashes; compressed Strict images stream to hashes only."""
from resources import P,O,sample
from pathlib import Path
import json,hashlib,gzip,datetime
def sha(path):
 with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
prior=json.loads((P/'r10c-generated-code-contracts/reference-preservation.json').read_text());rows=[]
for r in prior['files']:
 p=Path(r['path'])
 if 'compressed strict' in r['validation']:continue
 actual=sha(p) if p.is_file() else None;rows.append({'path':str(p),'expected':r['expected'],'actual':actual,'matches_prior_reference':actual==r['expected']})
extra=[(P/'r10c-generated-code-contracts/windows/original-am386/disk.img','0d01e9c6cfb39b785450c0a27f0e22b94353c467c3ec8c802bac750b9554b6f6')]
for path,expected in extra:actual=sha(path);rows.append({'path':str(path),'expected':expected,'actual':actual,'matches_prior_reference':actual==expected})
strict=json.loads((P/'cleanup-20261204/strict-reference-recovery/manifest.json').read_text());compressed=[]
for r in strict['references']:
 actual=sha(r['archive']);h=hashlib.sha256();n=0
 with gzip.open(r['archive'],'rb') as f:
  while b:=f.read(1024*1024):h.update(b);n+=len(b)
 compressed.append({'path':r['archive'],'archive_matches':actual==r['archive_sha256'],'uncompressed_bytes':n,'uncompressed_sha256':h.hexdigest(),'uncompressed_matches':h.hexdigest()==r['original_sha256'] and n==r['original_bytes'],'raw_image_created':False})
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'compressed_Strict':compressed,'passed':all(r['matches_prior_reference'] for r in rows) and all(r['archive_matches'] and r['uncompressed_matches'] for r in compressed),'scope':'Read-only prior reference hashes, including3ISO and retained source disks. Shared-source mismatches, if any, are reported; they must not be overwritten to force a pass.'}
(O/'reference-preservation.json').write_text(json.dumps(result,indent=2));sample('reference-hashes-rechecked',True);print({'passed':result['passed'],'ordinary_files':len(rows),'strict_archives':len(compressed),'mismatches':[r['path'] for r in rows if not r['matches_prior_reference']]},flush=True)
