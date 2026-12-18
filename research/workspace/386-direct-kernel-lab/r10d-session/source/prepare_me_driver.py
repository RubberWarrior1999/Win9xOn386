"""Reuse the closed Me private disk only after its exact checkpoint delta exists."""
from pathlib import Path
import sys,json,hashlib,struct,secrets,shutil,ctypes
from resources import O,P,require,sample
sys.path.insert(0,str(P/'r10b-sign-hybrid-audit/source'));from vm_support import fat_class
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
old=O/'windows/me-A1';case=O/'windows/me-A2';assert not case.exists();checkpoint=json.loads((old/'disk-checkpoint.json').read_text());assert checkpoint['reconstruction_byte_for_byte_verified'];assert sha(old/'disk.img')==checkpoint['target_sha256'];require('reuse-verified-Me-private-disk',20_000_000)
# Verify that no native emulator still holds the image before moving it.
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p
h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle.argtypes=[ctypes.c_void_p];k.CloseHandle(h)
case.mkdir();shutil.copytree(old/'nvr',case/'nvr');shutil.copy2(old/'86box.cfg',case/'86box.cfg');dest=case/'disk.img';assert dest.resolve().is_relative_to(O.resolve());(old/'disk.img').rename(dest)
checkpoint.update(raw_reused_for=str(dest),raw_released=True);(old/'disk-checkpoint.json').write_text(json.dumps(checkpoint,indent=2))
reference=fat_class()(O/'windows/fe-A2/disk.img')
try:inf=reference.read('CIRRUS.INF');assert inf
finally:reference.close()
# Keep the vendor installation/registry/resource sections. All four exact stock
# driver files already exist, so no copy operation or installation media is needed.
lines=[x for x in inf.decode('cp1252').splitlines() if x.strip() and not any(x.strip().lower().startswith(n+'=') for n in ['copyfiles','catalogfile','layoutfile'])];prepared_inf=('\r\n'.join(lines)+'\r\n').encode('cp1252')
raw=bytearray((O/'guest-expanded-driver/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];n=struct.unpack_from('<H',raw,pe+6)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];tab=next(st+40*j for j in range(n) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];uid=secrets.token_bytes(16);assert raw[at+0x3c0:at+0x3e0]==bytes(32);raw[at+0x3c0:at+0x3d0]=uid
f=fat_class()(dest,True)
try:
 f.write('BENCH.EXE',raw);f.write('R10DCIR.INF',prepared_inf);f.write('R10MATRX.BIN',bytes(1600));f.write('R10DEXT.BIN',bytes(3232))
 for filename in ['cirrus.drv','cirrus.dll','cirrus.vxd','supervga.drv']:assert f.read('WINDOWS/SYSTEM/'+filename)
 entry=f.find('BENCH.EXE');chain=f.chain(entry['cluster']);offsets=[f.cluster_at(chain[(at+0x3c0+j)//f.cb])+(at+0x3c0+j)%f.cb for j in range(16)]
finally:f.close()
prep=json.loads((old/'preparation.json').read_text());prep.update(run_id=uid.hex(),run_id_file_offset=at+0x3c0,run_id_image_offsets=offsets,benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(dest),reused_private_checkpoint=str(old/'disk-checkpoint.json'),reused_private_checkpoint_sha256=checkpoint['target_sha256'],configuration_purpose='Native SetupAPI Cirrus installation in private Me, then640x480x8 and the same12phase signed graphics workload.',driver_INF={'path':'C:/R10DCIR.INF','source_sha256':hashlib.sha256(inf).hexdigest(),'private_sha256':hashlib.sha256(prepared_inf).hexdigest(),'copyfiles_removed_because_exact_stock_files_already_installed':True,'new_installation_media':False})
(case/'preparation.json').write_text(json.dumps(prep,indent=2))
s=(O/'source/controls-v2.py').read_text().replace("'me-A1']","'me-A1','me-A2']").replace('for n in range(300):','for n in range(900):')
(O/'source/controls-driver.py').write_text(s);compile(s,'driver-controls','exec');sample('Me-private-disk-reused',True);print('Reused Me disk, freshUID',uid.hex(),'prior checkpoint preserved losslessly',flush=True)
