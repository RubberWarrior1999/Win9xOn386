from common import *
import sys,struct,zlib
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
tag,guest=sys.argv[1:3];case=O/'windows'/tag;assert not (case/'run-started.json').exists();prep=json.loads((case/'preparation.json').read_text());assert sha(case/'disk.img')==prep['initial_HDD_sha256'];write(f'windows/{tag}/preparation-before-refresh.json',prep)
raw=bytearray((O/guest/'BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];st=pe+24+struct.unpack_from('<H',raw,pe+20)[0];n=struct.unpack_from('<H',raw,pe+6)[0];tab=next(st+40*j for j in range(n) if raw[st+40*j:st+40*j+8].rstrip(b'\0')==b'.data');at=struct.unpack_from('<I',raw,tab+20)[0];raw[at+0x3c0:at+0x3d0]=bytes.fromhex(prep['run_id'])
f=fat_class()(case/'disk.img',True)
try:
 old=f.read('BENCH.EXE');(case/'unexecuted-guest-before-refresh.zlib').write_bytes(zlib.compress(old,9));assert zlib.decompress((case/'unexecuted-guest-before-refresh.zlib').read_bytes())==old;f.write('BENCH.EXE',raw)
finally:f.close()
prep.update(benchmark_sha256=hashlib.sha256(raw).hexdigest(),initial_HDD_sha256=sha(case/'disk.img'),prelaunch_refresh=True);write(f'windows/{tag}/preparation.json',prep);print('Refreshed unlaunched guest only:',tag,flush=True)
