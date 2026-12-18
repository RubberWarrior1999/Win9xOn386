"""Reuse the certified closed private pair for a corrected setup cohort."""
from pathlib import Path
import sys,json,hashlib,os,datetime,shutil,re
S=Path(__file__).resolve().parents[1];E=S.parent;P=E.parent
sys.path[:0]=[str(S/'source'),str(E/'source'),str(P/'r10b-sign-hybrid-audit/source')]
from session_prepare import exclusive_closed
from resources import require,sample
from vm_support import fat_class
from fat16_integrity import audit
from graphics_template_inventory import pefile
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def prepare(owned,guard):
 assert not owned.f.closed;guard.assert_host_vm_available();require('Me12-R3-setup-reuse',30_000_000)
 root=(E/'windows').resolve();pairs=[('me-system-12','me-system-12b'),('fe-system-data-9','fe-system-data-9b')];checks=[]
 for old,new in pairs:
  a=(root/old).resolve();b=(root/new).resolve();assert a.is_relative_to(root) and b.is_relative_to(root) and not b.exists()
  c=json.loads((a/'disk-checkpoint-closed.json').read_text());assert c['native_guest_shutdown'] and c['reconstruction_byte_for_byte_verified']
  exclusive_closed(a/'disk.img');assert sha(a/'disk.img')==c['target_sha256'] and sha(a/'disk-checkpoint.zlibdelta')==c['pack_sha256']
  checks.append(dict(old=str(a),new=str(b),certificate=str(a/'disk-checkpoint-closed.json'),certificate_SHA256=sha(a/'disk-checkpoint-closed.json'),
                     target_SHA256=c['target_sha256'],base=c['base_path'],base_SHA256=c['base_sha256']))
 build=json.loads((S/'guest-system-r3/build.json').read_text());exe=S/'guest-system-r3/R10EUX.EXE';assert sha(exe)==build['exe_SHA256']
 payload={name:P/'r6/media/full-extraction/me/after'/folder/name for name,folder in [('calc.exe','WIN_16'),('mspaint.exe','WIN_17')]}
 f=fat_class()(root/'me-system-12/disk.img');dependencies={}
 try:
  for name,path in payload.items():
   pe=pefile.PE(str(path));deps=[d.dll.decode().upper() for d in pe.DIRECTORY_ENTRY_IMPORT];pe.close()
   for dep in deps:
    raw=f.read('WINDOWS/SYSTEM/'+dep);assert raw is not None,('Missing accessory dependency; no mutation yet',name,dep)
    dependencies[dep]=hashlib.sha256(raw).hexdigest()
 finally:f.close()
 for row in checks:
  a=Path(row['old']);b=Path(row['new']);b.mkdir()
  if a.name=='me-system-12':
   shutil.copytree(a/'nvr',b/'nvr');shutil.copy2(a/'86box.cfg',b/'86box.cfg')
  (a/'disk.img').rename(b/'disk.img')
 case=root/'me-system-12b';data=root/'fe-system-data-9b';parent=json.loads((root/'me-system-12/preparation.json').read_text())
 f=fat_class()(case/'disk.img',True)
 try:
  for name,digest in parent['Windows_module_hashes_preserved'].items():assert hashlib.sha256(f.read('WINDOWS/SYSTEM/'+name)).hexdigest()==digest
  f.write('R10EUX.EXE',exe.read_bytes())
  for name,path in payload.items():
   assert f.read(name.upper()) is None;f.write(name.upper(),path.read_bytes());assert hashlib.sha256(f.read(name.upper())).hexdigest()==sha(path)
  f.f.flush();os.fsync(f.f.fileno())
  assert f.read('R10BOOT.ID')!=bytes.fromhex(build['UID'])
  for name,digest in parent['Windows_module_hashes_preserved'].items():assert hashlib.sha256(f.read('WINDOWS/SYSTEM/'+name)).hexdigest()==digest
  for name,digest in parent['startup_file_hashes_preserved'].items():assert hashlib.sha256(f.read(name)).hexdigest()==digest
 finally:f.close()
 with (case/'disk.img').open('rb') as f:fat=audit(f,(case/'disk.img').stat().st_size)
 assert fat['structural_checks_passed']
 cfg=(case/'86box.cfg').read_text()
 for key,path in [('hdd_01_fn',case/'disk.img'),('hdd_02_fn',data/'disk.img')]:
  cfg,n=re.subn(r'^'+key+r'\s*=.*$',lambda m:key+' = '+str(path),cfg,flags=re.M);assert n==1
 (case/'86box.cfg').write_text(cfg)
 prep=dict(parent,UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),UID=build['UID'],benchmark_sha256=build['exe_SHA256'],benchmark_host_copy=str(exe),
  parent_private_certificate=checks[0]['certificate'],initial_HDD_SHA256=sha(case/'disk.img'),secondary_existing_private_image=str(data/'disk.img'),
  changes=['R10EUX.EXE replaced with R3','CALC.EXE and MSPAINT.EXE added at root from retained patched medium extraction'],
  accessory_files={n:dict(source=str(p),SHA256=sha(p),bytes=p.stat().st_size) for n,p in payload.items()},
  accessory_dependencies=dependencies,new_full_RAW_images=0,Windows_optimization_installed=False,ISO_modified=False,FAT_after_helper_replacement=fat,
  private_pair_reuse=checks)
 (case/'preparation.json').write_text(json.dumps(prep,indent=2))
 d=json.loads((root/'fe-system-data-9/preparation.json').read_text());d.update(UTC=prep['UTC'],UID=build['UID'],parent_private_certificate=checks[1]['certificate'])
 (data/'preparation.json').write_text(json.dumps(d,indent=2))
 (S/'Me12-R3-private-pair-reuse.json').open('x').write(json.dumps(dict(UTC=prep['UTC'],pairs=checks,ISO_modified=False,new_full_RAW_images=0),indent=2))
 sample('Me12-R3-private-pair-reused',scan=True);return case,prep
