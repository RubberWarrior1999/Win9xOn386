"""Keep the timed-out installer as evidence; do not label it a clean shutdown."""
from pathlib import Path
import sys,types,ctypes
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
for tag in ['me-apps-5','fe-appdata-2']:
 case=E/'windows'/tag;result=read(f'windows/{tag}/results.json');assert not result['native_shutdown_verified']
 h=k.CreateFileW(str(case/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
 if not(case/'disk-checkpoint.json').exists():
  require('stopped-installer-evidence-'+tag,30_000_000);m=types.ModuleType('r2_stopped_delta');exec(compile((D/'source/disk_delta.py').read_text(),'same-full-byte-verified-checkpoint','exec'),m.__dict__);m.compact(tag,False)
 cp=read(f'windows/{tag}/disk-checkpoint.json');cp.update(native_guest_shutdown=False,filesystem_consistency_not_certified=True,stop_reason='900emulated-second startup limit before native worker; installer was still progressing through PnP. Not a Windows failure conclusion.',recovery_requires_native_filesystem_checks=True);write(f'windows/{tag}/disk-checkpoint.json',cp)
print('Both stopped states preserved and verified; neither marked clean. No restoration performed.',flush=True)
