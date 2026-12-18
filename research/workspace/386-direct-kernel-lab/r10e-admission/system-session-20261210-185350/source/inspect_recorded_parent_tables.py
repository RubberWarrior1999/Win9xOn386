"""Read-only historical entry-PDE comparison; no translation is repaired."""
from pathlib import Path
import json,sys,struct,datetime,importlib.util
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210';P=E.parent
sys.path.insert(0,str(N/'source'))
from system_profile_runtime import LinearReader
from early_initializer_observer import classify
case=E/'windows/me-system-12';original=json.loads((S/'Me12-parent-binding-diagnostic-r1.json').read_text())
sp=importlib.util.spec_from_file_location('only_read_existing_VM',P.parent/'86box-eisa-master-local/vmctl.py');vm=importlib.util.module_from_spec(sp);sp.loader.exec_module(vm)
c=vm.Client(case);c.sock.setsockopt(__import__('socket').IPPROTO_TCP,__import__('socket').TCP_NODELAY,1)
def rpc(cmd):
 c.f.write((cmd+'\n').encode());c.f.flush();r=json.loads(c.f.readline());assert r.get('ok'),r;return r
try:
 before=rpc('info')
 class Backend:
  def read_phys(self,a,n):return bytes.fromhex(rpc(f'w9ram read {a} {n}')['data'])
 reader=LinearReader(Backend());build=json.loads((N/'guest-system-r2/build.json').read_text());uid=bytes.fromhex(build['UID']);rows=[]
 for record in original['records']:
  if record['id']!=31:continue
  b=record['before'];cr3=record['cr3'];pc=build['symbols']['_entry@0']
  assert b[33]==cr3+4*(pc>>22)
  historical_PDE=b[34];PT=historical_PDE&0xfffff000
  current_PDE=struct.unpack('<I',reader.physical(b[33],4))[0]
  results=[]
  for name,n in [('_identity',16),('_S',4096),('_J',64)]:
   va=build['symbols'][name];assert va>>22==pc>>22
   pte_at=PT+4*((va>>12)&1023);pte=struct.unpack('<I',reader.physical(pte_at,4))[0]
   item=dict(symbol=name,linear=hex(va),PTE_address=hex(pte_at),PTE=hex(pte),present=bool(pte&1))
   if pte&1:
    pa=(pte&0xfffff000)+(va&4095);data=reader.physical(pa,n)
    item.update(physical=hex(pa),first64=data[:64].hex(),equal_UID=data==uid if name=='_identity' else None,
                equal_mail_physical=pa==int(original['located_mailbox_physical'],16) if name=='_S' else None)
   results.append(item)
  rows.append(dict(event_index=record['index'],CR3=hex(cr3),recorded_PDE=hex(historical_PDE),current_PDE=hex(current_PDE),
                   same_CR3_private_PDE_changed=(historical_PDE&0xfffff000)!=(current_PDE&0xfffff000),translations=results))
 after=rpc('info');assert after['ms']==before['ms']
 init=[dict(index=r['index'],observation=classify(r)) for r in original['records'] if r['id']==30]
 result=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,initializer_observations=init,guest_ms_unchanged=before['ms'],
             no_step_no_RAM_write_no_page_table_repair=True,
             scope='Recorded entry-PDE physical table inspected as evidence, not yet accepted as a live-context/lifetime binding.')
 p=S/'Me12-entry-PDE-context-diagnostic.json';assert not p.exists();p.write_text(json.dumps(result,indent=2))
 print(json.dumps(result))
finally:c.close()
