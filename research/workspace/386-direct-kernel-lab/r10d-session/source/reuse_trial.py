"""Reuse a closed private disk after its complete byte-exact delta is verified."""
from pathlib import Path
import sys,json,hashlib,struct,secrets,shutil,ctypes
from resources import O,P,require,sample
sys.path.insert(0,str(P/'r10b-sign-hybrid-audit/source'));from vm_support import fat_class
oldtag,newtag,guest=sys.argv[1:4];assert (oldtag,newtag,guest) in [('fe-A2','fe-A3','guest-expanded-pixels'),('me-A2','me-A3','guest-registry'),('me-A3','me-A4','guest-registry-key'),('me-A4','me-A5','guest-class-retry')]
old=O/'windows'/oldtag;case=O/'windows'/newtag;assert not case.exists();checkpoint=json.loads((old/'disk-checkpoint.json').read_text());assert checkpoint['reconstruction_byte_for_byte_verified']
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(old/'disk.img')==checkpoint['target_sha256'];require('reuse-closed-private-disk-'+newtag,20_000_000)
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle.argtypes=[ctypes.c_void_p];k.CloseHandle(h)
case.mkdir();shutil.copytree(old/'nvr',case/'nvr');shutil.copy2(old/'86box.cfg',case/'86box.cfg');dest=case/'disk.img';assert dest.resolve().is_relative_to(O.resolve());(old/'disk.img').rename(dest);checkpoint.update(raw_reused_for=str(dest),raw_released=True);(old/'disk-checkpoint.json').write_text(json.dumps(checkpoint,indent=2))
raw=bytearray((O/guest/'BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];n=struct.unpack_from('<H',raw,pe+6)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];tab=next(st+40*j for j in range(n) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];uid=secrets.token_bytes(16);assert raw[at+0x3c0:at+0x3e0]==bytes(32);raw[at+0x3c0:at+0x3d0]=uid
f=fat_class()(dest,True)
try:
 f.write('BENCH.EXE',raw);f.write('R10MATRX.BIN',bytes(1600));f.write('R10DEXT.BIN',bytes(3584 if 'pixels' in guest else 3232));entry=f.find('BENCH.EXE');chain=f.chain(entry['cluster']);offsets=[f.cluster_at(chain[(at+0x3c0+j)//f.cb])+(at+0x3c0+j)%f.cb for j in range(16)]
finally:f.close()
prep=json.loads((old/'preparation.json').read_text());prep.update(run_id=uid.hex(),run_id_file_offset=at+0x3c0,run_id_image_offsets=offsets,benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(dest),reused_private_checkpoint=str(old/'disk-checkpoint.json'),reused_private_checkpoint_sha256=checkpoint['target_sha256'],guest_variant=guest,Windows_binary_optimizations_applied=False)
(case/'preparation.json').write_text(json.dumps(prep,indent=2))
s=(O/'source/controls-driver.py').read_text().replace("'me-A1','me-A2']","'me-A1','me-A2','fe-A3','me-A3']").replace('emulator-v2/','emulator-v3/')
controller=O/'source/controls-lifetime.py'
if not controller.exists():controller.write_text(s)
compile(controller.read_text(),'lifetime-controls','exec');sample('private-disk-reused-'+newtag,True);print('Reused',newtag,'with fresh UID',uid.hex(),'prior disk preserved losslessly',flush=True)
