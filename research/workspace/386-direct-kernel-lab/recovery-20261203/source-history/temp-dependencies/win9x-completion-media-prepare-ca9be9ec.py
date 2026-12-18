from pathlib import Path
import json,sys,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r4'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pycdlib
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
records=json.loads((O/'build.json').read_text());patches={s:{}for s in ['98fe','98se','me']}
for x in records:patches[x['system']][x['file']]={'path':x['output'],'sha256':x['output_sha256'],'allowed_source_sha256':[x['baseline_sha256']]}
(O/'patches.json').write_text(json.dumps(patches,indent=2));sources=[]
for r in json.loads((P/'r3/ISO-build.json').read_text()):
 system=r['system'];iso=Path(r['output']);assert sha(iso)==r['sha256'];root=O/'baseline-main'/system;root.mkdir(parents=True,exist_ok=True);sub='WIN9X'if system=='me'else'WIN98';c=pycdlib.PyCdlib();c.open(str(iso));members=[]
 for parent,_,names in c.walk(iso_path='/'+sub):
  if parent.upper()!='/'+sub:continue
  for name in names:
   if not name.upper().split(';')[0].endswith('.CAB'):continue
   path=parent.rstrip('/')+'/'+name;dest=root/name.split(';')[0]
   with dest.open('wb')as f:c.get_file_from_iso_fp(f,iso_path=path)
   members.append({'iso_path':path,'file':str(dest),'sha256':sha(dest)})
 c.close();sources.append({'system':system,'iso':str(iso),'sha256':r['sha256'],'cabinets':members});print(system,'R3 baseline cabinets',len(members),flush=True)
(O/'baseline.json').write_text(json.dumps(sources,indent=2))
script=(P/'r3/build_cabinets.py').read_text().replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r4'")
(O/'build_cabinets.py').write_text(script)
