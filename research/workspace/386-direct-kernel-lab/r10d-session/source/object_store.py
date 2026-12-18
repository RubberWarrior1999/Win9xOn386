"""Content-addressed zlib pack for closed R10d generated-code evidence only."""
from pathlib import Path
import hashlib,json,zlib,os,sys
from resources import O,require,sample
ROOT=O/'content';PACK=ROOT/'objects.zlibpack';INDEX=ROOT/'objects-index.json'
def digest(b):return hashlib.sha256(b).hexdigest()
def read_object(case,index,kind='object'):
 p=case/'objects'/f'{kind}-{index:04}.bin'
 if p.exists():return p.read_bytes()
 refs=json.loads((case/'objects-content.json').read_text());h=refs[p.name]['sha256'];table=json.loads(INDEX.read_text());r=table[h]
 with PACK.open('rb') as f:f.seek(r['offset']);b=zlib.decompress(f.read(r['compressed_bytes']))
 assert len(b)==r['bytes'] and digest(b)==h;return b
def compact(tag):
 case=(O/'windows'/tag).resolve();assert case.is_relative_to((O/'windows').resolve()) and (case/'results.json').exists(),'Only a closed R10d execution can be compacted.'
 require('compact-generated-evidence-'+tag,20_000_000);ROOT.mkdir(exist_ok=True);table=json.loads(INDEX.read_text()) if INDEX.exists() else {};refs=json.loads((case/'objects-content.json').read_text()) if (case/'objects-content.json').exists() else {};files=[]
 for pattern in ['object-????.bin','executed-????.bin']:
  files+=list((case/'objects').glob(pattern))
 old=sum(p.stat().st_size for p in files);added=0
 with PACK.open('ab') as out:
  for p in files:
   b=p.read_bytes();h=digest(b)
   if h not in table:
    packed=zlib.compress(b,9);at=out.tell();out.write(packed);table[h]={'offset':at,'compressed_bytes':len(packed),'bytes':len(b)};added+=len(packed)
   refs[p.name]={'sha256':h,'bytes':len(b),'pack':str(PACK.relative_to(O))}
  out.flush();os.fsync(out.fileno())
 tmp=INDEX.with_suffix('.tmp');tmp.write_text(json.dumps(table,indent=2));os.replace(tmp,INDEX)
 # Validate every referenced stream and SHA before releasing any duplicate raw file.
 with PACK.open('rb') as source:
  for p in files:
   r=table[refs[p.name]['sha256']];source.seek(r['offset']);b=zlib.decompress(source.read(r['compressed_bytes']));assert b==p.read_bytes() and digest(b)==refs[p.name]['sha256']
 manifest=case/'objects-content.json';tmp=manifest.with_suffix('.tmp');tmp.write_text(json.dumps(refs,indent=2));os.replace(tmp,manifest)
 for p in files:
  assert p.resolve().is_relative_to((O/'windows').resolve());p.unlink()
 report={'case':tag,'raw_files_represented_losslessly':len(files),'raw_logical_bytes':old,'new_compressed_pack_bytes':added,'unique_contents_in_shared_pack':len(table),'all_streams_and_SHA256_verified_before_raw_release':True,'protected_or_unique_evidence_lost':False,'reader':'source/object_store.py read_object(case,index,kind)','immutable_historical_references_modified':False}
 (case/'content-compaction.json').write_text(json.dumps(report,indent=2));sample('compact-evidence-finished-'+tag,True);print(report,flush=True)
if __name__=='__main__':compact(sys.argv[1])
