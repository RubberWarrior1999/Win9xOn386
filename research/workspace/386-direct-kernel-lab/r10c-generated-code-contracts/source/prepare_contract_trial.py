"""One fresh signed disk cloned from the sole retained FE test; originals immutable."""
from pathlib import Path
import json,shutil,struct,secrets,hashlib,sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts'
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class
from mailbox import RUN,SEAL
src=B/'generated-block-retired/original-am386';case=O/'windows/original-am386';assert not case.exists()
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
plan=json.loads((P/'cleanup-20261204/cleanup-plan.json').read_text());kept=next(r for r in plan['kept'] if r['path']==str(src/'disk.img'));assert sha(src/'disk.img')==kept['sha256']
case.mkdir(parents=True);shutil.copy2(src/'disk.img',case/'disk.img');shutil.copytree(src/'nvr',case/'nvr');shutil.copy2(src/'86box.cfg',case/'86box.cfg')
raw=bytearray((B/'guest-matrix-corrected/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];ns=struct.unpack_from('<H',raw,pe+6)[0];opt=struct.unpack_from('<H',raw,pe+20)[0];tab=pe+24+opt
section=next(tab+40*j for j in range(ns) if raw[tab+40*j:tab+40*j+8].rstrip(b'\0')==b'.data');data_raw=struct.unpack_from('<I',raw,section+20)[0];uid=secrets.token_bytes(16);assert raw[data_raw+RUN:data_raw+RUN+16]==bytes(16) and raw[data_raw+SEAL:data_raw+SEAL+16]==bytes(16)
raw[data_raw+RUN:data_raw+RUN+16]=uid
f=fat_class()(case/'disk.img',True)
try:
    f.write('BENCH.EXE',raw);f.write('R10MATRX.BIN',bytes(1600));entry=f.find('BENCH.EXE');chain=f.chain(entry['cluster']);uid_offsets=[f.cluster_at(chain[(data_raw+RUN+j)//f.cb])+(data_raw+RUN+j)%f.cb for j in range(16)]
finally:f.close()
prep=json.loads((src/'preparation.json').read_text());prep.update(run_id=uid.hex(),run_id_file_offset=data_raw+RUN,run_id_image_offsets=uid_offsets,benchmark_sha256=hashlib.sha256(raw).hexdigest(),source_snapshot=str(src/'disk.img'),source_snapshot_sha256=kept['sha256'],initial_HDD_sha256=sha(case/'disk.img'),new_trial_purpose='Passive lifetime changes of generated code and real Windows #PF retries; no guest patches.',matrix_result_cleared=True)
(case/'preparation.json').write_text(json.dumps(prep,indent=2),encoding='utf-8')
s=(B/'source/generated_retired_controls.py').read_text()
needle='from lab import *';replacement=needle+'\nO=Path('+repr(str(O))+')\ndef save(name,data):\n p=O/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,indent=2),encoding="utf-8")\n'
assert needle in s;s=s.replace(needle,replacement,1).replace("case=O/'generated-block-retired'/tag","case=O/'windows'/tag").replace('emulator-generated-retired/','emulator-contracts/')
needle="        detail=rpc('w9t metadata');save(str(case.relative_to(O)/'template-metadata.json'),detail)";assert needle in s;s=s.replace(needle,"        save(str(case.relative_to(O)/'buffer-contracts.json'),rpc('w9e metadata'))\n        save(str(case.relative_to(O)/'buffer-rep-stores.json'),rpc('w9estore'))\n"+needle,1)
# Controller imports stay in the original tested support tree, output routing is new.
s='import sys\nsys.path.insert(0,'+repr(str(B/'source'))+')\n'+s
(O/'source/contract_controls.py').write_text(s,encoding='utf-8')
print('Prepared one new hidden-test disk; signed ID',uid.hex(),'; original retained snapshot unchanged',flush=True)
