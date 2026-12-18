"""Reuse stopped private images only after exact checkpoints; no FAT allocation changes."""
from pathlib import Path
import sys,ctypes,shutil,secrets,os,re
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
require('recover-stopped-private-Me-and-data',30_000_000)
pairs=[('me-apps-5','me-apps-6'),('fe-appdata-2','fe-appdata-3')]
old_uid=bytes.fromhex(read('windows/me-apps-5/preparation.json')['run_id']);uid=secrets.token_bytes(16)
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
for oldtag,newtag in pairs:
 old=E/'windows'/oldtag;new=E/'windows'/newtag;cp=read(f'windows/{oldtag}/disk-checkpoint.json')
 assert not new.exists() and cp['reconstruction_byte_for_byte_verified'] and cp['filesystem_consistency_not_certified']
 assert sha(old/'disk.img')==cp['target_sha256'] and sha(old/'disk-checkpoint.zlibdelta')==cp['pack_sha256']
 assert (old/'disk.img').stat().st_nlink==1
 h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
changes=[]
for oldtag,newtag in pairs:
 old=E/'windows'/oldtag;new=E/'windows'/newtag;new.mkdir();shutil.copytree(old/'nvr',new/'nvr');shutil.copy2(old/'86box.cfg',new/'86box.cfg')
 (old/'disk.img').rename(new/'disk.img');cp=read(f'windows/{oldtag}/disk-checkpoint.json');cp.update(raw_released=True,raw_reused_for=str(new/'disk.img'));write(f'windows/{oldtag}/disk-checkpoint.json',cp)
 prep=read(f'windows/{oldtag}/preparation.json');prep.update(run_id=uid.hex(),reused_verified_checkpoint=str(old/'disk-checkpoint.json'),parent_was_not_natively_shutdown=True,native_filesystem_recovery_required=True)
 name='R10EUX.EXE' if newtag.startswith('me-') else 'R10EDATA.ID'
 f=fat_class()(new/'disk.img',True)
 try:
  content=f.read(name);assert content is not None and content.count(old_uid)==1
  if name.endswith('.EXE'):assert hashlib.sha256(content).hexdigest()==read('integration-round2/guest-apps-r3/build.json')['exe_sha256']
  else:assert content==old_uid
  offset=content.index(old_uid);patched=content[:offset]+uid+content[offset+16:];entry=f.find(name);chain=f.chain(entry['cluster']);metadata=f.read_at(0,f.data)
  # Write only the 16 existing file-data bytes, including a possible cluster split.
  at=0;spans=[]
  while at<16:
   pos=offset+at;within=pos%f.cb;n=min(16-at,f.cb-within);physical=f.cluster_at(chain[pos//f.cb])+within
   f.write_at(physical,uid[at:at+n]);spans.append({'image_offset':physical,'bytes':n});at+=n
  f.f.flush();os.fsync(f.f.fileno());assert f.read(name)==patched and f.read_at(0,f.data)==metadata
  record={'case':newtag,'file':name,'file_offset':offset,'before_sha256':hashlib.sha256(content).hexdigest(),'after_sha256':hashlib.sha256(patched).hexdigest(),'file_bytes':len(content),'spans':spans,'FAT_directory_boot_metadata_unchanged':True,'same_file_length':True}
  changes.append(record)
  if name.endswith('.EXE'):prep['benchmark_sha256']=record['after_sha256']
 finally:f.close()
 prep['initial_HDD_sha256']=sha(new/'disk.img')
 if newtag.startswith('me-'):
  prep.update(secondary_existing_private_image=str(E/'windows/fe-appdata-3/disk.img'),game_data_marker_uid=uid.hex(),purpose='Native recovery of stopped PnP installation; fixed observer and startup watch initialization, original game')
  cfg=(new/'86box.cfg').read_text();cfg,n=re.subn(r'^hdd_02_fn\s*=.*$',lambda _: 'hdd_02_fn = '+str(E/'windows/fe-appdata-3/disk.img'),cfg,flags=re.M);assert n==1;(new/'86box.cfg').write_text(cfg)
 write(f'windows/{newtag}/preparation.json',prep)
write('integration-round2/recovery-application-preparation.json',{'UTC':now(),'UID':uid.hex(),'old_UID':old_uid.hex(),'changes':changes,'native_shutdown_before_recovery':False,'filesystem_consistency_not_certified':True,'no_new_raw_images':True,'no_guest_Windows_or_game_binary_changed':True,'private_helper_only_identity_data_changed':True,'no_FAT_allocation_changes':True,'ISO_written':False})
sample('private-recovery-prepared',True);print('Recovery prepared',uid.hex(),flush=True)
