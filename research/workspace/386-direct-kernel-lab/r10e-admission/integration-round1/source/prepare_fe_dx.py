"""Reuse the existing closed FE disk, replacing only the private test shell."""
from pathlib import Path
import sys,zlib
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
I=E/'integration-round1';oldtag,newtag=sys.argv[1:3];assert newtag.startswith('fe-r10e-dx')
prior=read(f'windows/{oldtag}/results.json');assert prior['clean_guest_shutdown_verified']
s=(I/'source/prepare_fe.py').read_text();args=sys.argv[:];sys.argv=['prepare-fe',oldtag,newtag]
try:exec(compile(s,'same-verified-FE-checkpoint-reuse','exec'),{'__name__':'prepare_dx_private','__file__':str(I/'source/prepare_fe.py')})
finally:sys.argv=args
case=E/'windows'/newtag;meta=read('integration-round1/guest-explorer-fe-dx/build.json');exe=I/'guest-explorer-fe-dx/R10EUX.EXE';assert sha(exe)==meta['exe_sha256']
f=fat_class()(case/'disk.img',True)
try:
 assert not f.read('R10EPER.DAT')
 raw=f.read('WINDOWS/SYSTEM.INI');s=raw.decode('cp1252');import re;s,n=re.subn(r'(?im)^shell=[^\r\n]*',r'shell=C:\\R10EUX.EXE',s);assert n==1
 (case/'SYSTEM.INI.before.zlib').write_bytes(zlib.compress(raw,9));f.write('WINDOWS/SYSTEM.INI',s.encode('cp1252'));f.write('R10EUX.EXE',exe.read_bytes());assert hashlib.sha256(f.read('R10EUX.EXE')).hexdigest()==meta['exe_sha256']
finally:f.close()
prep=read(f'windows/{newtag}/preparation.json');prep.update(run_id=meta['UID'],benchmark_sha256=meta['exe_sha256'],guest_variant='integration-round1/guest-explorer-fe-dx',purpose='Actual FE DirectX interfaces and memory surfaces; no Explorer claim; no SE installation',initial_HDD_sha256=sha(case/'disk.img'));write(f'windows/{newtag}/preparation.json',prep);print('Prepared FE DirectX-only',newtag,meta['UID'],flush=True)
