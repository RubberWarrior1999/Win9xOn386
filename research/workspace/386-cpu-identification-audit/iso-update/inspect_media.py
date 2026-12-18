from pathlib import Path
import sys,struct,json,io
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
import pycdlib
records=[]
for kind,iso,folder in [('98fe','Windows 98 FE - 386 installer experimental.iso','WIN98'),('me','Windows Me - 386 installer experimental.iso','WIN9X')]:
 c=pycdlib.PyCdlib();c.open(str(ROOT/iso))
 for path,dirs,files in c.walk(iso_path='/'+folder):
  for name in files:
   if not name.upper().endswith(('.CAB','.CAB;1')):continue
   src=path.rstrip('/')+'/'+name;buf=io.BytesIO();c.get_file_from_iso_fp(buf,iso_path=src);b=buf.getvalue()
   if b[:4]!=b'MSCF':continue
   flags=struct.unpack_from('<H',b,30)[0];nf=struct.unpack_from('<H',b,26)[0];count=struct.unpack_from('<H',b,28)[0];at=struct.unpack_from('<I',b,16)[0];entries=[]
   for n in range(count):
    size,offset,idx,date,time,attr=struct.unpack_from('<II4H',b,at);at+=16;end=b.index(0,at);nm=b[at:end].decode('cp1252');at=end+1
    entries.append({'name':nm,'size':size,'offset':offset,'folder':idx,'date':date,'time':time,'attrs':attr})
   targets=[e for e in entries if e['name'].lower() in ('sysdm.cpl','vmm32.vxd')]
   if targets:
    dest=OUT/kind;dest.mkdir(parents=True,exist_ok=True);(dest/name.split(';')[0]).write_bytes(b)
    row={'system':kind,'iso_path':src,'cab_bytes':len(b),'flags':flags,'folders':nf,'files':count,'targets':targets,'entries':entries}
    records.append(row);print(json.dumps({k:v for k,v in row.items() if k!='entries'},indent=2))
 c.close()
(OUT/'cab-targets.json').write_text(json.dumps(records,indent=2))
