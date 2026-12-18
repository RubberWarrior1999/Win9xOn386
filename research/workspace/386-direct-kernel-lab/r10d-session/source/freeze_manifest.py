"""Hash current-session artifacts in place; never duplicates media into an archive."""
from resources import O,require
from pathlib import Path
import json,hashlib,re,datetime,ctypes
require('freeze-current-session-manifest',2_000_000)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
raw=sorted((O/'windows').glob('*/disk.img'));assert {p.parent.name for p in raw}=={'fe-A3','me-A5'}
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];locks=[]
for p in raw:
 h=k.CreateFileW(str(p),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value,'Private disk still in use: '+str(p);k.CloseHandle(h);expected=json.loads((p.parent/'disk-checkpoint.json').read_text())['target_sha256'];actual=sha(p);assert actual==expected;locks.append({'path':str(p.relative_to(O)),'exclusive_open_succeeded':True,'matches_closed_checkpoint':True,'sha256':actual})
for name in ['REPORT-ES.md','REPORT-EN.md','README.md','REPRODUCTION.md']:
 for link in re.findall(r'\]\(<([^>]+)>\)',(O/name).read_text(encoding='utf-8')):assert Path(link).exists(),(name,link)
compiled=0
for p in (O/'source').glob('*.py'):compile(p.read_text(encoding='utf-8'),str(p),'exec');compiled+=1
excluded={'bundle-manifest.json','bundle-verification.json','resource-samples.jsonl','storage-summary.json'};rows=[]
for p in sorted(O.rglob('*')):
 if not p.is_file() or p.name in excluded or '__pycache__' in p.parts or p.suffix=='.tmp':continue
 before=p.stat();h=sha(p);after=p.stat();assert (before.st_size,before.st_mtime_ns)==(after.st_size,after.st_mtime_ns)
 rows.append({'path':p.relative_to(O).as_posix(),'bytes':before.st_size,'sha256':h})
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root':str(O),'files':rows,'source_syntax_checked':compiled,'private_disk_exclusive_controls':locks,'local_document_links_exist':True,'excluded_mutable_or_self_referential_metadata':sorted(excluded),'all_media_hashed_in_place_no_archive_copy':True,'reverification':'python -B -X utf8 source/verify_bundle.py'}
(O/'bundle-manifest.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print('Manifest:',len(rows),'files;',compiled,'source files compiled;2closed private disks verified.',flush=True)
