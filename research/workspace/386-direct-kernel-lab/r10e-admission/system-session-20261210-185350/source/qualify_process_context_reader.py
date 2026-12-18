"""New same-CR3/different-PDE positive and adversarial context regressions."""
from pathlib import Path
import sys,json,struct,datetime,hashlib
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
from process_context_reader import ProcessContextReader,bind_parent_with_context
UID=bytes(range(16));BUILD=dict(symbols={'_entry@0':0x401000,'_identity':0x403020,'_S':0x41e000,'_J':0x415440})
def fixture(active=0x3007):
 mem=bytearray(0x200000)
 def put(a,v):struct.pack_into('<I',mem,a,v)
 put(0x1004,active)
 for pt in [0x2000,0x4000]:
  for i,pa in [(1,0x10000),(3,0x11000),(0x1e,0x12000),(0x15,0x13000)]:put(pt+i*4,pa|7)
 put(0x300c,0x21007);mem[0x21020:0x21030]=bytes([0x55])*16
 mem[0x10000:0x10020]=bytes([0x90])*32;mem[0x11020:0x11030]=UID
 mem[0x12000:0x12008]=b'W9XPR10\0';put(0x1200c,2);put(0x1201c,0x12345678)
 for off,v in [(301,0x11111111),(302,0x22222222),(303,0x80000000)]:put(0x12000+off*4,v)
 mem[0x123c0:0x123d0]=UID
 b=[0]*64;b[5]=0x401000;b[11]=0x1000;b[38]=0x1004;b[39]=0x2007
 b[51:59]=[0x90909090]*8
 record=dict(id=31,index=2,cr3=0x1000,before=b)
 class Backend:
  def read_phys(self,a,n):return bytes(mem[a:a+n])
 return mem,put,record,ProcessContextReader(Backend(),len(mem))
rows=[]
for active,label in [(0x2007,'current-same-private-PDE'),(0x3007,'current-different-process-same-CR3'),(0,'idle-private-PDE-absent')]:
 mem,put,record,reader=fixture(active);raw=bytes(mem[0x12000:0x13000])
 bound=bind_parent_with_context(reader,[record],UID,0x12000,raw,BUILD)
 assert bound['accepted']['CR3']==0x1000
 rows.append(dict(name=label,result='accepted_correct_parent_context'))
for name in ['wrong-UID','wrong-physical-mailbox','wrong-mailbox-bytes','wrong-entry-code','wrong-event-PDE-address',
             'stale-event-epoch','ambiguous-two-private-table-frames','UID-PTE-absent','entry-only-fault-no-code-witness']:
 mem,put,record,reader=fixture();records=[record];raw=bytes(mem[0x12000:0x13000]);mail=0x12000;uid=UID
 if name=='wrong-UID':uid=bytes([0xaa])*16
 if name=='wrong-physical-mailbox':mail=0x15000
 if name=='wrong-mailbox-bytes':raw=raw[:40]+bytes([1])+raw[41:]
 if name=='wrong-entry-code':record['before'][51]=0xcccccccc
 if name=='wrong-event-PDE-address':record['before'][38]+=4
 if name=='stale-event-epoch':reader.minimum_entry_index=3
 if name=='ambiguous-two-private-table-frames':
  other=dict(record,before=list(record['before']),index=3);other['before'][39]=0x4007;records.append(other)
 if name=='UID-PTE-absent':put(0x200c,0)
 if name=='entry-only-fault-no-code-witness':record['before'][51:59]=[0xffffffff]*8
 try:bind_parent_with_context(reader,records,uid,mail,raw,BUILD)
 except (AssertionError,ValueError) as ex:rows.append(dict(name=name,result='rejected',reason=str(ex)[:240]))
 else:raise AssertionError(('negative accepted',name))
 assert reader.context is None
for name in ['owner-changed-after-bind','UID-page-changed-after-bind','mailbox-page-remapped-after-bind']:
 mem,put,record,reader=fixture();bind_parent_with_context(reader,[record],UID,0x12000,bytes(mem[0x12000:0x13000]),BUILD)
 if name=='owner-changed-after-bind':put(0x12000+301*4,0x33333333)
 if name=='UID-page-changed-after-bind':put(0x200c,0x21007)
 if name=='mailbox-page-remapped-after-bind':put(0x2078,0x22007)
 try:reader.read(0x1000,BUILD['symbols']['_J'],32)
 except (AssertionError,ValueError) as ex:rows.append(dict(name=name,result='rejected_after_context_changed',reason=str(ex)))
 else:raise AssertionError(('changed context accepted',name))
mem,put,record,reader=fixture();fault=dict(record,index=1,before=list(record['before']));fault['before'][51:59]=[0xffffffff]*8
bind_parent_with_context(reader,[fault,record],UID,0x12000,bytes(mem[0x12000:0x13000]),BUILD)
assert reader.context['event_index']==2 and reader.context['entry_code_verified'];rows.append(dict(name='fault-then-retry-same-context',result='one_verified_context'))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),source_SHA256=hashlib.sha256((S/'source/process_context_reader.py').read_bytes()).hexdigest(),
 controls=rows,passed=len(rows),no_Windows_or_VM_activity=True,
 scope='Read-only observer identity/context rules only, not kernel page residency or a Windows optimization proof.')
p=S/'process-context-reader-qualification.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(rows),negative_controls=sum('reject' in r['result'] for r in rows))))
