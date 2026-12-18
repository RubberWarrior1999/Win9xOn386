"""Read installed Java package files and locate their original CAB members."""
from pathlib import Path
import sys,struct,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error/xml-java-repair'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
names=['XMLDSO4.CAB','DAJAVA.CAB','IEJAVA.CAB']
rows=[]
with (R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img').open('rb')as f:
 for name in names:
  paths=[('WINDOWS','JAVA','CLASSES',name),('WINDOWS','SYSTEM',name)]
  for path in paths:
   try:b=locate(f,path)[0]
   except AssertionError:rows.append({'path':'/'.join(path),'present':False});continue
   rows.append({'path':'/'.join(path),'present':True,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
source=[]
for cab in (R/'original').rglob('*.cab'):
 b=cab.read_bytes()
 if b[:4]!=b'MSCF':continue
 at=struct.unpack_from('<I',b,16)[0]
 for _ in range(struct.unpack_from('<H',b,28)[0]):
  size=struct.unpack_from('<I',b,at)[0];end=b.index(0,at+16);name=b[at+16:end].decode('cp1252');at=end+1
  if name.upper()in names:source.append({'cab':str(cab),'name':name,'bytes':size})
report={'installed':rows,'distribution_members':source}
(O/'package-file-check.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
