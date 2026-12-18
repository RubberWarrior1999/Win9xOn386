from pathlib import Path
import struct,json
root=Path(__file__).resolve().parent
def inspect(p):
 d=p.read_bytes(); ne=struct.unpack_from('<I',d,0x3c)[0]
 if d[ne:ne+2]!=b'NE': return
 n=struct.unpack_from('<H',d,ne+0x1c)[0];tab=ne+struct.unpack_from('<H',d,ne+0x22)[0];shift=struct.unpack_from('<H',d,ne+0x32)[0]
 rels=[]
 for i in range(n):
  sector,size,flags,minimum=struct.unpack_from('<4H',d,tab+8*i);off=sector<<shift;size=size or 65536
  if not flags&0x100 or not sector:continue
  count=struct.unpack_from('<H',d,off+size)[0]
  for j in range(count):
   typ,flg,src,t1,t2=struct.unpack_from('<BBHHH',d,off+size+2+j*8)
   sources=[]; cur=src
   while cur!=65535 and cur<size and cur not in sources:
    sources.append(cur)
    if flg&4: break
    cur=struct.unpack_from('<H',d,off+cur)[0]
   x={'seg':i+1,'type':typ,'flags':flg,'source_offsets':sources,'file_offsets':[off+s for s in sources],'target1':t1,'target2':t2}
   rels.append(x)
   if flg&3==0 and t1&255==1 and t2 in [0xdb,0x9c,0x6d,0x101]:print(p.name,x)
 (root/'reports'/f'{p.name}.relocations.json').write_text(json.dumps(rels,indent=2))
 print(p.name,'relocations:',len(rels))
for p in [root/'original/WIN98/W98SETUP.BIN',root/'expanded/suwin.exe',root/'expanded/setupx.dll']: inspect(p)
