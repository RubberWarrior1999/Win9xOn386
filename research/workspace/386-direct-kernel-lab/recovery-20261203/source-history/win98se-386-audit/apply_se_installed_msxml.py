"""Check or apply the candidate SE MSXML patch, only on a stopped disk.

No guest disk writes without --apply, an exclusive Windows file handle,
an exact audited source match and a complete backup of the original DLL.
This patch has passed ABI tests; actual Windows DLL registration is pending.
"""
from pathlib import Path
import argparse,sys,ctypes,os,msvcrt,hashlib,json,datetime
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
args=argparse.ArgumentParser();args.add_argument('--apply',action='store_true');args=args.parse_args()
D=R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img'
old=(O/'MSXML.DLL').read_bytes();new=(O/'runtime-patch/MSXML-386.DLL').read_bytes()
assert len(old)==len(new)==512000
assert hashlib.sha256(old).hexdigest()=='8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07'
assert hashlib.sha256(new).hexdigest()=='9e39d045fc35ba68d7225386f828fb5baaa3ced8d4da59bac7161b9dbc780c8e'
if args.apply:
 k=ctypes.WinDLL('kernel32',use_last_error=True)
 k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
 h=k.CreateFileW(str(D),0xc0000000,0,None,3,0x80,None)
 if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Close the SE emulator before applying; exclusive disk access failed')
 f=os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0)
else:f=D.open('rb')
with f:
 actual,positions,allocated=locate(f,('WINDOWS','SYSTEM','MSXML.DLL'));assert actual in (old,new),'Unknown installed DLL; refusing changes'
 changed=False
 if args.apply and actual==old:
  backup=O/'installed-msxml-before-patch.bin'
  if backup.exists():assert backup.read_bytes()==old
  else:backup.write_bytes(old)
  payload=new+allocated[len(new):];cursor=0
  for physical,n in positions:f.seek(physical);f.write(payload[cursor:cursor+n]);cursor+=n
  f.flush();os.fsync(f.fileno());actual=locate(f,('WINDOWS','SYSTEM','MSXML.DLL'))[0];assert actual==new;changed=True
 report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'applied_now':changed,'installed_matches_candidate':actual==new,'installed_sha256':hashlib.sha256(actual).hexdigest(),'exclusive_disk_access_required_for_apply':True,'guest_registration_success_verified':False,'original_error_cause_captured':False}
(O/'installed-patch-check.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
