from lab import *
from vm_support import fat_class
import shutil,re
src=O/'windows-profiles/98fe-386-cirrus-setupapi';dest=O/'mode8-pair';dest.mkdir(exist_ok=True)
a=dest/'am386';b=dest/'cx486dlc';assert not a.exists() and not b.exists();a.mkdir();b.mkdir()
shutil.copy2(src/'disk.img',a/'disk.img');fat=fat_class()(a/'disk.img',True);fat.write('BENCH.EXE',(O/'guest-mode8/BENCH.EXE').read_bytes());fat.close();shutil.copy2(a/'disk.img',b/'disk.img')
for case,cpu in [(a,'am386dx'),(b,'cx486dlc')]:
    shutil.copytree(src/'nvr',case/'nvr');cfg=(src/'86box.cfg').read_text(encoding='utf-8-sig');cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = '+cpu,cfg);(case/'86box.cfg').write_text(cfg,encoding='utf-8');prep=json.loads((src/'preparation.json').read_text());prep['benchmark_sha256']=sha(O/'guest-mode8/BENCH.EXE');(case/'preparation.json').write_text(json.dumps(prep,indent=2),encoding='utf-8')
digest=sha(a/'disk.img');assert sha(b/'disk.img')==digest
save('mode8-pair/preparation.json',{'source_private_case':str(src),'initial_disk_sha256':digest,'byte_identical_disks':True,'sole_machine_difference':'am386dx versus cx486dlc at40MHz; same ISA386 board and CirrusGD5422','guest_setup':'Existing SetupAPI-compatible driver install, followed by EnumDisplaySettingsA and ChangeDisplaySettingsA to request640x480x8','host_window_visible':False,'original_media_modified':False})
print('Prepared API-mode8 pair',digest,flush=True)
