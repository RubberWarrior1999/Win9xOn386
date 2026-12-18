"""Preserve closed trace1 as a verified delta, then reuse its sole working image."""
from common import *
import sys,types,struct,secrets,shutil,ctypes
from resources import require,sample
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
old=O/'windows/me-trace-1';case=O/'windows/me-trace-2';assert not case.exists()
s=(D/'source/disk_delta.py').read_text();m=types.ModuleType('e_delta');exec(compile(s,'R10e-private-delta','exec'),m.__dict__);m.compact('me-trace-1')
write('windows/me-trace-1/classification.json',{'classification':'invalid_dependency_trace_instrument_disabled','API_rows':0,'OS_failure_claim':False,'cause':'The shared w9f master tracing switch was not enabled, so ea_pre was not called.','repeat_information':'Positive own-process API control plus master switch enabled; new fresh UID; no new full working disk.'})
cp=json.loads((old/'disk-checkpoint.json').read_text());assert cp['reconstruction_byte_for_byte_verified'];assert sha(old/'disk.img')==cp['target_sha256'];require('reuse-private-Me-trace-image',20_000_000)
k=ctypes.windll.kernel32;k.CreateFileW.argtypes=[ctypes.c_wchar_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_void_p];k.CreateFileW.restype=ctypes.c_void_p;k.CloseHandle.argtypes=[ctypes.c_void_p];h=k.CreateFileW(str(old/'disk.img'),0x80000000,0,None,3,0,None);assert h!=ctypes.c_void_p(-1).value;k.CloseHandle(h)
case.mkdir();shutil.copytree(old/'nvr',case/'nvr');shutil.copy2(old/'86box.cfg',case/'86box.cfg');dest=case/'disk.img';(old/'disk.img').rename(dest);cp.update(raw_reused_for=str(dest),raw_released=True);write('windows/me-trace-1/disk-checkpoint.json',cp)
raw=bytearray((O/'guest-me-trace/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];n=struct.unpack_from('<H',raw,pe+6)[0];tab=next(st+40*j for j in range(n) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];uid=secrets.token_bytes(16);raw[at+0x3c0:at+0x3d0]=uid
f=fat_class()(dest,True)
try:f.write('BENCH.EXE',raw)
finally:f.close()
prep=json.loads((old/'preparation.json').read_text());prep.update(run_id=uid.hex(),benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(dest),reused_verified_checkpoint=str(old/'disk-checkpoint.json'),new_information='Enable actual opcode tracing and verify known own-process missing-file APIcontrol; preserve GetLastError before native installer.')
write('windows/me-trace-2/preparation.json',prep);sample('Me-working-image-reused',True);print('Reused only Me working disk, original trace1 preserved losslessly.',flush=True)
