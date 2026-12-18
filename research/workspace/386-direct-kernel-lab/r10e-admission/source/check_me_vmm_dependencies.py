"""Read-only dependency inventory from the frozen Me image, no cross-OS copy."""
from common import *
from resources import require
import sys,types
require('Me-packed-display-dependencies',1_000_000)
s=(O/'source/extract_vmm32.py').read_text();end=s.index("v=next(x for x in directory");s=s[:end].replace("D/'windows/fe-A3/disk.img'","D/'windows/me-A5/disk.img'")
ns={'__name__':'e_Me_W4_directory','__file__':str(O/'source/check_me_vmm_dependencies.py')};exec(compile(s,'e-Me-read-only-W4-directory','exec'),ns)
f=ns['fat_class']()(D/'windows/me-A5/disk.img');files=[]
try:
 for name in ['CIRRUS.DRV','CIRRUS.VXD','VFLATD.VXD','VDD.VXD','PNPDRVR.DRV']:
  try:data=f.read('WINDOWS/SYSTEM/'+name)
  except FileNotFoundError:data=None
  files.append({'name':name,'standalone_present':bool(data),'bytes':len(data) if data else 0,'sha256':hashlib.sha256(data).hexdigest() if data else None})
finally:f.close()
write('Me-packed-display-dependencies.json',{'source':'Frozen R10d Me-A5','VMM32_sha256':hashlib.sha256(ns['raw']).hexdigest(),'chunks':ns['count'],'packed_modules':ns['directory'],'VFLATD_packed_present':any(x['name'].upper()=='VFLATD' for x in ns['directory']),'standalone_files':files,'scope':'Presence inventory, not proof of runtime loading or compatibility.','no_files_added_to_guest':True,'no_cross_OS_driver_copy':True})
print('MeVFLATD packed:',any(x['name'].upper()=='VFLATD' for x in ns['directory']),'standalone:',files,flush=True)
