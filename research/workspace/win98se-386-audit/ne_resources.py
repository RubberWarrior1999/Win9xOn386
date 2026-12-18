from pathlib import Path
import struct,json
root=Path(__file__).resolve().parent
for p in [root/'original/WIN98/W98SETUP.BIN',root/'expanded/suwin.exe']:
 d=p.read_bytes();ne=struct.unpack_from('<I',d,60)[0];cur=ne+struct.unpack_from('<H',d,ne+0x24)[0];shift=struct.unpack_from('<H',d,cur)[0];cur+=2;strings={}
 while True:
  typ,count,reserved=struct.unpack_from('<HHI',d,cur);cur+=8
  if not typ:break
  for i in range(count):
   off,size,flags,rid,handle,usage=struct.unpack_from('<6H',d,cur);cur+=12
   if typ==0x8006:
    pos=off<<shift
    for j in range(16):
     sz=d[pos];pos+=1;value=d[pos:pos+sz].decode('cp1252',errors='replace');pos+=sz
     if value:
      sid=((rid&32767)-1)*16+j;strings[sid]=value
      if any(t in value.lower() for t in ['486','processor','pentium','memory']):print(p.name,hex(sid),repr(value))
 (root/'reports'/f'{p.name}.strings.json').write_text(json.dumps(strings,indent=2))
