"""Reuse an already checkpointed private FE disk as Me's data volume; no clone."""
from pathlib import Path
import sys,ctypes,shutil
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
old=E/'windows/fe-r10e-dx1';dest=E/'windows/fe-appdata-1';assert not dest.exists()
cp=read('windows/fe-r10e-dx1/disk-checkpoint.json');assert cp['reconstruction_byte_for_byte_verified']and sha(old/'disk.img')==cp['target_sha256']and sha(old/'disk-checkpoint.zlibdelta')==cp['pack_sha256']
require('reuse-existing-private-FE-as-application-data',70_000_000)
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
dest.mkdir();shutil.copytree(old/'nvr',dest/'nvr');shutil.copy2(old/'86box.cfg',dest/'86box.cfg');(old/'disk.img').rename(dest/'disk.img')
cp.update(raw_released=True,raw_reused_for=str(dest/'disk.img'));write('windows/fe-r10e-dx1/disk-checkpoint.json',cp)
prep=read('windows/fe-r10e-dx1/preparation.json');prep.update(role='Existing private FE disk attached as data volume D in the single Me app VM; no FE boot or new FE functional certification',prior_checkpoint=str(old/'disk-checkpoint.json'),initial_HDD_sha256=cp['target_sha256'],no_new_disk_image=True);write('windows/fe-appdata-1/preparation.json',prep)
print('Preserved FE-DX1 exact checkpoint; reused its existing raw as Me data disk.',flush=True)
