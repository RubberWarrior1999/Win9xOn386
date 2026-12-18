from machine_exceptions import *
def fetch_case(raw):
 outputs=[]
 for remove in[False,True]:
  u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x1000,4096);u.mem_write(0x1ffe,raw);u.reg_write(UC_X86_REG_EAX,0x12345678);u.reg_write(UC_X86_REG_EFLAGS,0x202);events=[]
  def invalid(uc,kind,address,size,value,data):data.append({'kind':kind,'address':address,'eip':uc.reg_read(UC_X86_REG_EIP),'eax':uc.reg_read(UC_X86_REG_EAX),'eflags':uc.reg_read(UC_X86_REG_EFLAGS)});return False
  u.hook_add(unicorn.UC_HOOK_MEM_INVALID,invalid,events)
  try:
   if not remove:
    # Prevent Unicorn's translator from fetching the next page before retiring
    # the last instruction of this page. No byte of this guard is executed.
    u.mem_map(0x2000,4096);u.mem_write(0x2000,b'\xcc');u.emu_start(0x1ffe,0x2000,count=1);u.mem_unmap(0x2000,4096);u.ctl_remove_cache(0x1000,0x3000)
   u.emu_start(0x2000,0x2002,count=1)
  except unicorn.UcError:pass
  outputs.append(events)
 a,b=outputs;assert len(a)==len(b)==1 and a[0]['eip']==b[0]['eip']==0x2000 and a[0]['eax']!=b[0]['eax'];return {'original':a,'remove_pair':b}
def stack_case(value,flags):
 # Identical explicit read EIP; prefix-to-join transitions are driven by the
 # harness so code layout is not asserted by this regression.
 full=bytes.fromhex('9c86c4c1c01086c49d');shared=full[:-1];outputs=[]
 for raw in[full,shared]:
  u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x1000,4096);u.mem_map(0x8000,4096);u.mem_write(0x1000,raw);u.mem_write(0x1800,b'\x8b\x1f');u.reg_write(UC_X86_REG_EAX,value);u.reg_write(UC_X86_REG_ESP,0x8800);u.reg_write(UC_X86_REG_EDI,0x20000);u.reg_write(UC_X86_REG_EFLAGS,flags);events=[]
  def invalid(uc,kind,address,size,v,data):data.append({'kind':kind,'address':address,'eip':uc.reg_read(UC_X86_REG_EIP),'eax':uc.reg_read(UC_X86_REG_EAX),'esp':uc.reg_read(UC_X86_REG_ESP),'eflags':uc.reg_read(UC_X86_REG_EFLAGS),'saved_stack_bytes':bytes(uc.mem_read(0x87fc,4)).hex()});return False
  u.hook_add(unicorn.UC_HOOK_MEM_INVALID,invalid,events);u.emu_start(0x1000,0x1000+len(raw),count=16)
  try:u.emu_start(0x1800,0x1802,count=1)
  except unicorn.UcError:pass
  outputs.append(events)
 a,b=outputs;assert len(a)==len(b)==1 and a[0]['eip']==b[0]['eip']==0x1800 and a[0]['esp']==b[0]['esp']+4 and a[0]['eax']==b[0]['eax'];return {'input_eax':value,'input_flags':flags,'old_per_operation_save_restore':a,'shared_save_without_restore_before_fault':b}
cases=[stack_case(v,f)for v in[0,1,0xffffffff,0x12345678,0x80000000,0x55aa33cc]for f in[0x202,0xad7,0x602]]
report={'fetch_counterexamples':[{'identity':'BSWAP EAX; BSWAP EAX cancellation','reference_cpu':'486 native semantics','case':fetch_case(bytes.fromhex('0fc8'))},{'identity':'NOT EAX; NOT EAX double negation','reference_cpu':'386-compatible instructions','case':fetch_case(bytes.fromhex('f7d0'))}],'shared_flags_stack_counterexamples':cases,'scope':'Synthetic regression fixtures, not additional real Windows candidate sites. Fetch tests execute the first instruction in isolation with an unexecuted temporary translation guard page, then unmap that page and force a fetch fault at the second instruction boundary. This avoids Unicorn prematurely fetching the next page during translation. The same fault EIP exposes different EAX. Stack tests show why sharing saved EFLAGS across a faulting access changes ESP. Invalid-memory hook captures pre-handler state; IDT/CR2/error-code delivery and actual #SS/#GP segment faults are not emulated here.'}
(OUT/'machine/fetch-and-stack-regressions.json').write_text(json.dumps(report,indent=2));print('Confirmed code-fetch counterexamples: 2; shared-flags stack counterexamples:',len(cases),flush=True)
