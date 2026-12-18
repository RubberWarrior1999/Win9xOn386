"""Read-only attach to the preserved own VM; no stepping, reset or new launch."""
from pathlib import Path
import json,sys,hashlib,struct,datetime,importlib.util
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210';P=E.parent
sys.path[:0]=[str(N/'source'),str(E/'source')]
from system_profile_runtime import LinearReader
case=E/'windows/me-system-12';process=json.loads((case/'process.json').read_text());assert process['pid']==15436
assert str(case) in process['args'] and process['exe']==str(N/'emulator-use32-counters/app/86Box-win9x-profiler.exe')
sp=importlib.util.spec_from_file_location('readonly_existing_me12_client',P.parent/'86box-eisa-master-local/vmctl.py')
vm=importlib.util.module_from_spec(sp);sp.loader.exec_module(vm);c=vm.Client(case)
def rpc(cmd):
 c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
try:
 before=rpc('info');assert before['paused'] and before['held'] and before['hard_resets']==1
 metadata=rpc('eapi metadata');records=[]
 for at in range(0,metadata['records'],16):records+=rpc(f'eapi records {at} 16')['records']
 class Backend:
  def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 reader=LinearReader(Backend());build=json.loads((N/'guest-system-r2/build.json').read_text());uid=bytes.fromhex(build['UID'])
 location=json.loads((case/'mailbox-location.json').read_text());mail=location['physical'];raw=reader.physical(mail,4096)
 old=(case/'phase2-ready-mailbox.bin').read_bytes();rows=[]
 for cr3 in sorted({r['cr3']&0xfffff000 for r in records if r['id']==31}):
  row=dict(CR3=hex(cr3))
  for symbol,width in [('_identity',16),('_S',4096),('_J',64)]:
   try:
    data,walk=reader.read(cr3,build['symbols'][symbol],width)
    row[symbol]=dict(expected_linear=hex(build['symbols'][symbol]),first64=data[:64].hex(),walk=walk,
                      physical_first=walk[0]['physical'],equal_UID=data==uid if symbol=='_identity' else None,
                      equal_located_mailbox=data==raw if symbol=='_S' else None)
   except (AssertionError,ValueError) as ex:row[symbol]=dict(error=repr(ex))
  rows.append(row)
 after=rpc('info');assert after['ms']==before['ms'] and after['hard_resets']==before['hard_resets']
 result=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),own_VM_PID=15436,guest_ms_unchanged=before['ms'],
  metadata=metadata,records=records,expected_UID=uid.hex(),located_mailbox_physical=hex(mail),located_UID=raw[0x3c0:0x3d0].hex(),
  ready_snapshot_still_equal=old==raw,changed_mailbox_byte_offsets=[i for i,(a,b) in enumerate(zip(old,raw)) if a!=b],
  candidate_CR3_diagnostics=rows,no_step_or_RAM_write_or_reset=True)
 p=S/'Me12-parent-binding-diagnostic-r1.json';assert not p.exists();p.write_text(json.dumps(result,indent=2))
 print(json.dumps(dict(records=len(records),UID_matches=raw[0x3c0:0x3d0]==uid,mailbox_snapshot_equal=old==raw,diagnostics=rows)))
finally:c.close()
