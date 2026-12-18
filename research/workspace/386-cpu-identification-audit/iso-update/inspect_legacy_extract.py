from pathlib import Path
import sys,json,hashlib
O=Path(__file__).resolve().parent;H=O.parents[1];sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pycdlib
results=[]
for r in json.loads((O/'iso-build.json').read_text()):
 c=pycdlib.PyCdlib();c.open(r['output_iso']);found=[]
 for p,ds,fs in c.walk(iso_path='/'):
  for n in fs:
   if n.lower().split(';')[0] in ('extract.exe','extract32.exe','cabinet.dll'):
    path=p.rstrip('/')+'/'+n;dest=O/'microsoft-validation'/(r['system']+'-'+n.lower().split(';')[0]);c.get_file_from_iso(local_path=str(dest),iso_path=path);raw=dest.read_bytes();found.append({'path':path,'local':str(dest),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'new_header':raw[int.from_bytes(raw[60:64],'little'):][:2].hex()})
 c.close();results.append({'system':r['system'],'files':found})
print(json.dumps(results,indent=2))
