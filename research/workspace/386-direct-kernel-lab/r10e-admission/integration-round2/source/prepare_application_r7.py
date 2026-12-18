"""Reuse the clean, exact-checkpointed private pair for one Am386 comparison."""
from pathlib import Path
import sys,ctypes,shutil,os,re
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class
R=E/'integration-round2';require('Me10-Am386-closed-pair-reuse',20_000_000)
build=read('integration-round2/guest-apps-r7/build.json');program=R/'guest-apps-r7/R10EUX.EXE'
uid=bytes.fromhex(build['UID']);assert uid.hex()=='b6c909e32ffb44c78c293b3b318f5d7a'
assert sha(program)==build['exe_sha256'] and program.read_bytes().count(uid)==1
assert read('windows/me-apps-10/results.json')['native_shutdown_verified']
assert read('integration-round2/Me10-final-native-journal.json')['game_exit_code']==0
pairs=[('me-apps-10','me-apps-11'),('fe-appdata-7','fe-appdata-8')]
k=ctypes.windll.kernel32
k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p]
k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
for previous,newtag in pairs:
 old=(E/'windows'/previous).resolve();new=(E/'windows'/newtag).resolve()
 assert old.is_relative_to((E/'windows').resolve()) and new.is_relative_to((E/'windows').resolve()) and not new.exists()
 cp=read(f'windows/{previous}/disk-checkpoint-closed.json')
 assert cp['native_guest_shutdown'] and cp['reconstruction_byte_for_byte_verified']
 assert sha(old/'disk.img')==cp['target_sha256'] and sha(old/'disk-checkpoint.zlibdelta')==cp['pack_sha256']
 assert (old/'disk.img').stat().st_nlink==1
 h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None)
 assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
changes=[]
for previous,newtag in pairs:
 old=E/'windows'/previous;new=E/'windows'/newtag;new.mkdir()
 if newtag.startswith('me-'):
  shutil.copytree(old/'nvr',new/'nvr');shutil.copy2(old/'86box.cfg',new/'86box.cfg')
 (old/'disk.img').rename(new/'disk.img')
 cp=read(f'windows/{previous}/disk-checkpoint.json');cp.update(raw_released=True,raw_reused_for=str(new/'disk.img'),immutable_closed_certificate='disk-checkpoint-closed.json');write(f'windows/{previous}/disk-checkpoint.json',cp)
 prep=read(f'windows/{previous}/preparation.json');f=fat_class()(new/'disk.img',True)
 name='R10EUX.EXE' if newtag.startswith('me-') else 'R10EDATA.ID'
 try:
  before=f.read(name);assert before is not None
  protected={}
  if newtag.startswith('me-'):
   assert hashlib.sha256(before).hexdigest()==prep['benchmark_sha256']
   for module in prep['modules']:
    path='WINDOWS/SYSTEM/'+module;protected[path]=hashlib.sha256(f.read(path)).hexdigest()
    assert protected[path]==prep['modules'][module]['profile_sha256']
   old_journal=f.read('R10A51.BIN');assert hashlib.sha256(old_journal).hexdigest()==read('integration-round2/Me10-final-native-journal.json')['journal_SHA256']
   payload=program.read_bytes()
  else:
   assert before==bytes.fromhex(prep['run_id']);payload=uid
   assert hashlib.sha256(f.read('R10ESC/CHAVES.EXE')).hexdigest()=='bf3a9f361ea506056a189fc3f453bc5a9a9de08a6f1af4c53f57151e6792bee8'
  f.write(name,payload);f.f.flush();os.fsync(f.f.fileno());assert f.read(name)==payload
  for path,digest in protected.items():assert hashlib.sha256(f.read(path)).hexdigest()==digest
 finally:f.close()
 prep.update(run_id=uid.hex(),reused_verified_checkpoint=str(old/'disk-checkpoint-closed.json'),parent_was_not_natively_shutdown=False,native_filesystem_recovery_required=False,private_helper_freshly_compiled=True,initial_HDD_sha256=sha(new/'disk.img'),run_id_file_offset=payload.index(uid),run_id_image_offsets=None,role='One Am386 internal-FPS measurement VM' if newtag.startswith('me-') else 'Existing private data volume only; not an FE boot')
 if newtag.startswith('me-'):
  cfg=(new/'86box.cfg').read_text();assert 'cpu_family = am386dx' in cfg and 'mem_size = 32768' in cfg and 'cpu_speed = 40000000' in cfg
  cfg,n=re.subn(r'^cpu_family\s*=.*$','cpu_family = am386dx',cfg,flags=re.M);assert n==1
  cfg,n=re.subn(r'^hdd_02_fn\s*=.*$',lambda _: 'hdd_02_fn = '+str(E/'windows/fe-appdata-8/disk.img'),cfg,flags=re.M);assert n==1
  (new/'86box.cfg').write_text(cfg)
  prep.update(benchmark_sha256=sha(program),benchmark_host_copy=str(program),secondary_existing_private_image=str(E/'windows/fe-appdata-8/disk.img'),game_data_marker_uid=uid.hex(),expected_CPU_family='Am386DX',comparison_control='me-apps-10',purpose='Measure original Street Chaves internal FPS on Am38640; no Windows/game/ISO changes',actual_DirectSound_playback_not_yet_verified=True,observer_SHA256=sha(R/'emulator-guid-bind/app/86Box-win9x-profiler.exe'))
 write(f'windows/{newtag}/preparation.json',prep)
 changes.append({'case':newtag,'guest_file':name,'before_SHA256':hashlib.sha256(before).hexdigest(),'after_SHA256':hashlib.sha256(payload).hexdigest(),'bytes':len(payload),'Windows_hashes_unchanged':protected})
write('integration-round2/application-r7-preparation.json',{'UTC':now(),'UID':uid.hex(),'changes':changes,'new_full_RAW_images':0,'prior_native_shutdown':True,'prior_game_exit_code':0,'prior_original_close_dialog_retained':False,'CPU_only_hardware_change':'None; same Am386DX40','additional_private_helper_changes':'GetDeviceCaps/foreground/memory/disk telemetry; no game/Windows binary patch','ISO_modified':False,'new_VM_started':False})
sample('Me10-Am386-prepared',True);print('Prepared existing private pair for Am386, fresh compiled UID',uid.hex())
