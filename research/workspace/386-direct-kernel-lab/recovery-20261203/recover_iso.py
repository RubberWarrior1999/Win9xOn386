"""Byte-exact ISO reconstruction from deduplicated file payloads and raw layout gaps.

Capture requires PyCdlib. Listing, verification and restoration use Python's
standard library only. No active image is overwritten or deleted by this tool.
"""
from pathlib import Path
import argparse,json,hashlib,zlib,sys,re,os,time,functools
ROOT=Path(__file__).resolve().parent
MEDIA=ROOT/'iso-recovery';BLOBS=MEDIA/'payloads';MANIFESTS=MEDIA/'releases';LAYOUTS=MEDIA/'layouts'
KNOWN_BLOBS=None
@functools.lru_cache(maxsize=8192)
def small_blob(h):return blobpath(h).read_bytes()
def digest(data):return hashlib.sha256(data).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,value):p.write_text(json.dumps(value,indent=2),encoding='utf-8')
def system_of(name):
 low=name.lower()
 if 'windows 98 fe' in low:return '98fe'
 if 'windows 98 se' in low:return '98se'
 if 'windows me' in low:return 'me'
 raise ValueError('Unrecognized project ISO '+name)
def label(name):return re.sub('[^a-z0-9]+','-',name.lower()).strip('-')
def blobpath(h):
 assert re.fullmatch('[0-9a-f]{64}',h)
 return BLOBS/h[:2]/(h+'.blob')
def capture(path):
 global KNOWN_BLOBS
 if KNOWN_BLOBS is None:KNOWN_BLOBS={p.stem for p in BLOBS.glob('*/*.blob')}
 sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python');import pycdlib
 ident=label(path.stem);dest=MANIFESTS/(ident+'.json')
 if dest.exists():return load(dest)
 c=pycdlib.PyCdlib();c.open(str(path));extents={};empty=[]
 try:
  for directory,dirs,files in c.walk(iso_path='/'):
   for name in files:
    iso_name=directory.rstrip('/')+'/'+name;r=c.get_record(iso_path=iso_name)
    assert not r.file_flags&0x80,'Multi-extent file needs explicit support'
    assert not r.file_unit_size and not r.interleave_gap_size,'Interleaved payload not certified'
    size=r.data_length
    if not size:empty.append(iso_name);continue
    at=r.extent_location()*2048
    extents.setdefault((at,size),[]).append(iso_name)
 finally:c.close()
 total=path.stat().st_size;position=0;overall=hashlib.sha256();gaps=[];payloads=[];compressor=zlib.compressobj(6);layout_name=ident+'.zlib';layout=LAYOUTS/layout_name
 with path.open('rb')as f,layout.open('xb')as packed:
  def gap(end):
   nonlocal position
   if end==position:return
   assert end>position
   data=f.read(end-position);assert len(data)==end-position
   gaps.append({'offset':position,'bytes':len(data),'sha256':digest(data)});overall.update(data);packed.write(compressor.compress(data));position=end
  for(at,size),names in sorted(extents.items()):
   assert at>=position and at+size<=total,'Overlapping or out-of-range file extent'
   gap(at);data=f.read(size);assert len(data)==size;h=digest(data);overall.update(data);position=at+size;p=blobpath(h)
   if h not in KNOWN_BLOBS:
    p.parent.mkdir(exist_ok=True)
    with p.open('xb')as output:output.write(data)
    KNOWN_BLOBS.add(h)
   payloads.append({'offset':at,'bytes':size,'sha256':h,'ISO9660_paths':names})
  gap(total);packed.write(compressor.flush())
 result={'id':ident,'system':system_of(path.name),'source_name':path.name,'source_path':str(path),'bytes':total,'sha256':overall.hexdigest(),'payloads':payloads,'zero_size_files':empty,'layout_file':layout_name,'layout_sha256':hashlib.file_digest(layout.open('rb'),'sha256').hexdigest(),'gaps':gaps,'boot_and_directory_metadata':'Every byte outside listed ISO file extents is retained in the compressed raw gap stream, including Joliet, directories, boot catalog, El Torito image if hidden and padding.','requires_old_ISO_for_restore':False};save(dest,result);return result
def ordered_chunks(m,verify_blobs=True):
 layout=LAYOUTS/m['layout_file'];assert hashlib.file_digest(layout.open('rb'),'sha256').hexdigest()==m['layout_sha256'];raw=zlib.decompress(layout.read_bytes());cursor=0;parts=[]
 for g in m['gaps']:
  data=raw[cursor:cursor+g['bytes']];cursor+=g['bytes'];assert len(data)==g['bytes']and digest(data)==g['sha256'];parts.append((g['offset'],'gap',data))
 assert cursor==len(raw)
 for p in m['payloads']:parts.append((p['offset'],'payload',p))
 position=0
 for at,kind,data in sorted(parts,key=lambda x:x[0]):
  assert at==position,'Coverage must be complete and nonoverlapping'
  if kind=='payload':
   p=data;data=small_blob(p['sha256'])if p['bytes']<=262144 else blobpath(p['sha256']).read_bytes();assert len(data)==p['bytes']
   if verify_blobs:assert digest(data)==p['sha256']
  yield data;position+=len(data)
 assert position==m['bytes']
def verify(m):
 h=hashlib.sha256()
 for data in ordered_chunks(m):h.update(data)
 assert h.hexdigest()==m['sha256'],'Reconstructed image differs';return h.hexdigest()
def restore(m,output):
 output=output.resolve();assert output.suffix.lower()=='.iso'and not output.exists(),'Choose a NEW .iso output, never an active path';output.parent.mkdir(parents=True,exist_ok=True);h=hashlib.sha256()
 with output.open('xb')as f:
  for data in ordered_chunks(m):f.write(data);h.update(data)
 assert output.stat().st_size==m['bytes']and h.hexdigest()==m['sha256'];actual=hashlib.file_digest(output.open('rb'),'sha256').hexdigest();assert actual==m['sha256'];return {'release':m['id'],'output':str(output),'bytes':m['bytes'],'sha256':actual,'matches_archived_source':True}
def catalogue():return[load(p)for p in sorted(MANIFESTS.glob('*.json'))]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['capture-all','list','verify','restore']);p.add_argument('--release');p.add_argument('--system',choices=['98fe','98se','me']);p.add_argument('--output',type=Path);args=p.parse_args()
 for folder in[MEDIA,BLOBS,MANIFESTS,LAYOUTS]:folder.mkdir(exist_ok=True)
 if args.action=='capture-all':
  inventory=load(ROOT/'media-inventory-before.json');rows=[Path(x['path'])for x in inventory['files']if x['kind']=='ISO'];report=[]
  # Latest images are captured first. Each prior revision stores only unique
  # payload bytes; raw layouts are compressed separately, not retained as ISOs.
  rows.sort(key=lambda p:('r6e'not in p.name.lower(),str(p)))
  for n,path in enumerate(rows,1):
   started=time.monotonic();m=capture(path);h=verify(m);report.append({'id':m['id'],'system':m['system'],'path':str(path),'sha256':h,'bytes':m['bytes'],'virtual_roundtrip_exact':True});print('Captured and verified',n,'/',len(rows),path.name,round(time.monotonic()-started,1),'s',flush=True)
  blobs=list(BLOBS.glob('*/*.blob'));save(ROOT/'ISO-capture-verification.json',{'releases':report,'unique_payloads':len(blobs),'payload_bytes':sum(p.stat().st_size for p in blobs),'layout_bytes':sum(p.stat().st_size for p in LAYOUTS.glob('*.zlib')),'old_ISOs_required_for_restore':False});return
 rows=catalogue()
 if args.system:rows=[x for x in rows if x['system']==args.system]
 if args.release:rows=[x for x in rows if x['id']==args.release]
 assert rows,'No matching archived release'
 if args.action=='list':
  for x in rows:print(x['id'],x['system'],x['sha256'])
 elif args.action=='verify':
  for m in rows:print(m['id'],verify(m),'verified',flush=True)
 else:
  assert len(rows)==1 and args.output,'Select exactly one release and --output';print(json.dumps(restore(rows[0],args.output)),flush=True)
if __name__=='__main__':main()
