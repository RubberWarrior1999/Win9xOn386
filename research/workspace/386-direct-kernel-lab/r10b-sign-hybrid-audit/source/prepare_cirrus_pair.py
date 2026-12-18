from lab import *
from vm_support import fat_class
import shutil,re
src=O/'windows-profiles/98fe-386-cirrus'
dest=O/'cirrus-pair';dest.mkdir(exist_ok=True)
a=dest/'am386';b=dest/'cx486dlc'
assert not a.exists() and not b.exists()
a.mkdir();b.mkdir();source_hash=sha(src/'disk.img')
shutil.copy2(src/'disk.img',a/'disk.img')
fat=fat_class()(a/'disk.img',True)
m=fat.read('MSDOS.SYS');m=re.sub(rb'(?im)^AutoScan\s*=.*',b'AutoScan=0',m) if re.search(rb'(?im)^AutoScan\s*=',m) else m.replace(b'[Options]',b'[Options]\r\nAutoScan=0');fat.write('MSDOS.SYS',m);fat.close()
shutil.copy2(a/'disk.img',b/'disk.img')
for case,family in [(a,'am386dx'),(b,'cx486dlc')]:
    shutil.copytree(src/'nvr',case/'nvr');cfg=(src/'86box.cfg').read_text(encoding='utf-8-sig');cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = '+family,cfg);(case/'86box.cfg').write_text(cfg,encoding='utf-8')
    shutil.copy2(src/'preparation.json',case/'preparation.json')
ha,hb=sha(a/'disk.img'),sha(b/'disk.img');assert ha==hb
assert sha(src/'disk.img')==source_hash
save('cirrus-pair/preparation.json',{'source_private_failed_case':str(src),'source_sha256':source_hash,'initial_disk_sha256':ha,'disk_copies_byte_identical':True,'same_NVR_initial_state':True,'sole_configuration_difference':'cpu_family am386dx versus cx486dlc; same ASUS ISA-386C, 40 MHz, 32MB, CL-GD5422 ISA, interpreter, ROM tree','scope':'Reproduction of the previously failing manual display configuration, not proof of a correctly installed Cirrus driver','reference_ISO_modified':False})
print('Prepared identical disk controls',ha,flush=True)
