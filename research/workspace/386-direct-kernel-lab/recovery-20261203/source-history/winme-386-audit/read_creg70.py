"""Read-only CREG tree parser; print only requested Java and startup records.
Layout reference: https://github.com/libyal/libcreg/blob/main/documentation/Windows%209x%20Registry%20File%20(CREG)%20format.asciidoc
No registry modification. The tree uses live hierarchy links, not deleted strings.
"""
from pathlib import Path
import struct,json,sys
def parse(path,locations=False):
 b=path.read_bytes();u=lambda p:struct.unpack_from('<I',b,p)[0];h=lambda p:struct.unpack_from('<H',b,p)[0]
 assert b[:4]==b'CREG'and b[32:36]==b'RGKN'
 entries={};at=u(8);blocks=h(16)
 for _ in range(blocks):
  assert b[at:at+4]==b'RGDB',(at,b[at:at+4]);end=at+u(at+4);idx=h(at+14);p=at+32
  while p+20<=end:
   size=u(p)
   if not size or p+size>end:break
   entryid=h(p+4);nlen=h(p+12);count=h(p+14)
   if entryid!=65535:
    assert 20+nlen<=size
    name=b[p+20:p+20+nlen].decode('cp1252');v=p+20+nlen;values=[]
    for i in range(count):
     kind=u(v);nl=h(v+8);dl=h(v+10);assert v+12+nl+dl<=p+size
     vn=b[v+12:v+12+nl].decode('cp1252');data=b[v+12+nl:v+12+nl+dl];values.append((vn,kind,data));v+=12+nl+dl
    entries[(idx,entryid)]=(name,values,p,size)
   p+=size
  at=end
 records=[];seen=set()
 def walk(off,parent):
  while off not in [0xffffffff]and off not in seen:
   seen.add(off);p=32+off;assert 32<=p<len(b)-28
   entry=entries.get((h(p+26),h(p+24)))
   key=parent
   if entry:
    name,values,entrypos,entrysize=entry;key=parent+'\\'+name
    assert sum(ord(c.upper())for c in name if ord(c)<128)==u(p+4),'Key name/hash mismatch'
    records.append((key,values,entrypos,entrysize)if locations else (key,values))
   child=u(p+16)
   if child!=off:walk(child,key)
   off=u(p+20)
 walk(u(40),'')
 return records
if __name__=='__main__':
 root=Path(__file__).resolve().parent
 for name in ['SYSTEM.DAT','USER.DAT']:
  p=root/'reports/install-386-v2/boot-failure/java-stage70/installed/WINDOWS'/name
  records=parse(p);selected=[]
  for key,values in records:
   if not any(x in key.lower()for x in ['runonce','javavm','java vm','java packages']):continue
   item={'key':key,'values':[]}
   for vn,kind,data in values:
    value=data.rstrip(b'\0').decode('cp1252',errors='replace')if kind==1 else data.hex()
    item['values'].append({'name':vn,'kind':kind,'value':value})
   selected.append(item)
  print(name,'live keys',len(records));print(json.dumps(selected,indent=2))
  (p.parent.parent/(name+'.startup.json')).write_text(json.dumps(selected,indent=2))
