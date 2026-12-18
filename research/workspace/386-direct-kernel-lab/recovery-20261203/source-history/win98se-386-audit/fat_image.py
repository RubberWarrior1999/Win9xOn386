from pathlib import Path
import struct

class FATImage:
 def __init__(self,d):
  self.d=bytearray(d);self.bps=struct.unpack_from('<H',d,11)[0];self.spc=d[13];self.res=struct.unpack_from('<H',d,14)[0];self.nfat=d[16];self.entries=struct.unpack_from('<H',d,17)[0];self.spf=struct.unpack_from('<H',d,22)[0]
  self.root=(self.res+self.nfat*self.spf)*self.bps;self.root_size=self.entries*32;self.data=self.root+self.root_size
  total=struct.unpack_from('<H',d,19)[0] or struct.unpack_from('<I',d,32)[0];self.count=(total-self.data//self.bps)//self.spc;self.bits=12 if self.count<4085 else 16
 def getfat(self,n):
  off=self.res*self.bps+(n*3//2 if self.bits==12 else n*2);v=struct.unpack_from('<H',self.d,off)[0]
  return ((v>>4 if n&1 else v)&4095) if self.bits==12 else v
 def setfat(self,n,v):
  for i in range(self.nfat):
   off=(self.res+i*self.spf)*self.bps+(n*3//2 if self.bits==12 else n*2)
   if self.bits==12:
    old=struct.unpack_from('<H',self.d,off)[0];v2=(old&15)|(v<<4) if n&1 else (old&61440)|v
   else:v2=v
   struct.pack_into('<H',self.d,off,v2)
 def files(self):
  for off in range(self.root,self.root+self.root_size,32):
   e=self.d[off:off+32]
   if e[0] not in [0,229] and not e[11]&24:
    name=e[:8].decode().strip()+'.'+e[8:11].decode().strip();yield name,off
 def read(self,name):
  off=dict(self.files())[name];n=struct.unpack_from('<H',self.d,off+26)[0];size=struct.unpack_from('<I',self.d,off+28)[0];data=bytearray()
  while 2<=n<self.count+2:
   pos=self.data+(n-2)*self.spc*self.bps;data.extend(self.d[pos:pos+self.spc*self.bps]);n=self.getfat(n)
  return bytes(data[:size])
 def write(self,name,data):
  off=dict(self.files()).get(name)
  if off is None:
   off=next(x for x in range(self.root,self.root+self.root_size,32) if self.d[x] in [0,229]);self.d[off:off+32]=bytes(32)
  n=struct.unpack_from('<H',self.d,off+26)[0]
  while 2<=n<self.count+2:
   nxt=self.getfat(n);self.setfat(n,0);n=nxt
  size=self.spc*self.bps;clusters=[n for n in range(2,self.count+2) if not self.getfat(n)][: (len(data)+size-1)//size]
  assert len(clusters)*size>=len(data)
  for i,n in enumerate(clusters):
   self.setfat(n,clusters[i+1] if i+1<len(clusters) else (4095 if self.bits==12 else 65535));pos=self.data+(n-2)*size;payload=data[i*size:(i+1)*size];self.d[pos:pos+size]=payload+bytes(size-len(payload))
  base,ext=name.split('.');self.d[off:off+11]=(base.ljust(8)+ext.ljust(3)).encode();self.d[off+11]=32;struct.pack_into('<H',self.d,off+26,clusters[0] if clusters else 0);struct.pack_into('<I',self.d,off+28,len(data))

if __name__=='__main__':
 p=Path(__file__).resolve().parent/'original/boot-floppy.img';f=FATImage(p.read_bytes())
 for n,off in f.files():print(n,struct.unpack_from('<I',f.d,off+28)[0])
 for n in ['CONFIG.SYS','AUTOEXEC.BAT']:print(n,repr(f.read(n).decode(errors='replace')))
