"""Extract the distribution OSD manifest only, to obtain package namespaces."""
from pathlib import Path
import sys,struct,json,hashlib,re
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error/iejava';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/iso-update'))
from fat_file import locate
from microsoft_fdi import extract
with (R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img').open('rb')as f:
 b=locate(f,('WINDOWS','SYSTEM','IEJAVA.CAB'))[0]
assert b[:4]==b'MSCF';(O/'IEJAVA.CAB').write_bytes(b);at=struct.unpack_from('<I',b,16)[0];names=[]
for _ in range(struct.unpack_from('<H',b,28)[0]):
 end=b.index(0,at+16);names.append(b[at+16:end].decode('cp1252'));at=end+1
osd=[n for n in names if n.lower().endswith('.osd')];assert osd
r=extract(O/'IEJAVA.CAB',O/'manifests',osd);assert r['Microsoft_FDICopy_success']
manifests=[{'name':n,'text':(O/'manifests'/n).read_text(encoding='cp1252')}for n in osd]
report={'cab_bytes':len(b),'cab_sha256':hashlib.sha256(b).hexdigest(),'members':names,'OSD_manifests':manifests,'source_command':r'C:\WINDOWS\SYSTEM\iejava.cab,0,0,0,0,0,10','actual_guest_installation_verified':False}
(O/'package-inspection.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
