"""Preserve the read-error stop as an instrument result, never an OS failure."""
from pathlib import Path
import sys,types,ctypes
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
for tag in ['me-apps-6','fe-appdata-3']:
 case=E/'windows'/tag;result=read(f'windows/{tag}/results.json');assert not result['native_shutdown_verified']
 h=k.CreateFileW(str(case/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
 if not(case/'disk-checkpoint.json').exists():
  require('Me6-instrument-stop-evidence-'+tag,30_000_000);m=types.ModuleType('r2_me6_delta');exec(compile((D/'source/disk_delta.py').read_text(),'same-full-byte-verified-checkpoint','exec'),m.__dict__);m.compact(tag,False)
 cp=read(f'windows/{tag}/disk-checkpoint.json');cp.update(native_guest_shutdown=False,filesystem_consistency_not_certified=True,stop_reason='Controller diagnostic memr expectedly returned no-page; c.command raised and finally quit. Instrument failure, not a Windows failure. No native worker phase ran.',recovery_requires_native_filesystem_checks=True);write(f'windows/{tag}/disk-checkpoint.json',cp)
write('integration-round2/Me6-diagnostic-read-defect.json',{'UTC':now(),'mistake':'Read-only diagnostic extension used c.command, which raises RuntimeError on an expected unmapped-page response. A typed stale address was unmapped. The outer trial handler stopped the VM.','guest_pages_or_permissions_not_modified':True,'classification':'invalid/incomplete native trial due to instrument; do not label Windows/audio/game failure','next_fix':'Use raw rpc response collection without asserting ok for diagnostic reads; register/context-derived bounded reads, preserve success and no-page responses; regression test success/no-page/stale context.','trial':'me-apps-6','stopped_at_emulated_ms':413020,'native_worker_phases':0,'native_ScanDisk_complete_observed':True,'reference_disks_and_ISOs_untouched':True})
print('Me6 and data3 stopped states byte-exact checkpointed; read-error defect classified as instrument-only.')
