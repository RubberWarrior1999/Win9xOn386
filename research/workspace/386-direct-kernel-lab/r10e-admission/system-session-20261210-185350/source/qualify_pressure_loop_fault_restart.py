"""Synthetic fault/restart checks, with permissions repaired outside the hook.

No actual Windows recovery, COW or page-table changes are inferred. Capture
the pre-instruction context: Unicorn's failed-store internals are not an Intel
exception frame. R3 Performance permits a deadEAX difference, not lost stores.
"""
from pathlib import Path
import json,hashlib,datetime
S=Path(__file__).resolve().parents[1];parent=S/'source/qualify_pressure_worker_deeper.py';source=parent.read_text()
prefix=source[:source.index('scenarios=')];body=source[source.index('scenarios='):source.index('out=dict(')]
a=body.index('scenarios=');b=body.index('\nrows=[]',a);body=body[:a]+"scenarios=[('success',1)]"+body[b:]
start=body.index(' try:u.emu_start(');end=body.index('\n assert u.reg_read(UC_X86_REG_EIP)',start)
restart=''' fault_state={'armed':False,'invalid':[]}
 register_ids=[UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP,UC_X86_REG_EFLAGS,UC_X86_REG_EIP]
 def before_fault(uc,a,n,unused):
  if a==base+FAULT_PC and not fault_state['armed']:
   fault_state['armed']=True;fault_state['context']=uc.context_save()
   fault_state['before']={str(k):uc.reg_read(k) for k in register_ids}
   fault_state['memory_before']=bytes(uc.mem_read(FAULT_PAGE,4096)).hex()
   uc.mem_protect(FAULT_PAGE,4096,FAULT_PERMISSION)
 def invalid(uc,access,address,size,value,unused):
  fault_state['invalid'].append(dict(access=access,address=hex(address),bytes=size,PC=hex(uc.reg_read(UC_X86_REG_EIP))))
  return False
 u.hook_add(U.UC_HOOK_CODE,before_fault);u.hook_add(U.UC_HOOK_MEM_INVALID,invalid)
 try:
  u.emu_start(base+0xe35b,0,count=2000)
  raise AssertionError('Intended fixture fault did not occur')
 except U.UcError:
  assert fault_state['armed'] and len(fault_state['invalid'])==1
  assert u.reg_read(UC_X86_REG_EIP)==base+FAULT_PC
  # Inspect without changing the data, then restore pre-instruction registers
  # and repair only the fixture permission outside the invalid-access hook.
  assert bytes(u.mem_read(FAULT_PAGE,4096)).hex()==fault_state['memory_before']
  u.mem_protect(FAULT_PAGE,4096,U.UC_PROT_ALL)
  u.context_restore(fault_state['context'])
  u.emu_start(u.reg_read(UC_X86_REG_EIP),0,count=2000)
'''
body=body[:start]+restart+body[end:]
old='rows.append(dict(scenario=scenario,request_count=count';assert body.count(old)==1
body=body.replace(old,'rows.append(dict(final_registers={str(k):u.reg_read(k) for k in register_ids},scenario=scenario,request_count=count')
specs=[('counter_INC_RO',0xe36a,0x106000,1),('cache_worker_first_load_absent',0x10228,0x106000,0),
       ('C22D_PTE_read_absent',0xc236,0xff801000,0),('C22D_PTE_store_RO',0xc247,0xff801000,1)]
cases=[]
for name,pc,page,permission in specs:
 outputs=[]
 for variant in [0,1]:
  ns=dict(__file__=str(parent),__name__='pressure_loop_fault_fixture',FAULT_PC=pc,FAULT_PAGE=page,FAULT_PERMISSION=permission)
  exec(compile(prefix,'same-deeper-pressure-declarations','exec'),ns)
  if variant:ns['code'][0xe363:0xe36a]=bytes.fromhex('85ff8d7fff742f')
  exec(compile(body,'same-deeper-pressure-fault-restart','exec'),ns)
  f=ns['fault_state'];outputs.append(dict(variant=variant,before=f['before'],fault=f['invalid'],final=ns['rows'][0]))
 old,new=outputs;assert old['final']==new['final'];assert old['fault']==new['fault']
 different=[k for k in old['before'] if old['before'][k]!=new['before'][k]]
 eax_key=str(ns['UC_X86_REG_EAX']);assert different==([eax_key] if pc in [0xe36a,0x10228] else [])
 cases.append(dict(name=name,original_PC=hex(pc),same_fault_address_size_access=True,
  differing_pre_instruction_registers=['EAX'] if different else [],dead_EAX_reconverges=True,
  full_final_registers_FLAGS_memory_and_events_equal=True,permission_repair_outside_invalid_hook=True,outputs=outputs))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),pairs=len(cases),cases=cases,
 scope='Synthetic Unicorn permission faults and restart from saved pre-instruction context; not native86Box or Windows recovery',
 accepted_Performance_difference='EAX can differ while dead before the common definingMOV; TF boundaries also differ',
 strict_context_equivalence=False,remaining=['Windows recovery and residency contract','Entries and code observers','Native timing and actual frequency'],
 original_fixture_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-loop-fault-restart-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(pairs=len(cases),final_equal=True,native_Windows_proof=False)))
