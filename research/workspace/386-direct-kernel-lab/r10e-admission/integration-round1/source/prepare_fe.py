"""Checkpoint/reuse one FE image. No candidate install in baseline cases."""
from pathlib import Path
import sys,types,struct,secrets,shutil,ctypes
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
I=E/'integration-round1';sys.path.insert(0,str(B/'source'));from vm_support import fat_class
oldtag,newtag=sys.argv[1:3];assert oldtag.startswith('fe-') and newtag.startswith('fe-r10e-')
old=(E/'windows'/oldtag).resolve();case=(E/'windows'/newtag).resolve();assert old.is_relative_to(E/'windows') and case.is_relative_to(E/'windows') and not case.exists() and (old/'results.json').exists()
require('R10e-FE-reuse-before-A-baseline',20_000_000)
if not(old/'disk-checkpoint.json').exists():
 s=(D/'source/disk_delta.py').read_text().replace('current R10d private checkpoint','current R10e private checkpoint');m=types.ModuleType('e_delta');exec(compile(s,'e_delta','exec'),m.__dict__);m.compact(oldtag)
cp=read(f'windows/{oldtag}/disk-checkpoint.json');assert cp['reconstruction_byte_for_byte_verified'] and sha(old/'disk.img')==cp['target_sha256']
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
raw=bytearray((I/'guest-expanded-pixels/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];tab=next(st+40*j for j in range(struct.unpack_from('<H',raw,pe+6)[0]) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];uid=secrets.token_bytes(16);assert raw[at+0x3c0:at+0x3e0]==bytes(32);raw[at+0x3c0:at+0x3d0]=uid
case.mkdir();shutil.copytree(old/'nvr',case/'nvr');shutil.copy2(old/'86box.cfg',case/'86box.cfg');dest=case/'disk.img';(old/'disk.img').rename(dest);cp.update(raw_reused_for=str(dest),raw_released=True);write(f'windows/{oldtag}/disk-checkpoint.json',cp)
f=fat_class()(dest,True)
try:
 dib=f.read('WINDOWS/SYSTEM/DIBENG.DLL');assert hashlib.sha256(dib).hexdigest()=='b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd'
 f.write('BENCH.EXE',raw)
finally:f.close()
prep=read(f'windows/{oldtag}/preparation.json');prep.update(run_id=uid.hex(),benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(dest),reused_verified_checkpoint=str(old/'disk-checkpoint.json'),guest_variant='integration-round1/guest-expanded-pixels',Windows_binary_optimizations_applied=False,purpose='Original-DIBENG A baseline: all12graphics+216cursor moves, bounded window/function model cost, native shutdown')
write(f'windows/{newtag}/preparation.json',prep);sample('R10e-FE-private-reused',True);print(newtag,uid.hex(),flush=True)
