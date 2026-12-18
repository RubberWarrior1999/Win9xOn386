"""Create a separate, hash-verified trial from a paused SE disk, then patch it.

The original VM and source disk are never written. FAT geometry and metadata
are unchanged; only the already-validated, same-size MSXML file is replaced.
"""
from pathlib import Path
import sys,shutil,hashlib,json,uuid,os
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
S=R/'vm70/Windows 98 SE - 386 - automatic detection';T=O/'trial-vm'
assert not T.exists(),'Trial already exists; refusing overwrite'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
T.mkdir();shutil.copy2(S/'disk.img',T/'disk.img');shutil.copytree(S/'nvr',T/'nvr');shutil.copy2(S/'boot.img',T/'boot.img')
def sha(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
source_hash=sha(S/'disk.img');assert sha(T/'disk.img')==source_hash,'Paused source changed or clone incomplete'
old=(O/'MSXML.DLL').read_bytes();new=(O/'runtime-patch/MSXML-386.DLL').read_bytes();assert len(old)==len(new)==512000
with (T/'disk.img').open('r+b') as f:
 actual,positions,allocated=locate(f,('WINDOWS','SYSTEM','MSXML.DLL'));assert actual==old
 payload=new+allocated[len(new):];cursor=0
 for physical,n in positions:f.seek(physical);f.write(payload[cursor:cursor+n]);cursor+=n
 f.flush();os.fsync(f.fileno());assert locate(f,('WINDOWS','SYSTEM','MSXML.DLL'))[0]==new
cfg=(S/'86box.cfg').read_text()
import re
cfg=re.sub(r'^uuid = .*$',f'uuid = {uuid.uuid4()}',cfg,flags=re.M)
cfg=cfg.replace('kbd_req_capture = 1','kbd_req_capture = 0')
(T/'86box.cfg').write_text(cfg)
assert sha(S/'disk.img')==source_hash
report={'source_disk':str(S/'disk.img'),'trial_disk':str(T/'disk.img'),'source_paused_snapshot_sha256':source_hash,'original_disk_unchanged':True,'trial_MSXML_sha256':hashlib.sha256(new).hexdigest(),'same_size_replacement':True,'guest_validation_complete':False}
(O/'trial-preparation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
