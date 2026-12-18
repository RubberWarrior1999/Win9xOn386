"""Actual selector1577 with bounded list/threshold/flags cases, no Windows claim."""
from pathlib import Path
import sys,json,struct,datetime
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
from vcache_list_fixture import ListProvider
from vcache_composition_fixture import BASE,U,UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP,UC_X86_REG_EIP,UC_X86_REG_EFLAGS
cases=[('empty',0,0,False),('one_pop',1,0,False),('minimum_blocks',1,1,False),('two_to_minimum',2,1,False),
 ('negative_client_adjusts_test',1,1,True),('zero_not_rescued_by_client',0,0,True),('signed_negative_count',0x80000000,0,False),('inconsistent_head_zero',1,0,False)]
rows=[]
for name,count,minimum,negative_client in cases:
 for flags in [2,0x202,0x402,0x602]:
  u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(0x3000000,0x10000);p=ListProvider(u,'success')
  p.put(BASE+0xc14,count);p.put(BASE+0xb94,minimum)
  head=0 if name in ['empty','zero_not_rescued_by_client','inconsistent_head_zero'] else p.nodes[0];p.put(BASE+0xc18,head)
  sp=0x3008000;stop=0x3001000;p.put(sp,stop);client=0x3002000 if negative_client else 0
  if client:p.put(client+8,0xffffffff)
  for reg,value in [(UC_X86_REG_EAX,0x11223344),(UC_X86_REG_EDX,client),(UC_X86_REG_ESI,0x33445566),(UC_X86_REG_EDI,0x44556677),(UC_X86_REG_EBP,0x3009000)]:u.reg_write(reg,value)
  u.reg_write(UC_X86_REG_ESP,sp);u.reg_write(UC_X86_REG_EFLAGS,flags)
  def halt(uc,a,n,unused):
   if a==stop:uc.emu_stop()
  u.hook_add(U.UC_HOOK_CODE,halt);u.emu_start(BASE+0x1577,0,count=200)
  success=name in ['one_pop','two_to_minimum','negative_client_adjusts_test']
  assert u.reg_read(UC_X86_REG_EIP)==stop and u.reg_read(UC_X86_REG_ESP)==sp+4
  assert u.reg_read(UC_X86_REG_EAX)==0x11223344 and u.reg_read(UC_X86_REG_EDX)==client
  assert u.reg_read(UC_X86_REG_ECX)==(p.nodes[0] if success else 0)
  assert bool(u.reg_read(UC_X86_REG_EFLAGS)&1)==(not success)
  assert u.reg_read(UC_X86_REG_EFLAGS)&0x600==flags&0x600
  assert p.get(BASE+0xc14)==(count-int(success))&0xffffffff
  assert p.get(BASE+0xc18)==(p.nodes[1] if success else head)
  rows.append(dict(case=name,IF=bool(flags&0x200),DF=bool(flags&0x400),success=success,final_free_count=hex(p.get(BASE+0xc14)),head=hex(p.get(BASE+0xc18)),
   EAX_EDX_preserved=True,CF_reports_no_page=not success,invalid_invariant_fixture=name in ['signed_negative_count','inconsistent_head_zero']))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),passed=len(rows),controls=rows,real_selector='VCACHE1:1577..15BA',
 fields=dict(free_count='1:C14',head='1:C18',minimum='1:B94',node_next='+100h'),
 original_provider_passes_EDX_zero=True,
 scope='Synthetic list/state initialization; actual bytes perform pop/count/head work. Not actual Windows free-list ownership or interrupt exclusion.',
 admitted=False,Windows_or_ISO_modified=False)
(S/'VCACHE-list-selector-machine-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(passed=len(rows),selector_stub_removed=True,admitted=False)))
