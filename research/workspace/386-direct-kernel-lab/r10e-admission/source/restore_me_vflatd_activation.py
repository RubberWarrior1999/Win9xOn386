"""Complete the private display load list from this Me installation's INF."""
from common import *
import sys,re
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
tag='me-graphics-4';case=O/'windows'/tag;prep=read(f'windows/{tag}/preparation.json');cp=Path(prep['reused_verified_checkpoint']);assert json.loads(cp.read_text())['reconstruction_byte_for_byte_verified']
assert not (case/'process.json').exists()
f=fat_class()(case/'disk.img',True)
try:
 old=f.read('WINDOWS/SYSTEM.INI');inf=f.read('R10DCIR.INF');hive=f.read('WINDOWS/SYSTEM.DAT')
 assert b'HKR,DEFAULT,vdd,,"*vdd,*vflatd"' in inf.replace(b'\r',b'')
 new,n=re.subn(rb'(?im)^display=\*vdd(?=\r*$)',b'display=*vdd,*vflatd',old);assert n==1
 f.write('WINDOWS/SYSTEM.INI',new);assert f.read('WINDOWS/SYSTEM.INI')==new and f.read('WINDOWS/SYSTEM.DAT')==hive
finally:f.close()
write(f'windows/{tag}/VFLATD-activation-change.json',{'UTC':now(),'UID':prep['run_id'],'old_INI_sha256':hashlib.sha256(old).hexdigest(),'new_INI_sha256':hashlib.sha256(new).hexdigest(),'Me_INF_sha256':hashlib.sha256(inf).hexdigest(),'line':'display=*vdd,*vflatd','expected_by_Me_test_INF':True,'matches_validated_FE_display_load_list':True,'SYSTEM_DAT_unchanged':True,'Windows_binary_changes':False,'ISO_changes':False,'reference_checkpoint':str(cp)})
prep.update(initial_HDD_sha256=sha(case/'disk.img'),CM_readonly_probe=True);write(f'windows/{tag}/preparation.json',prep);print('Private Me display load list completed, registry and Windows binaries unchanged.',flush=True)
