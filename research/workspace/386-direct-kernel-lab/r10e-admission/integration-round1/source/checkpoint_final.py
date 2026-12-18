"""Checkpoint closed current images without copying or releasing either raw file."""
from pathlib import Path
import sys,types,ctypes
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p]
for tag in ['fe-r10e-dx1','me-explorer-3']:
 case=E/'windows'/tag;assert read(f'windows/{tag}/results.json')['native_shutdown_verified']
 image=case/'disk.img';h=k.CreateFileW(str(image),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value,'Image is open by another process';k.CloseHandle(h)
 if (case/'disk-checkpoint.json').exists():
  cp=read(f'windows/{tag}/disk-checkpoint.json');assert sha(image)==cp['target_sha256']and sha(case/'disk-checkpoint.zlibdelta')==cp['pack_sha256']
  continue
 require('final-closed-image-checkpoint-'+tag,8_000_000)
 s=(D/'source/disk_delta.py').read_text().replace('current R10d private checkpoint','current R10e private checkpoint')
 m=types.ModuleType('r10e_final_delta');exec(compile(s,'original-verified-delta-builder','exec'),m.__dict__);m.compact(tag,False)
print('Two closed current raw images retained; complete reconstruction hashes verified.',flush=True)
