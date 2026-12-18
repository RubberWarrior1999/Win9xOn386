from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pycdlib
root=Path(__file__).resolve().parent
iso=root.parent/'Windows Me (101 - Retail Full).iso'
out=root/'original';out.mkdir(exist_ok=True)
c=pycdlib.PyCdlib();c.open(str(iso));entries=[]
print('Joliet:',c.has_joliet(),'El Torito:',bool(c.eltorito_boot_catalog))
for path,dirs,files in c.walk(iso_path='/'):
 for name in files:
  src=path.rstrip('/')+'/'+name;rec=c.get_record(iso_path=src)
  entries.append({'path':src,'size':rec.data_length})
  if path.upper() in ['/WIN9X','/WINME','/']:
   dst=out/path.lstrip('/')/name.split(';')[0];dst.parent.mkdir(parents=True,exist_ok=True)
   c.get_file_from_iso(local_path=str(dst),iso_path=src)
for e in entries:
 if '/' not in e['path'][1:] or any(t in e['path'].upper() for t in ['SETUP','MINI.CAB','PRECOPY','BOOT']):print(e)
c.close()
with iso.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
(root/'iso-manifest.json').write_text(json.dumps({'source':str(iso),'sha256':sha,'files':entries},indent=2))
