"""Inspect the closed Me4 checkpoint while Me5 runs, never read its live disk."""
from common import *
from checkpoint_view import fat_view
import sys
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
view=fat_view(O/'windows/me-trace-4');base=fat_class()(D/'windows/me-A5/disk.img');files=[];inilines=[]
try:
 for name in ['WINDOWS/SYSTEM.INI','WINDOWS/SYSTEM.DAT','WINDOWS/INF/OEM0.INF','R10DCIR.INF']:
  data=view.read(name);prior=base.read(name)
  row={'path':name,'present':data is not None,'bytes':len(data) if data else 0,'sha256':hashlib.sha256(data).hexdigest() if data else None,'base_sha256':hashlib.sha256(prior).hexdigest() if prior else None,'changed_from_frozen_base':data!=prior}
  if name.endswith('SYSTEM.DAT') and data:row['registered_INF_string_occurrences']=data.lower().count(b'oem0.inf');row['prior_registered_INF_string_occurrences']=(prior or b'').lower().count(b'oem0.inf')
  if name.endswith('SYSTEM.INI') and data:
   section=''
   for line in data.decode('cp1252').splitlines():
    line=line.strip()
    if line.startswith('['):section=line
    elif '=' in line and (line.split('=',1)[0].strip().lower() in ['display.drv','sdisplay.drv','display','display.drv.description'] or line.split('=',1)[1].strip().lower().startswith(('*vflatd','cirrus'))):inilines.append({'section':section,'line':line})
  files.append(row)
 inf=view.read('WINDOWS/INF/OEM0.INF');source=view.read('R10DCIR.INF');same=bool(inf and inf==source)
 inf_listing=[{'name':r['name'],'bytes':r['size']} for r in view.directory(view.find('WINDOWS/INF')['cluster']) if r['name'].upper().startswith(('OEM','R10'))]
finally:view.close();base.close()
result={'source':'Verified closed Me-trace-4 checkpoint through read-only delta overlay; live me-graphics-1 disk not opened.','files':files,'display_INI_lines':inilines,'native_registered_INF_byte_exact':same,'INF_directory_listing':inf_listing,'no_raw_image_created':True,'maximum_decoded_block_cache_bytes':4*65536,'scope':'Committed file/hive changes before reboot, not actual active driver proof. Native success does not imply that all cache writes reached this captured disk.'};write('Me-persisted-native-install.json',result);print(result,flush=True)
