"""Reuse exactly one closed private disk; preserve every completed state by verified delta."""
from common import *
from resources import require,sample
import sys,types,struct,secrets,shutil,ctypes
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
oldtag,newtag,guest=sys.argv[1:4];assert oldtag.startswith(('me-','fe-')) and newtag.startswith(oldtag[:3]) and guest in ['guest-me-trace','guest-me-durable','guest-cursor','guest-expanded-pixels'];old=(O/'windows'/oldtag).resolve();case=(O/'windows'/newtag).resolve();assert old.is_relative_to((O/'windows').resolve()) and case.is_relative_to((O/'windows').resolve());assert not case.exists() and (old/'results.json').exists()
if not (old/'disk-checkpoint.json').exists():
 s=(D/'source/disk_delta.py').read_text().replace('current R10d private checkpoint','current R10e private checkpoint');m=types.ModuleType('e_private_delta');exec(compile(s,'e-private-delta','exec'),m.__dict__);m.compact(oldtag)
cp=json.loads((old/'disk-checkpoint.json').read_text());assert cp['reconstruction_byte_for_byte_verified'] and sha(old/'disk.img')==cp['target_sha256'];require('reuse-one-working-disk-'+newtag,20_000_000)
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
case.mkdir();shutil.copytree(old/'nvr',case/'nvr');shutil.copy2(old/'86box.cfg',case/'86box.cfg');dest=case/'disk.img';(old/'disk.img').rename(dest);cp.update(raw_reused_for=str(dest),raw_released=True);write(f'windows/{oldtag}/disk-checkpoint.json',cp)
raw=bytearray((O/guest/'BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];n=struct.unpack_from('<H',raw,pe+6)[0];tab=next(st+40*j for j in range(n) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];uid=secrets.token_bytes(16);assert raw[at+0x3c0:at+0x3e0]==bytes(32);raw[at+0x3c0:at+0x3d0]=uid
f=fat_class()(dest,True)
try:f.write('BENCH.EXE',raw)
finally:f.close()
prep=json.loads((old/'preparation.json').read_text());prep.update(run_id=uid.hex(),benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(dest),reused_verified_checkpoint=str(old/'disk-checkpoint.json'),guest_variant=guest)
write(f'windows/{newtag}/preparation.json',prep);sample('working-image-reused-'+newtag,True);print('Reused',oldtag,'to',newtag,'freshUID',uid.hex(),'prior state byte-exact checkpointed.',flush=True)
