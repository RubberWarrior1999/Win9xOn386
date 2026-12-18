"""Conditional retry contract, not Windows page-fault/COW handler emulation."""
from pathlib import Path
import json,hashlib,datetime,random
N=Path(__file__).resolve().parents[1]
parent=N/'source/qualify_nic4360_writers.py';s=parent.read_text();prefix=s[:s.index('rng=random.Random')]
a='def run(compact,fixture,write_deltas,after_value=None,readonly=False):'
b='def run(compact,fixture,write_deltas,after_value=None,readonly=False,repair_on_fault=False):'
assert prefix.count(a)==1;prefix=prefix.replace(a,b)
a="'EFLAGS':uc.reg_read(UC_X86_REG_EFLAGS)});return False"
b="""'EFLAGS':uc.reg_read(UC_X86_REG_EFLAGS)})
  if repair_on_fault:
   assert kind==UC_MEM_WRITE_PROT and address==TARGET and size==4
   assert len(faults)==1
   before=bytes(uc.mem_read(TARGET,4))
   uc.mem_protect(0x210000,4096,UC_PROT_ALL)
   assert bytes(uc.mem_read(TARGET,4))==before
   return True
  return False"""
assert prefix.count(a)==1;prefix=prefix.replace(a,b)
ns={'__file__':str(parent),'__name__':'NIC_retriable_write_fault'}
exec(compile(prefix,'same-NIC-byte-harness-with-explicit-permission-retry','exec'),ns)
rows=[];rng=random.Random(0x4360fa17)
for k,value in enumerate([0,1,0xffff,0x10000,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]):
 for flags in [2,0xed7]:
  fixture=(value,0x10000,[rng.getrandbits(32) for _ in range(8)],flags,rng.randbytes(0x130),rng.randbytes(512))
  old=ns['run'](False,fixture,[],readonly=True,repair_on_fault=True)
  new=ns['run'](True,fixture,[],readonly=True,repair_on_fault=True)
  for field in ['GPR','EFLAGS','target','object_bytes','live_stack','writers','error']:
   assert old[field]==new[field],(k,flags,field)
  assert old['error'] is None and old['target']==value|0x10000
  assert len(old['faults'])==len(new['faults'])==1
  assert old['faults'][0]['address']==new['faults'][0]['address']==ns['TARGET']
  # Fault contexts remain evidence, not hidden by comparing only endpoints.
  assert old['faults'][0]['PC']!=new['faults'][0]['PC']
  rows.append(dict(initial_value=hex(value),initial_FLAGS=hex(flags),reference=old,alternative=new,
                   same_normal_endpoint_after_explicit_retry=True,internal_fault_contexts_differ=True))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),parent_source_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),
 new_RO_retry_pairs=len(rows),controls=rows,
 explicit_handler_contract=['First and only write-protection fault is on the target DWORD.',
                           'Handler grants RW on the same ordinary-RAM page without changing target bytes, GPR, flags or stack.',
                           'Faulting instruction retries through Unicorn permission-repair mechanism; no signal is delivered to guest code.'],
 original_oracle='Actual caller/helper and explicit native CMPXCHG stub, not current R4 assistance timing or an Am386 instruction-compatibility test.',
 closed='Under that explicit handler contract, both paths complete the successor with equal GPR, FLAGS, object and live-stack bytes.',
 not_closed=['Windows actual handler inspection of EIP/register/stack context',
             'Real COW backing allocation, page-table transitions, failure/termination and signal delivery',
             'Partial/misaligned/cross-page/MMIO operations or asynchronous handler observers',
             'Windows recovery and integration admission'],
 old_no_repair_fault_negative_preserved=True,no_new_VM_image_or_Windows_writes=True,admitted=False)
p=N/'NIC4360-retriable-write-fault-controls.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(new_retry_pairs=len(rows),fault_context_differences_preserved=True,Windows_handler_proven=False,admitted=False)))
