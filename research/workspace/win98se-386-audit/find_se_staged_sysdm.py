"""Read-only FAT16 scan for Setup's staged SYSDM; no guest log contents."""
from pathlib import Path
import struct,hashlib,json,datetime
R=Path(__file__).resolve().parent
D=R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img'
rows=[]
with D.open('rb') as f:
 def read(off,n):
  f.seek(off);return f.read(n)
 start=struct.unpack_from('<I',read(0,512),454)[0]
 b=read(start*512,512);bps=struct.unpack_from('<H',b,11)[0];spc=b[13];res=struct.unpack_from('<H',b,14)[0];nf=b[16];nr=struct.unpack_from('<H',b,17)[0];spf=struct.unpack_from('<H',b,22)[0]
 fat=read((start+res)*bps,spf*bps)
 assert all(read((start+res+i*spf)*bps,spf*bps)==fat for i in range(1,nf))
 root=(start+res+nf*spf)*bps;unit=bps*spc;data=root+((nr*32+bps-1)//bps)*bps
 def chain(c):
  out=[];seen=set()
  while 2<=c<0xfff0:
   assert c not in seen;seen.add(c);out.append(read(data+(c-2)*unit,unit));c=struct.unpack_from('<H',fat,c*2)[0]
  assert c>=0xfff8
  return b''.join(out)
 def walk(buf,path=()):
  for off in range(0,len(buf),32):
   e=buf[off:off+32]
   if not e[0]:break
   if e[0]==229 or e[11]==15 or e[11]&8:continue
   n=e[:8].decode('cp437').strip();ext=e[8:11].decode('cp437').strip();name=n+('.'+ext if ext else '')
   if name in ('.','..'):continue
   p=path+(name,);c=struct.unpack_from('<H',e,26)[0]
   if e[11]&16:walk(chain(c),p)
   elif name=='SYSDM.CPL':
    size=struct.unpack_from('<I',e,28)[0];payload=chain(c)[:size]
    rows.append({'guest_path':'\\'.join(p),'bytes':len(payload),'sha256':hashlib.sha256(payload).hexdigest(),'matches_patched_source':payload==(R/'cpu-detection/patched/SYSDM.CPL').read_bytes()})
 walk(read(root,nr*32))
report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Read-only consistent FAT snapshot; staged copy is not final installation validation.','SYSDM_copies':rows}
(R/'reports/se-automatic-v1/staged-sysdm-snapshot.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
