from pathlib import Path
import importlib.util,json,struct,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r4'
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
from unicorn import UC_HOOK_CODE,UC_HOOK_INTR
from unicorn.x86_const import *
DATA=0x200000;SP=0x208000;HELP=0x300000;END=0x50000000
profiles=[('386',False,False,0),('486 no CPUID',False,True,0),('486 CPUID',True,True,0x400),('Pentium',True,True,0x500)]
edges=[0,1,0xf,0x10,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]
helper=bytes.fromhex('8b4424040fb111c20400')
class TestCPU:
 def __init__(self,path,base,gated):
  self.p=lab.pefile.PE(str(path));self.base=base;self.delta=base-self.p.OPTIONAL_HEADER.ImageBase
  image=self.p.get_memory_mapped_image(ImageBase=base);u=self.u=lab.Uc(lab.UC_ARCH_X86,lab.UC_MODE_32);u.mem_map(base,(len(image)+4095)&~4095);u.mem_write(base,image)
  u.mem_map(DATA,0x10000);u.mem_map(HELP,4096);u.mem_write(HELP,helper);u.mem_map(END,4096);u.mem_map(0x600000,4096)
  desc=lambda a:struct.pack('<II',0xffff,(a<<8)|(0xf<<16)|(0xc<<20))
  g=bytes(8)+desc(0x9a)+desc(0x92);u.mem_write(0x600000,g);u.reg_write(UC_X86_REG_GDTR,(0,0x600000,len(g)-1,0));u.reg_write(UC_X86_REG_CS,8)
  for r in [UC_X86_REG_SS,UC_X86_REG_DS,UC_X86_REG_ES]:u.reg_write(r,0x10)
  self.gated=gated;self.events=[];self.config={};self.routes=[];self.injected=False;self.atomics=0
  def intr(u,n,_):self.events.append(n);u.emu_stop()
  def hook(u,a,n,_):
   cfg=self.config;assert u.reg_read(UC_X86_REG_CS)&3==0
   raw=bytes(u.mem_read(a,n));name,idbit,acbit,sig=cfg['profile']
   if a==cfg['fallback']:self.routes.append('fallback')
   if a==cfg['native']:self.routes.append('native')
   if self.gated and raw==b'\x9d':
    sp=u.reg_read(UC_X86_REG_ESP);v=int.from_bytes(u.mem_read(sp,4),'little')
    if not idbit:v&=~0x200000
    if not acbit:v&=~0x40000
    u.mem_write(sp,struct.pack('<I',v))
   if self.gated and raw==b'\x0f\xa2':
    assert idbit;leaf=u.reg_read(UC_X86_REG_EAX);u.reg_write(UC_X86_REG_EAX,1 if leaf==0 else sig)
    for reg in [UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:u.reg_write(reg,0xcccccccc)
    u.reg_write(UC_X86_REG_EIP,a+n);return
   i=next(lab.MD.disasm(raw,a))
   if self.gated and name=='386':assert not any(k in i.mnemonic for k in ['cmpxchg','xadd','bswap']),i.mnemonic
   atomic='cmpxchg'in i.mnemonic or i.mnemonic in ['lock add','lock sub','lock and','lock or']
   if atomic:self.atomics+=1
   # Same modeled interrupt at each path's serialization point: immediately
   # before native CAS, or just before CLI on a protected 386 alternative.
   if cfg['inject']and not self.injected and u.reg_read(UC_X86_REG_EFLAGS)&0x200 and(atomic or i.mnemonic=='cli'):
    ptr=cfg['ptr'];old=int.from_bytes(u.mem_read(ptr,4),'little');u.mem_write(ptr,struct.pack('<I',(old+7)&0xffffffff));self.injected=True
  u.hook_add(UC_HOOK_INTR,intr);u.hook_add(UC_HOOK_CODE,hook)
 def run(self,site,old,operand,flags,profile,align,inject):
  u=self.u;self.events=[];self.routes=[];self.injected=False;self.atomics=0
  ptr=site.get('new_absolute_pointer',DATA+0x100+align)+(self.delta if site.get('new_absolute_pointer')else 0)
  self.config={'profile':profile,'ptr':ptr,'inject':inject,'fallback':self.base+site['fallback_rva'],'native':self.base+site['native_rva']}
  u.mem_write(DATA,b'\xa5'*0x2000);u.mem_write(SP,b'\xa5'*64);u.mem_write(ptr,struct.pack('<I',old))
  initial=[0x11223344,DATA+0x400,0x76543210,DATA+0x100+align,DATA+0xc00,DATA+0x800,DATA+0x2000,SP]
  if site['file']=='acpi.sys':initial[0]=old;initial[3]=operand
  elif site['file']=='ks.sys':
   for off in [0x50,0x60]:u.mem_write(DATA+0x400+off,struct.pack('<I',operand))
   u.mem_write(DATA+0xc20,struct.pack('<I',DATA+0x1000))
   for off in [0x20,0x24]:u.mem_write(DATA+0x1000+off,struct.pack('<I',operand))
   u.mem_write(DATA+0x830,struct.pack('<I',operand));u.mem_write(SP+0x14,struct.pack('<I',DATA+0x400))
   if site.get('register_call'):
    initial[5]=HELP
    for off in [0x10,0x14]:u.mem_write(DATA+0x2000+off,struct.pack('<I',operand))
  else:initial[5]=ptr;initial[3]=operand;u.mem_write(SP+0x10,struct.pack('<I',operand))
  for r,v in zip(lab.REG,initial):u.reg_write(r,v)
  u.reg_write(UC_X86_REG_EFLAGS,flags)
  # The imported fastcall implementation has been verified against each
  # original NTKERN export in helper-source-proof.json.
  u.mem_write(site['iat_original']+self.delta,struct.pack('<I',HELP))
  u.emu_start(self.base+site['head'],self.base+site['resume'],count=500)
  assert not self.events,(site['file'],site['head'],self.events)
  assert u.reg_read(UC_X86_REG_EIP)==self.base+site['resume']
  if self.gated:
   expected='fallback'if profile[0]=='386'else'native';assert self.routes and all(x==expected for x in self.routes),self.routes
  return([u.reg_read(r)for r in lab.REG],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(ptr,16)),bytes(u.mem_read(SP,32)),bytes(u.mem_read(DATA+0x1ffc,4)))

inventory=json.loads((P/'full-audit/instruction-candidates.json').read_text());proof=[]
for sy,at in [('98fe',0xdf3d),('98se',0xe2c5),('me',0xee40)]:
 row=next(x for x in inventory if x['system']==sy and x['name']=='ntkern.vxd');b=Path(row['path']).read_bytes();h=int.from_bytes(b[60:64],'little');obj=lab.LEObject(b,h,0);actual=obj.read(at,len(helper));assert actual==helper
 proof.append({'system':sy,'source':row['path'],'sha256':row['sha256'],'object':1,'helper_offset':hex(at),'bytes':actual.hex(),'contract':'ECX pointer, EDX desired, stack comparand; EAX old return, RET 4; ECX/EDX preserved'})
(O/'helper-source-proof.json').write_text(json.dumps(proof,indent=2))
results=[]
for rec in json.loads((O/'build.json').read_text()):
 engines=[(base,TestCPU(rec['source'],base,False),TestCPU(rec['output'],base,True))for base in [0x10000,0x1000000]]
 for rawsite in rec['sites']:
  site={**rawsite,'source':rec['source']};count=0;forced=0
  for base,a,b in engines:
   for old in edges:
    for operand in edges:
     for flags in [0x202,0xcd7]:
      for profile in profiles:
       for align in range(4):
        for inject in [False,True]:
         x=a.run(site,old,operand,flags,profile,align,inject);y=b.run(site,old,operand,flags,profile,align,inject)
         assert x==y,(rec['system'],rec['file'],hex(site['head']),base,old,operand,flags,profile,align,inject,x,y)
         if inject and flags&0x200:assert a.injected and b.injected and a.atomics>=2;forced+=1
         count+=1
  results.append({'system':rec['system'],'file':rec['file'],'head':hex(site['head']),'call':hex(site['call']),'operation':site['operation'],'comparisons':count,'forced_interference_cases':forced,'CPL':0,'all_GPR_EFLAGS_target_live_stack_and_ACPI_local_match':True})
  print(rec['system'],rec['file'],hex(site['head']),count,flush=True)
result={'actual_loop_comparisons':sum(x['comparisons']for x in results),'loops':results,'profiles':[x[0]for x in profiles],'image_bases':['0x10000','0x1000000'],'IF_cases':[True,False],'scope':'Original PE loop bytes and hash-verified actual NTKERN fastcall helper versus patched PE images through the original continuation; full registers, EFLAGS, target memory, live stack and ACPI saved local. Context-preserving IRQ update at serialization boundary only when IF=1. UP ordinary non-faulting RAM; no SMP, NMI, MMIO or complete Windows guest proof.','failures':[]}
(O/'tests.json').write_text(json.dumps(result,indent=2));print('PASSED',result['actual_loop_comparisons'],flush=True)
