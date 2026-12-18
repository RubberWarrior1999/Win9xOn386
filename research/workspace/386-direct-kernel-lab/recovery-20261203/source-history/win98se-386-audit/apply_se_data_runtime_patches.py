"""Apply the complete checked same-size data runtime set on a stopped disk."""
from pathlib import Path
import sys,ctypes,os,msvcrt,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-complete-audit';V=R/'vm70/Windows 98 SE - 386 - automatic detection';D=V/'disk.img'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
assert sys.argv[1:]==['--apply'];backup=V/'disk-before-msxml-java-repair.img';assert backup.exists(),'Run the startup installer with full disk backup first'
manifest=json.loads((O/'runtime-patch-manifest.json').read_text());assert len(manifest)==7 and sum(r['semantic_cases']for r in manifest)==22528
payloads=[]
for r in manifest:
 row=next(x for x in json.loads((O/'inventory.json').read_text())['files']if x['file']==r['file'])
 old=Path(row['source_snapshot']).read_bytes();new=Path(r['patched_file']).read_bytes()
 assert len(old)==len(new)and hashlib.sha256(old).hexdigest()==r['source_sha256']and hashlib.sha256(new).hexdigest()==r['patched_sha256'];payloads.append((r,old,new))
k=ctypes.WinDLL('kernel32',use_last_error=True);k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(D),0xc0000000,0,None,3,0x80,None)
if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Close the original SE emulator before applying')
results=[]
with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0)as f:
 checked=[]
 for r,old,new in payloads:
  actual,pos,allocated=locate(f,tuple(r['file'].split('/')));assert actual in [old,new],r['file'];checked.append((r,actual,new,pos,allocated))
 for r,actual,new,pos,allocated in checked:
  cursor=0;payload=new+allocated[len(new):]
  for at,n in pos:f.seek(at);f.write(payload[cursor:cursor+n]);cursor+=n
 f.flush();os.fsync(f.fileno())
 for r,actual,new,pos,allocated in checked:
  assert locate(f,tuple(r['file'].split('/')))[0]==new
  results.append({'file':r['file'],'installed_sha256':hashlib.sha256(new).hexdigest(),'readback_verified':True,'changed_now':actual!=new})
(O/'original-data-patches-applied.json').write_text(json.dumps({'full_disk_backup':str(backup),'exclusive_access':True,'files':results,'original_guest_registration_verified':False},indent=2));print(json.dumps(results,indent=2))
