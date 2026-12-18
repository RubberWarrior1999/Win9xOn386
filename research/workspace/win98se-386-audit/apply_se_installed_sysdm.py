"""Check or apply the audited SE CPU-name patch to an installed file.

--apply requires an exclusive Windows disk handle: shut down the VM first.
Only the four audited JE operand bytes change; FAT metadata is untouched.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,os,msvcrt,sys,datetime
R=Path(__file__).resolve().parent;H=R.parent
sys.path.insert(0,str(H/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
D=R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img'
original=(R/'cpu-detection/original/sysdm.cpl').read_bytes()
patched=(R/'cpu-detection/patched/SYSDM.CPL').read_bytes()
diff=[i for i,(a,b) in enumerate(zip(original,patched)) if a!=b]
assert len(original)==len(patched)==387072 and diff==[0x21f5,0x21f6,0x25c0,0x25c1]
if args.apply:
 kernel=ctypes.WinDLL('kernel32',use_last_error=True)
 kernel.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];kernel.CreateFileW.restype=ctypes.c_void_p
 handle=kernel.CreateFileW(str(D),0xc0000000,0,None,3,0x80,None)
 if handle==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Exclusive disk access failed. Shut down the SE VM before applying.')
 f=os.fdopen(msvcrt.open_osfhandle(handle,os.O_RDWR|os.O_BINARY),'r+b',buffering=0)
else:f=D.open('rb')
with f:
 data,positions,_=locate(f,('WINDOWS','SYSTEM','SYSDM.CPL'))
 assert data in (original,patched),'Installed SYSDM does not match either audited binary; refusing changes.'
 offsets=[]
 for logical in diff:
  remaining=logical
  for physical,length in positions:
   if remaining<length:offsets.append(physical+remaining);break
   remaining-=length
  else:raise AssertionError('File mapping incomplete')
 changed=False
 if args.apply and data==original:
  backup=R/'reports/se-automatic-v1/installed-sysdm-before-cpu-patch.bin'
  if backup.exists():assert backup.read_bytes()==original
  else:backup.write_bytes(original)
  for logical,physical in zip(diff,offsets):f.seek(physical);f.write(patched[logical:logical+1])
  f.flush();os.fsync(f.fileno())
  after,_,_=locate(f,('WINDOWS','SYSTEM','SYSDM.CPL'));assert after==patched
  data=after;changed=True
 report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'applied_now':changed,'matches_patched_source':data==patched,'installed_sha256':hashlib.sha256(data).hexdigest(),'guest_path':'WINDOWS\\SYSTEM\\SYSDM.CPL','changed_file_offsets':[hex(x) for x in diff],'physical_disk_offsets':offsets,'exclusive_disk_access_required_for_apply':True,'instruction_instances':2,'changed_bytes':4,'desktop_CPU_label_verified':False}
(R/'reports/se-automatic-v1/installed-sysdm-check.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
