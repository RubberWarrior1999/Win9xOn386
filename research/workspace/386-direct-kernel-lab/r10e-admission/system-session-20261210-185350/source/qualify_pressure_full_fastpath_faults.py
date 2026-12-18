"""New partial-write restart obligations through actual cache list and bitmap."""
from pathlib import Path
import json,hashlib,datetime
S=Path(__file__).resolve().parents[1];parent=S/'source/qualify_pressure_actual_bitmap.py';text=parent.read_text();text=text[:text.index('\nvariants=[]')]
decl=dict(__file__=str(parent),__name__='actual_fastpath_declarations');exec(compile(text,'reuse-qualified-actual-fastpath-builder','exec'),decl)
prefix=decl['prefix'];body=decl['body'];Provider=decl['Provider']
a=body.index('scenarios=');b=body.index('\nrows=[]',a);body=body[:a]+"scenarios=[('success',1)]"+body[b:]
start=body.index(' try:u.emu_start(');end=body.index('\n assert u.reg_read(UC_X86_REG_EIP)',start)
restart=''' fault_state={'armed':False,'invalid':[]}
 register_ids=[UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP,UC_X86_REG_EFLAGS,UC_X86_REG_EIP,UC_X86_REG_CS,UC_X86_REG_DS,UC_X86_REG_ES,UC_X86_REG_SS,UC_X86_REG_FS,UC_X86_REG_GS,UC_X86_REG_CR0,UC_X86_REG_CR2,UC_X86_REG_CR3]
 def before_fault(uc,a,n,unused):
  if a==FAULT_PC and not fault_state['armed']:
   fault_state['armed']=True;fault_state['context']=uc.context_save()
   fault_state['before']={str(k):uc.reg_read(k) for k in register_ids}
   fault_state['memory_before']=bytes(uc.mem_read(FAULT_PAGE,4096)).hex()
   uc.mem_protect(FAULT_PAGE,4096,FAULT_PERMISSION)
 def invalid(uc,access,address,size,value,unused):
  fault_state['invalid'].append(dict(access=access,address=hex(address),bytes=size,PC=hex(uc.reg_read(UC_X86_REG_EIP))))
  return False
 u.hook_add(U.UC_HOOK_CODE,before_fault);u.hook_add(U.UC_HOOK_MEM_INVALID,invalid)
 try:
  u.emu_start(base+0xe35b,0,count=3000)
  raise AssertionError('Intended fixture fault absent')
 except U.UcError:
  assert fault_state['armed'] and len(fault_state['invalid'])==1 and u.reg_read(UC_X86_REG_EIP)==FAULT_PC
  assert bytes(u.mem_read(FAULT_PAGE,4096)).hex()==fault_state['memory_before']
  u.mem_protect(FAULT_PAGE,4096,U.UC_PROT_ALL)
  u.context_restore(fault_state['context'])
  u.emu_start(u.reg_read(UC_X86_REG_EIP),0,count=3000)
'''
body=body[:start]+restart+body[end:]
specs=[('counter_INC_RO',0x10e36a,0x106000,1),('cache_worker_first_load_absent',0x110228,0x106000,0),
 ('cache_node_next_read_absent',0x18015a4,0x5a1000,0),('cache_head_store_RO',0x18015aa,0x1800000,1),
 ('cache_count_DEC_RO',0x18015b0,0x1800000,1),('bitmap_BTR_RO',0x10bf1c,0x3002000,1),
 ('PTE_read_absent',0x10c236,0xff801000,0),('PTE_store_RO',0x10c247,0xff801000,1)]
rows=[]
for name,pc,page,permission in specs:
 outputs=[]
 for variant in [0,1]:
  ns=dict(__file__=str(S/'source/qualify_pressure_worker_deeper.py'),__name__='actual_fastpath_fault_fixture',Provider=Provider,
   FAULT_PC=pc,FAULT_PAGE=page,FAULT_PERMISSION=permission)
  exec(compile(prefix,'same-original-VMM-loader','exec'),ns)
  if variant:ns['code'][0xe363:0xe36a]=bytes.fromhex('85ff8d7fff742f')
  exec(compile(body,'actual-fastpath-with-explicit-fault-restart','exec'),ns)
  state=ns['fault_state'];outputs.append(dict(variant=variant,before=state['before'],fault=state['invalid'],final=ns['rows'][0]))
 old,new=outputs;assert old['final']==new['final'] and old['fault']==new['fault']
 diff=[k for k in old['before'] if old['before'][k]!=new['before'][k]]
 assert diff==([str(ns['UC_X86_REG_EAX'])] if name in ['counter_INC_RO','cache_worker_first_load_absent'] else [])
 rows.append(dict(case=name,PC=hex(pc),fault_access_address_size_equal=True,different_pre_instruction_registers=['EAX'] if diff else [],
  full_final_state_equal=True,no_faulted_store_silently_skipped=True,outputs=outputs))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),pairs=len(rows),controls=rows,
 source_builder_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),
 new_obligations='Faults may occur after cache head advances, count decrements or bitmap bit clears; restart must preserve completed earlier effects without duplicating them.',
 scope='Unicorn protection fault and explicit restart from pre-instruction context; ordinary mapped RAM, not actual Windows page faults or COW.',
 permission_repair_outside_invalid_hook=True,strict_intermediate_EAX_identity=False,admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-full-fastpath-fault-restart.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(pairs=len(rows),same_final_state=True,actual_Windows_recovery=False)))
