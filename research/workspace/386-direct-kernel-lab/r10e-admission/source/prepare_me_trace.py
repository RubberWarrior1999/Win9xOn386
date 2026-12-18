"""One bounded working Me image; frozen R10d source and checkpoints stay intact."""
from common import *
from resources import require,sample
import sys,ctypes,msvcrt,shutil,struct,secrets
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
case=O/'windows/me-trace-1';assert not case.exists();src=D/'windows/me-A5';source=src/'disk.img';expected=json.loads((src/'disk-checkpoint.json').read_text())['target_sha256'];assert sha(source)==expected
require('one-private-Me-working-image',source.stat().st_size+20_000_000,large=True);case.mkdir(parents=True);dest=case/'disk.img'
with dest.open('xb') as w:
 ret=ctypes.c_ulong();ctl=ctypes.windll.kernel32.DeviceIoControl;ctl.argtypes=[ctypes.c_void_p,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.POINTER(ctypes.c_ulong),ctypes.c_void_p]
 assert ctl(msvcrt.get_osfhandle(w.fileno()),0x900c4,None,0,None,0,ctypes.byref(ret),None)
 with source.open('rb') as r:
  while data:=r.read(65536):
   if any(data):w.write(data)
   else:w.seek(len(data),1)
  w.truncate(r.tell())
assert sha(dest)==expected
shutil.copytree(src/'nvr',case/'nvr');shutil.copy2(src/'86box.cfg',case/'86box.cfg')
raw=bytearray((O/'guest-me-trace/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];n=struct.unpack_from('<H',raw,pe+6)[0];tab=next(st+40*j for j in range(n) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];uid=secrets.token_bytes(16);assert raw[at+0x3c0:at+0x3e0]==bytes(32);raw[at+0x3c0:at+0x3d0]=uid
f=fat_class()(dest,True)
try:
 f.write('BENCH.EXE',raw);f.write('R10MATRX.BIN',bytes(1600));f.write('R10DEXT.BIN',bytes(3232))
finally:f.close()
prep=json.loads((src/'preparation.json').read_text());prep.update(run_id=uid.hex(),source_snapshot=str(source),source_snapshot_sha256=expected,benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(dest),source_R10d_hash_still_unchanged=sha(source)==expected,purpose='Read-only public API observer around native DIF_INSTALLDEVICE; decision: identify exact resource causing error2.',Windows_binary_optimizations_applied=False,maximum_working_images_for_this_OS=1,why_one_working_image='R10d raw/checkpoint manifests are protected references; this sole sparse working image will be reused through verified deltas for subsequent Me trials.')
write('windows/me-trace-1/preparation.json',prep);sample('Me-trace-prepared',True);print('Prepared one sparse working Me image, UID',uid.hex(),'R10d intact.',flush=True)
