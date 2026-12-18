"""Install the diagnostic-only shell in the stopped, disposable trial disk.

The actual installation remains paused and untouched. Windows runs the small
386-only probe directly, without any synthetic guest keyboard input.
"""
from pathlib import Path
import sys,struct,ctypes,os,msvcrt,json,hashlib,re
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error';T=O/'trial-vm';D=T/'disk.img'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
from fat_file import locate
from fat_image import FATImage
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(D),0xc0000000,0,None,3,0x80,None)
if h==ctypes.c_void_p(-1).value:raise OSError(ctypes.get_last_error(),'Trial disk must be stopped and exclusively available')
with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'r+b',buffering=0) as f:
 disk=f.read();start=struct.unpack_from('<I',disk,454)[0]*512
 ini,positions,_=locate(f,('WINDOWS','SYSTEM.INI'))
 old=b'shell=Explorer.exe';at=ini.lower().find(old.lower());assert at>=0
 new=ini[:at]+b'shell=C:\\PROBE.EXE'+ini[at+len(old):];assert len(new)==len(ini)
 (O/'registration-probe/SYSTEM-before.INI').write_bytes(ini)
 fat=FATImage(disk[start:]);exe=(O/'registration-probe/REGFIX.EXE').read_bytes();assert 'PROBE.EXE' not in dict(fat.files());fat.write('PROBE.EXE',exe)
 # Map by chain order: FAT chains can be fragmented.
 cursor=0
 for physical,n in positions:
  count=min(n,len(new)-cursor)
  if count>0:fat.d[physical-start:physical-start+count]=new[cursor:cursor+count]
  cursor+=count
 f.seek(start);f.write(fat.d);f.flush();os.fsync(f.fileno())
 assert locate(f,('PROBE.EXE',))[0]==exe
 assert locate(f,('WINDOWS','SYSTEM.INI'))[0]==new
report={'scope':'Disposable SE clone only','temporary_shell':'C:\\PROBE.EXE','probe_sha256':hashlib.sha256(exe).hexdigest(),'original_installation_unchanged':True,'verified_readback':True}
(O/'registration-probe/trial-probe-installed.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
