from lab import *
from vm_support import fat_class
import shutil,re
src=O/'windows-profiles/98fe-386-cirrus-setupapi';dest=O/'mode8-r2-retry/cx486dlc';assert not dest.exists();dest.mkdir(parents=True)
shutil.copy2(src/'disk.img',dest/'disk.img');f=fat_class()(dest/'disk.img',True);f.write('BENCH.EXE',(O/'guest-mode8/BENCH.EXE').read_bytes());f.close()
shutil.copytree(src/'nvr',dest/'nvr');cfg=(src/'86box.cfg').read_text(encoding='utf-8-sig');cfg=re.sub(r'(?m)^cpu_family\s*=.*','cpu_family = cx486dlc',cfg);(dest/'86box.cfg').write_text(cfg,encoding='utf-8');shutil.copy2(src/'preparation.json',dest/'preparation.json')
digest=sha(dest/'disk.img');prior=json.loads((O/'mode8-r2-pair/preparation.json').read_text());assert digest==prior['initial_disk_sha256']
save('mode8-r2-retry/preparation.json',{'initial_disk_sha256':digest,'identical_to_Am386_initial_disk':True,'NVR_source':str(src/'nvr'),'reason':'First DLC controller aborted when text-buffer API correctly reported normal graphics mode. Evidence retained; retry ignores this ordinary API condition.','host_window_visible':False,'reference_ISOs_modified':False})
print('Prepared identical DLC retry',digest,flush=True)
