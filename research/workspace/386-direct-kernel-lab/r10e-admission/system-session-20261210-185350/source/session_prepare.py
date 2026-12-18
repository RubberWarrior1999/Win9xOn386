"""Reuse the closed private pair under the real shared guard, never a full copy.
Import is side-effect free. Me11 certificates/deltas and master disks are kept.
"""
from pathlib import Path
import sys,json,hashlib,ctypes,os,re,shutil,datetime
S=Path(__file__).resolve().parents[1];N=Path('C:\\Users\\user\\Downloads\\386-direct-kernel-lab\\r10e-admission\\system-night-20261210');E=N.parent;P=E.parent
sys.path[:0]=[str(E/'source'),str(P/'r10b-sign-hybrid-audit/source'),str(N/'source')]
from resources import require,sample
from vm_support import fat_class
from fat16_integrity import audit
def sha(p):
 with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write(path,r):
 tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(json.dumps(r,indent=2),encoding='utf-8');os.replace(tmp,path)
def exclusive_closed(path):
 k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p]
 k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
 h=k.CreateFileW(str(path),0x80000000,0,None,3,0,None)
 assert h!=ctypes.c_void_p(-1).value,('private disk in use',str(path));k.CloseHandle(h)

def prepare(owned_guard,guard_module):
 assert not owned_guard.f.closed
 assert owned_guard.path.resolve()==Path(r'C:\Users\user\Downloads\Windows31-RealMode\vm\.active.lock').resolve()
 guard_module.assert_host_vm_available()
 require('Me12-no-copy-private-pair-reuse',400_000_000)
 build=json.loads((N/'guest-system-r2/build.json').read_text());program=N/'guest-system-r2/R10EUX.EXE'
 assert sha(program)==build['exe_SHA256'] and program.read_bytes().count(bytes.fromhex(build['UID']))==1
 assert json.loads((N/'system-runtime-binding-r2-qualification.json').read_text())['normal_targets']==16
 fatbaseline=json.loads((N/'closed-private-FAT-baseline.json').read_text())
 assert all(r['structural_checks_passed'] for r in fatbaseline['volumes'])
 pairs=[('me-apps-11','me-system-12'),('fe-appdata-8','fe-system-data-9')]
 root=(E/'windows').resolve();checks=[]
 for oldtag,newtag in pairs:
  old=(root/oldtag).resolve();new=(root/newtag).resolve()
  assert old.is_relative_to(root) and new.is_relative_to(root) and old!=root and new!=root
  assert old.is_dir() and not new.exists() and (old/'disk.img').stat().st_nlink==1
  cp=json.loads((old/'disk-checkpoint-closed.json').read_text())
  assert cp['native_guest_shutdown'] and cp['reconstruction_byte_for_byte_verified']
  assert sha(old/'disk.img')==cp['target_sha256'] and sha(old/'disk-checkpoint.zlibdelta')==cp['pack_sha256']
  assert sha(cp['base_path'])==cp['base_sha256'];exclusive_closed(old/'disk.img')
  checks.append({'old':str(old),'new':str(new),'target_SHA256':cp['target_sha256'],
    'immutable_certificate':str(old/'disk-checkpoint-closed.json'),
    'certificate_SHA256':sha(old/'disk-checkpoint-closed.json'),'delta_SHA256':cp['pack_sha256'],
    'frozen_base_path':cp['base_path'],'frozen_base_SHA256':cp['base_sha256'],
    'reference_remains_byte_exactly_reconstructible':True})
 status={'UTC':now(),'UID':build['UID'],'status':'verified_before_private_raw_reuse','pairs':checks,
  'new_full_RAW_images':0,'protected_certificates_or_deltas_modified':False,'VM_started':False}
 write(S/'Me12-preparation-progress-state.json',status)
 for row in checks:
  old=Path(row['old']);new=Path(row['new']);new.mkdir()
  if old.name=='me-apps-11':shutil.copytree(old/'nvr',new/'nvr');shutil.copy2(old/'86box.cfg',new/'86box.cfg')
  (old/'disk.img').rename(new/'disk.img')
  row['raw_moved_without_copy']=True;status.update(UTC=now(),status='private_raw_reused_no_VM');write(S/'Me12-preparation-progress-state.json',status)
 case=root/'me-system-12';data=root/'fe-system-data-9'
 previous=json.loads((root/'me-apps-11/preparation.json').read_text());f=fat_class()(case/'disk.img',True)
 protected={};before={}
 try:
  helper=f.read('R10EUX.EXE');assert hashlib.sha256(helper).hexdigest()==previous['benchmark_sha256']
  for name in ['KERNEL32.DLL','KRNL386.EXE','USER32.DLL','GDI32.DLL','GDI.EXE','DIBENG.DLL','VMM32.VXD','CIRRUS.DRV','CIRRUS.DLL','CIRRUS.VXD']:
   b=f.read('WINDOWS/SYSTEM/'+name)
   if b is not None:protected[name]=hashlib.sha256(b).hexdigest()
  for name in ['WINDOWS/WIN.INI','WINDOWS/SYSTEM.INI','AUTOEXEC.BAT','MSDOS.SYS']:
   b=f.read(name)
   if b is not None:before[name]=hashlib.sha256(b).hexdigest()
  ini=f.read('WINDOWS/WIN.INI').decode('cp1252');assert re.search(r'^run=C:\\R10EUX\.EXE\s*$',ini,re.M)
  assert hashlib.sha256(f.read('WINDOWS/SYSTEM/KERNEL32.DLL')).hexdigest()==json.loads((N/'Me11-KERNEL32-live-byte-contract.json').read_text())['source_module_SHA256']
  assert f.read('R10BOOT.ID')!=bytes.fromhex(build['UID'])
  f.write('R10EUX.EXE',program.read_bytes());f.f.flush();os.fsync(f.f.fileno())
  assert hashlib.sha256(f.read('R10EUX.EXE')).hexdigest()==build['exe_SHA256']
  for name,digest in protected.items():assert hashlib.sha256(f.read('WINDOWS/SYSTEM/'+name)).hexdigest()==digest
  for name,digest in before.items():assert hashlib.sha256(f.read(name)).hexdigest()==digest
 finally:f.close()
 with (case/'disk.img').open('rb') as stream:post=audit(stream,(case/'disk.img').stat().st_size)
 assert post['structural_checks_passed']
 cfg=(case/'86box.cfg').read_text();assert 'cpu_family = am386dx' in cfg and 'mem_size = 32768' in cfg and 'cpu_speed = 40000000' in cfg
 cfg,n=re.subn(r'^hdd_02_fn\s*=.*$',lambda m:'hdd_02_fn = '+str(data/'disk.img'),cfg,flags=re.M);assert n==1
 (case/'86box.cfg').write_text(cfg)
 prep={'UTC':now(),'UID':build['UID'],'system':'me','purpose':'Non-game native system baseline; no new Windows optimization installed',
  'benchmark_sha256':build['exe_SHA256'],'benchmark_host_copy':str(program),
  'preserved_parent_certificate':checks[0]['immutable_certificate'],'parent_certificate_SHA256':checks[0]['certificate_SHA256'],
  'source_snapshot':checks[0]['frozen_base_path'],'source_snapshot_sha256':checks[0]['frozen_base_SHA256'],
  'initial_HDD_SHA256':sha(case/'disk.img'),'secondary_existing_private_image':str(data/'disk.img'),
  'Windows_module_hashes_preserved':protected,'startup_file_hashes_preserved':before,
  'only_guest_file_replaced':'R10EUX.EXE','previous_helper_SHA256':previous['benchmark_sha256'],
  'game_autolaunch_removed_by_replacing_private_helper_before_boot':True,
  'CPU':'Am386DX40 +387,32MiB,CirrusGD5422 ISA8bit','ISO_modified':False,'new_full_RAW_images':0,
  'private_pair_reuse':checks,'FAT_after_helper_replacement':post,'VM_started':False}
 write(case/'preparation.json',prep)
 write(data/'preparation.json',{'UTC':now(),'UID':build['UID'],'role':'existing data volume; no FE OS validation',
  'initial_HDD_SHA256':sha(data/'disk.img'),'preserved_parent_certificate':checks[1]['immutable_certificate'],
  'source_snapshot':checks[1]['frozen_base_path'],'source_snapshot_sha256':checks[1]['frozen_base_SHA256'],
  'existing_files_replaced':False,'new_full_RAW_images':0})
 status.update(UTC=now(),status='prepared_and_verified_no_VM',Windows_module_hashes_preserved=protected)
 write(S/'Me12-preparation-progress-state.json',status)
 write(S/'Me12-private-pair-reuse.json',status)
 sample('Me12-private-pair-reused-prepared',scan=True)
 return case,prep
