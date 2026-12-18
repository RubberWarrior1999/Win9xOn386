from lab import *
from vm_support import fat_class
import shutil,sys,re
system=sys.argv[1];source=O/'windows-profiles'/(system+'-386-cirrus');dest=O/'windows-profiles'/(system+'-dlc-cirrus-control');assert not dest.exists();dest.mkdir()
for name in['disk.img','preparation.json']:shutil.copy2(source/name,dest/name)
shutil.copytree(source/'nvr',dest/'nvr');cfg=(source/'86box.cfg').read_text(encoding='utf-8');cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = cx486dlc',cfg);(dest/'86box.cfg').write_text(cfg,encoding='utf-8')
fat=fat_class()(dest/'disk.img',True);m=fat.read('MSDOS.SYS')
if m:
 m=re.sub(rb'(?im)^AutoScan\s*=.*',b'AutoScan=0',m)if re.search(rb'(?im)^AutoScan\s*=',m)else m.replace(b'[Options]',b'[Options]\r\nAutoScan=0');fat.write('MSDOS.SYS',m)
fat.close();save(str(dest.relative_to(O)/'control.json'),{'scope':'Cx486DLC same-board functional control, not an Am386 frequency or timing measurement','source_private_clone':str(source),'original_media_modified':False})
