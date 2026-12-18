"""Remove selector1577 stub; initialize explicit small cache-list fixtures."""
from vcache_composition_fixture import Provider,BASE,UC_X86_REG_ESP,UC_X86_REG_EIP,UC_X86_REG_ECX,UC_X86_REG_ESI,UC_X86_REG_EFLAGS
class ListProvider(Provider):
 def __init__(self,u,scenario):
  self.selector_entries=0;self.fallback_cuts=0;self.IF_windows=[];super().__init__(u,scenario)
  first=0x59f000 if scenario=='provider_below_range' else 0x6a0000 if scenario=='provider_above_range' else 0x5a1000
  self.nodes=[] if scenario.startswith('fallback_') else [first,0x5a2000,0x5a3000,0x5a4000]
  assert len(self.nodes)==len(set(self.nodes))
  for i,a in enumerate(self.nodes):u.mem_map(a,4096);self.put(a+0x100,self.nodes[i+1] if i+1<len(self.nodes) else 0)
  self.put(BASE+0xc14,len(self.nodes));self.put(BASE+0xc18,self.nodes[0] if self.nodes else 0);self.put(BASE+0xb94,0)
 def hook(self,uc,pc,size,user):
  if pc==BASE+0x1577:
   self.selector_entries+=1;self.events.append(dict(real_helper='1577',free_count=self.get(BASE+0xc14),head=hex(self.get(BASE+0xc18))))
   return # Original list traversal/count/head updates execute normally.
  if pc==BASE+0x12d4:
   assert self.scenario in ['fallback_success','fallback_failure'],'Unknown callback path remains fail-closed'
   self.fallback_cuts+=1;success=self.scenario=='fallback_success';p=uc.reg_read(UC_X86_REG_ESP)
   uc.reg_write(UC_X86_REG_ESI,0x5a1000 if success else 0);uc.reg_write(UC_X86_REG_EFLAGS,(uc.reg_read(UC_X86_REG_EFLAGS)&~1)|(0 if success else 1))
   uc.reg_write(UC_X86_REG_EIP,self.get(p));uc.reg_write(UC_X86_REG_ESP,p+4)
   self.events.append(dict(cut='12D4 fallback callback',success=success));return
  if pc==BASE+0x15c7:self.IF_windows.append(dict(IF=bool(uc.reg_read(UC_X86_REG_EFLAGS)&0x200),busy=self.get(BASE+0xc30)))
  super().hook(uc,pc,size,user)
 def summary(self):
  return dict(**super().summary(),actual_selector_entries=self.selector_entries,free_count=self.get(BASE+0xc14),head=hex(self.get(BASE+0xc18)),
              fallback_callback_cuts=self.fallback_cuts,interrupt_enabled_windows=self.IF_windows)
