"""Verified sparse checkpoint deltas for closed private R10d disks only.

Never restores deleted historical media or writes the frozen base image.
"""
from pathlib import Path
import sys,json,hashlib,zlib,os
from resources import O,require,sample
CHUNK=65536
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def compact(tag,release=False):
 case=(O/'windows'/tag).resolve();assert case.is_relative_to((O/'windows').resolve());assert (case/'results.json').exists()
 image=case/'disk.img';prep=json.loads((case/'preparation.json').read_text());base=Path(prep['source_snapshot']);assert base.resolve()!=image.resolve();assert sha(base)==prep['source_snapshot_sha256'];require('compact-private-disk-'+tag,image.stat().st_size,False)
 out=case/'disk-checkpoint.zlibdelta';assert not out.exists();rows=[];targethash=hashlib.sha256();size=image.stat().st_size
 with image.open('rb') as target,base.open('rb') as source,out.open('xb') as packed:
  for at in range(0,size,CHUNK):
   a=source.read(CHUNK);b=target.read(CHUNK);targethash.update(b)
   if a==b:continue
   c=zlib.compress(b,9);row={'image_offset':at,'bytes':len(b),'pack_offset':packed.tell(),'compressed_bytes':len(c),'sha256':hashlib.sha256(b).hexdigest()};rows.append(row);packed.write(c)
  packed.flush();os.fsync(packed.fileno())
 targetdigest=targethash.hexdigest();check=hashlib.sha256();byoffset={x['image_offset']:x for x in rows}
 # Verify complete reconstructed bytes, not only the compressed file's CRC.
 with image.open('rb') as target,base.open('rb') as source,out.open('rb') as packed:
  for at in range(0,size,CHUNK):
   expected=target.read(CHUNK);b=source.read(CHUNK)
   if at in byoffset:
    r=byoffset[at];packed.seek(r['pack_offset']);b=zlib.decompress(packed.read(r['compressed_bytes']));assert hashlib.sha256(b).hexdigest()==r['sha256']
   assert b==expected;check.update(b)
 assert check.hexdigest()==targetdigest and sha(base)==prep['source_snapshot_sha256']
 meta={'private_case':tag,'base_path':str(base),'base_sha256':prep['source_snapshot_sha256'],'target_sha256':targetdigest,'logical_bytes':size,'block_bytes':CHUNK,'changed_blocks':len(rows),'compressed_bytes':out.stat().st_size,'pack_sha256':sha(out),'reconstruction_byte_for_byte_verified':True,'base_unchanged':True,'raw_released':release,'rows':rows,'restore_policy':'No restoration performed during this session. Reconstruct only this current R10d private checkpoint when explicitly needed, requiring the exact frozen base hash.'}
 (case/'disk-checkpoint.json').write_text(json.dumps(meta,indent=2))
 if release:
  assert image.resolve().is_relative_to((O/'windows').resolve());image.unlink()
 sample('private-disk-compacted-'+tag,True);print({k:v for k,v in meta.items() if k!='rows'},flush=True)
if __name__=='__main__':compact(sys.argv[1],'--release' in sys.argv[2:])
