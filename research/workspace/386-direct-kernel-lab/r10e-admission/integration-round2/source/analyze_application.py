"""Read only after native shutdown; never infer a game fault from transport failure."""
from pathlib import Path
import sys,struct,json,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
tag=sys.argv[1]if len(sys.argv)>1 else'me-apps-4';case=E/'windows'/tag;result=read(f'windows/{tag}/results.json');assert result['native_shutdown_verified'];uid=read(f'windows/{tag}/preparation.json')['run_id'];f=fat_class()(case/'disk.img')
try:raw=f.read('R10A41.BIN')
finally:f.close()
assert raw and raw[16:32].hex()==uid and struct.unpack_from('<I',raw)[0]==0x10e2da7a
n,errors=struct.unpack_from('<2I',raw,4);rows=[list(struct.unpack_from('<8I',raw,256+32*j))for j in range(n)];(case/'native-application-report.zlib').write_bytes(zlib.compress(raw,9));assert zlib.decompress((case/'native-application-report.zlib').read_bytes())==raw
out={'UTC':now(),'UID':uid,'errors':errors,'rows':rows,'events':{str(k):[r[1:]for r in rows if r[0]==k]for k in[20,30,31,32,33,40,83,84,85,90,94,95]},'source_sha256':hashlib.sha256(raw).hexdigest(),'native_shutdown_verified':True,'game_launch_claim':any(r[0]==90 and r[1]for r in rows)}
write(f'windows/{tag}/native-analysis.json',out);write('integration-round2/application-analysis.json',out)
print(json.dumps({k:v for k,v in out.items()if k!='rows'},indent=2),flush=True)
