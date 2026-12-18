"""Preserve failed launch evidence; reuse the untouched private disk with a fresh signed ID."""
from pathlib import Path
import json,hashlib,struct,secrets,shutil,sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';case=O/'windows/original-am386'
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class
from mailbox import RUN,SEAL
prep=json.loads((case/'preparation.json').read_text());archive=O/'instrumentation/startup-timeout-1';assert not archive.exists()
with (case/'disk.img').open('rb') as f:before=hashlib.file_digest(f,'sha256').hexdigest()
assert before==prep['initial_HDD_sha256'],'Private disk changed: do not silently reuse a partially executed signed trial.'
archive.mkdir(parents=True)
for name in ['preparation.json','run-started.json','process.json','process-output.log','86box.log','global.cfg']:
    src=case/name
    if src.exists():shutil.copy2(src,archive/name)
(archive/'classification.json').write_text(json.dumps({'outcome':'invalid_startup_automation_timeout_not_Windows_failure','original_private_disk_sha256_unchanged':True,'run_id':prep['run_id'],'automation_token_created':False,'Windows_workload_observed':False,'task':'Repeat outside restricted execution environment with a new ID, same config, same observer and same private disk contents except ID.'},indent=2),encoding='utf-8')
raw=bytearray((B/'guest-matrix-corrected/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];ns=struct.unpack_from('<H',raw,pe+6)[0];opt=struct.unpack_from('<H',raw,pe+20)[0];tab=pe+24+opt;sec=next(tab+40*j for j in range(ns) if raw[tab+40*j:tab+40*j+8].rstrip(b'\0')==b'.data');data_raw=struct.unpack_from('<I',raw,sec+20)[0];uid=secrets.token_bytes(16);assert raw[data_raw+SEAL:data_raw+SEAL+16]==bytes(16);raw[data_raw+RUN:data_raw+RUN+16]=uid
f=fat_class()(case/'disk.img',True)
try:f.write('BENCH.EXE',raw);f.write('R10MATRX.BIN',bytes(1600));entry=f.find('BENCH.EXE');chain=f.chain(entry['cluster']);offsets=[f.cluster_at(chain[(data_raw+RUN+j)//f.cb])+(data_raw+RUN+j)%f.cb for j in range(16)]
finally:f.close()
prep.update(run_id=uid.hex(),run_id_image_offsets=offsets,benchmark_sha256=hashlib.sha256(raw).hexdigest())
with (case/'disk.img').open('rb') as f:prep['initial_HDD_sha256']=hashlib.file_digest(f,'sha256').hexdigest()
(case/'preparation.json').write_text(json.dumps(prep,indent=2),encoding='utf-8');(case/'run-started.json').unlink()
print('Rearmed untouched private disk with fresh ID',uid.hex(),'; startup failure evidence preserved',flush=True)
