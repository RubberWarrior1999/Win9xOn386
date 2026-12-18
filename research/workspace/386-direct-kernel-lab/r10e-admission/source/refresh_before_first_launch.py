"""Correct only the not-yet-launched guest table layout; archive the design revision."""
from common import *
import sys,struct,shutil
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
case=O/'windows/me-trace-1';assert not (case/'run-started.json').exists();prep=json.loads((case/'preparation.json').read_text());assert sha(case/'disk.img')==prep['initial_HDD_sha256'];uid=bytes.fromhex(prep['run_id']);raw=bytearray((O/'guest-me-trace/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];n=struct.unpack_from('<H',raw,pe+6)[0];tab=next(st+40*j for j in range(n) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];raw[at+0x3c0:at+0x3d0]=uid
f=fat_class()(case/'disk.img',True)
try:f.write('BENCH.EXE',raw)
finally:f.close()
prep.update(benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(case/'disk.img'),prelaunch_design_correction='Resolved API table resides inside the signed physical mailbox page; no dependence on currentCR3.')
write('windows/me-trace-1/preparation.json',prep);print('Corrected unlaunched guest: API addresses read from verified physical mailbox.',flush=True)
