"""Create one sparse, hash-verified private FE trial; never edit the source image."""
from pathlib import Path
import json,sys,os,struct,secrets,hashlib,shutil,ctypes,msvcrt
from resources import require,sample
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';C=P/'r10c-generated-code-contracts';O=P/'r10d-session'
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class
from mailbox import RUN,SEAL
tag=sys.argv[1] if len(sys.argv)>1 else 'fe-A1';assert tag in ['fe-A1','fe-A2','fe-B1','me-A1'];case=O/'windows'/tag;assert not case.exists()
src=(B/'windows-profiles/me-386-cirrus') if tag=='me-A1' else (C/'windows/original-am386');require('before-private-sparse-image',src.joinpath('disk.img').stat().st_size+50_000_000,large=True)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
source_hash=sha(src/'disk.img');case.mkdir(parents=True);dest=case/'disk.img'
with dest.open('xb') as w:
 ret=ctypes.c_ulong();handle=msvcrt.get_osfhandle(w.fileno());ctl=ctypes.windll.kernel32.DeviceIoControl
 ctl.argtypes=[ctypes.c_void_p,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.POINTER(ctypes.c_ulong),ctypes.c_void_p]
 assert ctl(handle,0x900c4,None,0,None,0,ctypes.byref(ret),None),'NTFS sparse setup failed; no full clone fallback'
 with (src/'disk.img').open('rb') as r:
  while data:=r.read(65536):
   if any(data):w.write(data)
   else:w.seek(len(data),1)
  w.truncate(r.tell())
assert sha(dest)==source_hash
shutil.copytree(src/'nvr',case/'nvr');shutil.copy2(src/'86box.cfg',case/'86box.cfg')
raw=bytearray((O/'guest-expanded/BENCH.EXE').read_bytes());pe=struct.unpack_from('<I',raw,60)[0];ns=struct.unpack_from('<H',raw,pe+6)[0];opt=struct.unpack_from('<H',raw,pe+20)[0];tab=pe+24+opt
section=next(tab+40*j for j in range(ns) if raw[tab+40*j:tab+40*j+8].rstrip(b'\0')==b'.data');data_raw=struct.unpack_from('<I',raw,section+20)[0];uid=secrets.token_bytes(16)
assert raw[data_raw+RUN:data_raw+RUN+16]==bytes(16) and raw[data_raw+SEAL:data_raw+SEAL+16]==bytes(16);raw[data_raw+RUN:data_raw+RUN+16]=uid
f=fat_class()(dest,True)
try:
 if tag=='me-A1':
  module=C/'constructor-candidates/me/DIBENG.DLL';prior=f.read('WINDOWS/SYSTEM/DIBENG.DLL');f.write('WINDOWS/SYSTEM/DIBENG.DLL',module.read_bytes());assert f.read('WINDOWS/SYSTEM/DIBENG.DLL')==module.read_bytes()
 f.write('BENCH.EXE',raw);f.write('R10MATRX.BIN',bytes(1600));f.write('R10DEXT.BIN',bytes(32+80*40));entry=f.find('BENCH.EXE');chain=f.chain(entry['cluster']);uid_offsets=[f.cluster_at(chain[(data_raw+RUN+j)//f.cb])+(data_raw+RUN+j)%f.cb for j in range(16)]
finally:f.close()
prep=json.loads((src/'preparation.json').read_text());prep.update(run_id=uid.hex(),run_id_file_offset=data_raw+RUN,run_id_image_offsets=uid_offsets,benchmark_sha256=hashlib.sha256(raw).hexdigest(),source_snapshot=str(src/'disk.img'),source_snapshot_sha256=source_hash,initial_HDD_sha256=sha(dest),new_trial_purpose='Expanded graphics and bounded complete per-event generated PF capture; no Windows module changes.',matrix_result_cleared=True,extended_result_cleared=True,sparse=True,source_disk_unchanged=sha(src/'disk.img')==source_hash)
if tag=='me-A1':
 from ne_fastload import parse
 info=parse(module.read_bytes());sg=info['segments'][4]
 prep['DIBENG_layout']={'segment5_file_start':sg['file_start'],'segment5_size':sg['file_body_size'],'fastload_start':info['fastload_start'],'fastload_length':info['fastload_length'],'fastload_flag':info['fastload_enabled']}
 prep['modules']['dibeng.dll'].update(profile_host_copy=str(module),profile_sha256=sha(module),original_sha256=sha(module))
 prep['private_module_change']={'guest_path':'WINDOWS/SYSTEM/DIBENG.DLL','before_sha256':hashlib.sha256(prior).hexdigest(),'after_sha256':sha(module),'purpose':'Test byte-exact stock constructor candidate after R3 template and NE expansion defects; no new optimization installed.'}
(case/'preparation.json').write_text(json.dumps(prep,indent=2),encoding='utf-8')
# Use a separate signed mailbox implementation, leaving historical code intact.
s=(B/'source/mailbox.py').read_text().replace('SIZE=0x400','SIZE=0x1000').replace('1<=p<=9','1<=p<=16')
(O/'source/mailbox_r10d.py').write_text(s,encoding='utf-8')
s=(C/'source/contract_controls.py').read_text().replace(repr(str(C)),repr(str(O))).replace('from mailbox import','from mailbox_r10d import')
s=s.replace("assert tag in ['original-am386','safe-am386','original-dlc','safe-dlc']","assert tag in ['fe-A1','fe-A2','fe-B1','me-A1']").replace('emulator-contracts/','emulator/')
s=s.replace('for phase in range(1,9):','for phase in range(1,13):\n            require("phase-start-"+str(phase),10_000_000)')
s=s.replace('64+(phase-1)*24','(64+(phase-1)*24 if phase<=8 else 0xa00+(phase-9)*24)').replace('len(phases)==8','len(phases)==12')
s=s.replace('import types,sys,socket,struct,gzip,time','import types,sys,socket,struct,gzip,time\nfrom resources import require,sample\nrequire("before-hidden-launch",100_000_000)')
# Capture each event in bounded batches and verify compressed stream afterwards.
needle="finally:\n    try:\n        generated=rpc('w9u metadata')"
replacement="""finally:
    try:
        head=rpc('w9h metadata');save(str(case.relative_to(O)/'full-PF-scope.json'),head)
        dest=case/'full-generated-PF.jsonl.gz'
        with gzip.open(dest,'wt',encoding='utf-8') as out:
            for at in range(0,head['records'],16):
                for row in rpc(f'w9h events {at} 16')['records']:out.write(json.dumps(row)+'\\n')
        with gzip.open(dest,'rt',encoding='utf-8') as check:assert sum(1 for line in check)==head['records']
        for k,trace in enumerate(head['trace']):
            with gzip.open(case/f'PF-handler-error-{k+4}.jsonl.gz','wt',encoding='utf-8') as out:
                for at in range(0,trace['retained'],64):
                    for row in rpc(f'w9h trace {k} {at} 64')['records']:out.write(json.dumps(row)+'\\n')
    except Exception as exc:save(str(case.relative_to(O)/'full-PF-dump-error.json'),{'error':str(exc)})
    try:
        generated=rpc('w9u metadata')"""
assert needle in s;s=s.replace(needle,replacement,1)
s=s.replace("        c.close()","        c.close()\n        sample('VM-closed-'+tag,scan=True)")
(O/'source/controls.py').write_text(s,encoding='utf-8')
sample('sparse-trial-prepared-'+tag,scan=True)
print('Prepared',tag,'UID',uid.hex(),'source unchanged',prep['source_disk_unchanged'],flush=True)
