"""Preserve the completed OS shutdown separately from forced DDHelp app recovery."""
from pathlib import Path
import sys, types, ctypes
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
from resources import require
k = ctypes.windll.kernel32
k.CreateFileW.argtypes = [ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p]
k.CreateFileW.restype = ctypes.c_void_p
k.CloseHandle.argtypes = [ctypes.c_void_p]
shutdown = read('windows/me-apps-7/explicit-native-shutdown.json')
assert shutdown['UID'] == '90988392aad08eb76fcced52ee7b17a3'
assert sha(E/'windows/me-apps-7/final.png') == read('Me-native-shutdown-reference.json')['screenshot_sha256']
for tag in ['me-apps-7', 'fe-appdata-4']:
    case = E/'windows'/tag
    result = read(f'windows/{tag}/results.json')
    assert result['native_shutdown_verified']
    handle = k.CreateFileW(str(case/'disk.img'),0x80000000,0,None,3,0,None)
    assert handle != ctypes.c_void_p(-1).value
    k.CloseHandle(handle)
    assert not(case/'disk-checkpoint.json').exists()
    require('Me7-native-shutdown-checkpoint-'+tag, 40_000_000)
    m = types.ModuleType('r2_me7_delta')
    exec(compile((D/'source/disk_delta.py').read_text(), 'same-byte-verified-64KB-checkpoint', 'exec'), m.__dict__)
    m.compact(tag, False)
    cp = read(f'windows/{tag}/disk-checkpoint.json')
    cp.update(native_guest_shutdown=True, filesystem_consistency_not_certified=True,
              application_graceful_exit=False,
              recovery_note='Windows native shutdown completed after its own End Task dialog closed unresponsive guest DDHelp. Not audio/game success. No host kill or VM reset.',
              recovery_requires_native_filesystem_checks=False)
    write(f'windows/{tag}/disk-checkpoint.json', cp)
print('Me7 and data4 verified byte-exact; OS shutdown yes, DDHelp graceful exit no.')
