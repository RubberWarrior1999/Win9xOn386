from pathlib import Path
import struct
class Fat16:
 def __init__(self,path,writable=False):
  self.path=Path(path);self.f=self.path.open('r+b'if writable else'rb');self.writable=writable
  self.f.seek(454);self.start=struct.unpack('<I',self.f.read(4))[0];b=self.read_at(self.start*512,512)
  self.bps=struct.unpack_from('<H',b,11)[0];self.spc=b[13];self.res=struct.unpack_from('<H',b,14)[0];self.nf=b[16];self.nr=struct.unpack_from('<H',b,17)[0];self.spf=struct.unpack_from('<H',b,22)[0];total=struct.unpack_from('<H',b,19)[0]or struct.unpack_from('<I',b,32)[0]
  self.root=(self.start+self.res+self.nf*self.spf)*self.bps;self.data=self.root+((self.nr*32+self.bps-1)//self.bps)*self.bps;self.cb=self.spc*self.bps;self.count=((self.start+total)*self.bps-self.data)//self.cb
  assert self.bps==512 and 4085<=self.count<65525,'FAT16 only'
  self.fat=bytearray(self.read_at((self.start+self.res)*self.bps,self.spf*self.bps))
 def read_at(self,a,n):self.f.seek(a);return self.f.read(n)
 def write_at(self,a,b):assert self.writable;self.f.seek(a);self.f.write(b)
 def chain(self,c):
  out=[];seen=set()
  while 2<=c<self.count+2 and c not in seen:
   seen.add(c);out.append(c);c=struct.unpack_from('<H',self.fat,c*2)[0]
  assert not(2<=c<self.count+2),'cyclic FAT chain'
  return out
 def cluster_at(self,c):return self.data+(c-2)*self.cb
 def directory(self,c=0):
  blocks=[(self.root,self.nr*32)]if c==0 else[(self.cluster_at(x),self.cb)for x in self.chain(c)]
  entries=[]
  for base,size in blocks:
   b=self.read_at(base,size)
   for off in range(0,size,32):
    e=b[off:off+32]
    if not e[0]:return entries
    if e[0]==229 or e[11]==15 or e[11]&8:continue
    n=e[:8].decode('cp437').rstrip();ext=e[8:11].decode('cp437').rstrip()
    entries.append(dict(name=n+('.'+ext if ext else''),attr=e[11],cluster=struct.unpack_from('<H',e,26)[0],size=struct.unpack_from('<I',e,28)[0],offset=base+off,raw=e))
  return entries
 def find(self,name):
  parts=name.strip('/').upper().split('/');c=0
  for k,p in enumerate(parts):
   e=next((v for v in self.directory(c)if v['name']==p),None)
   if e is None:return None
   if k<len(parts)-1:assert e['attr']&16;c=e['cluster']
  return e
 def read(self,name):
  e=self.find(name)
  if e is None:return None
  return b''.join(self.read_at(self.cluster_at(c),self.cb)for c in self.chain(e['cluster']))[:e['size']]
 def write(self,name,data):
  parts=name.strip('/').upper().split('/');directory=0
  for p in parts[:-1]:
   e=next(v for v in self.directory(directory)if v['name']==p);assert e['attr']&16;directory=e['cluster']
  e=self.find(name)
  if e:
   assert not e['attr']&16;entry=bytearray(e['raw']);offset=e['offset'];old=self.chain(e['cluster'])
  else:
   n,_,ext=parts[-1].partition('.');assert 1<=len(n)<=8 and len(ext)<=3;entry=bytearray(32);entry[:11]=(n.ljust(8)+ext.ljust(3)).encode('ascii');entry[11]=32;old=[];offset=None
   blocks=[(self.root,self.nr*32)]if directory==0 else[(self.cluster_at(c),self.cb)for c in self.chain(directory)]
   for base,size in blocks:
    b=self.read_at(base,size)
    for off in range(0,size,32):
     if b[off]in [0,229]:offset=base+off;break
    if offset is not None:break
   assert offset is not None,'directory full'
  needed=(len(data)+self.cb-1)//self.cb
  free=[c for c in range(2,self.count+2)if struct.unpack_from('<H',self.fat,c*2)[0]==0]
  clusters=old[:needed]+free[:max(0,needed-len(old))];assert len(clusters)==needed,'disk full'
  for c in old:struct.pack_into('<H',self.fat,c*2,0)
  for j,c in enumerate(clusters):
   struct.pack_into('<H',self.fat,c*2,clusters[j+1]if j+1<len(clusters)else 65535)
   payload=data[j*self.cb:(j+1)*self.cb];self.write_at(self.cluster_at(c),payload.ljust(self.cb,b'\0'))
  struct.pack_into('<H',entry,26,clusters[0]if clusters else 0);struct.pack_into('<I',entry,28,len(data))
  for j in range(self.nf):self.write_at((self.start+self.res+j*self.spf)*self.bps,self.fat)
  self.write_at(offset,entry);self.f.flush()
 def close(self):self.f.close()
