"""Reproduce only the current prepared disk in bounded RAM, never a RAW file."""
from pathlib import Path
import json,hashlib,datetime,sys
S=Path(__file__).resolve().parents[1];E=S.parent;P=E.parent
sys.path.insert(0,str(E/'source'));from resources import require
require('current-prepared-R3-byte-exact-RAM-overlay',2_000_000)
parent=E/'windows/me-system-12';prep=json.loads((E/'windows/me-system-12b/preparation.json').read_text())
certificate=json.loads((parent/'disk-checkpoint-closed.json').read_text());assert certificate['reconstruction_byte_for_byte_verified']
source=(S/'source/query_preserved_me11_accessories.py').read_text();prefix=source[:source.index('view=DeltaView()')]
ns=dict(__file__=str(S/'source/query_preserved_me11_accessories.py'),__name__='bounded_delta_view_library');exec(compile(prefix,'qualified-bounded-delta-view','exec'),ns)
ns.update(parent=parent,c=certificate,rows={r['image_offset']:r for r in certificate['rows']});view=ns['DeltaView']()
class Overlay:
 def __init__(self):self.pos=0;self.blocks={};self.block=65536;self.size=certificate['logical_bytes']
 def seek(self,off,whence=0):
  self.pos=off if whence==0 else self.pos+off if whence==1 else self.size+off;assert 0<=self.pos<=self.size;return self.pos
 def tell(self):return self.pos
 def read(self,n):
  n=min(n,self.size-self.pos);out=bytearray()
  while n:
   at=self.pos//self.block*self.block;inside=self.pos-at;take=min(n,self.block-inside)
   if at in self.blocks:b=bytes(self.blocks[at][inside:inside+take])
   else:view.seek(self.pos);b=view.read(take)
   assert len(b)==take;out.extend(b);self.pos+=take;n-=take
  return bytes(out)
 def write(self,data):
  assert self.pos+len(data)<=self.size;remaining=memoryview(data);total=len(data)
  while remaining:
   at=self.pos//self.block*self.block;inside=self.pos-at;take=min(len(remaining),self.block-inside)
   if at not in self.blocks:
    assert (len(self.blocks)+1)*self.block<=2_000_000,'Bounded RAM overlay exceeded; never fall back to full RAW copy'
    view.seek(at);self.blocks[at]=bytearray(view.read(min(self.block,self.size-at)))
   self.blocks[at][inside:inside+take]=remaining[:take];self.pos+=take;remaining=remaining[take:]
  return total
 def flush(self):pass
 def close(self):view.close()
overlay=Overlay();fat_source=(P/'r6/source/win9x-r6-fat.py').read_text()
old="self.path=Path(path);self.f=self.path.open('r+b'if writable else'rb');self.writable=writable"
new="self.path=Path('current-prepared-R3-memory-overlay');self.f=path;self.writable=writable";assert fat_source.count(old)==1
fat_ns=dict(__name__='current_prepared_FAT_overlay');exec(compile(fat_source.replace(old,new),'same-FAT-writer-on-bounded-overlay','exec'),fat_ns)
f=fat_ns['Fat16'](overlay,True);inputs=[]
try:
 files={'R10EUX.EXE':Path(prep['benchmark_host_copy'])}
 files.update({name.upper():Path(r['source']) for name,r in prep['accessory_files'].items()})
 for name,path in files.items():
  b=path.read_bytes();digest=hashlib.sha256(b).hexdigest()
  assert digest==(prep['benchmark_sha256'] if name=='R10EUX.EXE' else prep['accessory_files'][name.lower()]['SHA256'])
  f.write(name,b);assert f.read(name)==b;inputs.append(dict(name=name,source=str(path),bytes=len(b),SHA256=digest))
 digest=hashlib.sha256();overlay.seek(0)
 while overlay.tell()<overlay.size:digest.update(overlay.read(min(1048576,overlay.size-overlay.tell())))
 actual=digest.hexdigest();matched=actual==prep['initial_HDD_SHA256']
 out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),parent_certificate=str(parent/'disk-checkpoint-closed.json'),
  parent_target_SHA256=certificate['target_sha256'],inputs=inputs,reconstructed_logical_bytes=overlay.size,
  expected_prepared_SHA256=prep['initial_HDD_SHA256'],actual_SHA256=actual,byte_exact_prepared_recipe=matched,
  changed_RAM_blocks=len(overlay.blocks),changed_RAM_bytes=sum(len(v) for v in overlay.blocks.values()),
  maximum_delta_reader_cache_bytes=8*65536,FAT_writer_SHA256=hashlib.sha256((P/'r6/source/win9x-r6-fat.py').read_bytes()).hexdigest(),
  RAW_file_materialized=False,live_mutable_disk_read=False,guest_or_ISO_modified=False,
  scope='Current R3 preparation only, from the preserved closed12 checkpoint; not restoration of deleted historical media')
 (S/'Me12-R3-prepared-recipe-byte-exact-proof.json').open('x').write(json.dumps(out,indent=2));assert matched,out
 print(json.dumps(dict(byte_exact=True,changed_RAM_bytes=out['changed_RAM_bytes'],RAW_created=False)))
finally:f.close()
