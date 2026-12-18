"""Read a verified current-project checkpoint as a file, without a raw image.

Only a small LRU of decoded64KiB blocks is retained. No write API exists.
"""
from common import *
import collections,struct,io,types
class DeltaView:
 def __init__(self,case):
  case=Path(case).resolve();assert case.is_relative_to(O.resolve());self.meta=json.loads((case/'disk-checkpoint.json').read_text());self.rows={r['image_offset']:r for r in self.meta['rows']};assert len(self.rows)==len(self.meta['rows']);assert sha(case/'disk-checkpoint.zlibdelta')==self.meta['pack_sha256'];assert sha(self.meta['base_path'])==self.meta['base_sha256'];self.base=Path(self.meta['base_path']).open('rb');self.pack=(case/'disk-checkpoint.zlibdelta').open('rb');self.cache=collections.OrderedDict();self.pos=0;self.size=self.meta['logical_bytes'];self.block=self.meta['block_bytes'];assert self.meta['reconstruction_byte_for_byte_verified'] and self.block==65536
 def seek(self,offset,whence=0):
  assert whence in (0,1,2);self.pos=(0 if whence==0 else self.pos if whence==1 else self.size)+offset;assert 0<=self.pos<=self.size;return self.pos
 def tell(self):return self.pos
 def read(self,n=-1):
  n=self.size-self.pos if n<0 else min(n,self.size-self.pos);out=bytearray()
  while n:
   at=self.pos//self.block*self.block;inside=self.pos-at;take=min(n,self.block-inside)
   if at in self.rows:
    if at not in self.cache:
     r=self.rows[at];self.pack.seek(r['pack_offset']);data=zlib.decompress(self.pack.read(r['compressed_bytes']));assert len(data)==r['bytes'] and hashlib.sha256(data).hexdigest()==r['sha256'];self.cache[at]=data
     if len(self.cache)>4:self.cache.popitem(last=False)
    self.cache.move_to_end(at);data=self.cache[at][inside:inside+take]
   else:self.base.seek(self.pos);data=self.base.read(take)
   assert len(data)==take;out.extend(data);self.pos+=take;n-=take
  return bytes(out)
 def close(self):self.base.close();self.pack.close()
def fat_view(case):
 source=(P/'r6/source/win9x-r6-fat.py').read_text();needle="self.path=Path(path);self.f=self.path.open('r+b'if writable else'rb');self.writable=writable";assert source.count(needle)==1;source=source.replace(needle,"assert not writable;self.path=None;self.f=path;self.writable=False",1).replace("v['name']==p","v['name'].upper()==p");ns={'__name__':'e_delta_FAT'};exec(compile(source,'read-only-FAT-checkpoint-view','exec'),ns);view=DeltaView(case)
 try:return ns['Fat16'](view)
 except BaseException:view.close();raise
