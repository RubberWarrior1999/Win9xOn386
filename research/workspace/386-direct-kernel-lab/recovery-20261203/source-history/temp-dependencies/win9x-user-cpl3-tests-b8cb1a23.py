from pathlib import Path
import importlib.util,json,random,struct,sys,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'user-cas-review'
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
from unicorn import UC_HOOK_INTR,UC_HOOK_CODE
from unicorn.x86_const import *
BASE=0x1000000;SP=0x208000;END=0x50000000
def descriptor(access):return struct.pack('<II',0xffff,(access<<8)|(0xf<<16)|(0xc<<20))
class CPU:
 def __init__(self,image=b'',base=BASE):
  self.u=lab.Uc(lab.UC_ARCH_X86,lab.UC_MODE_32);u=self.u;self.base=base
  u.mem_map(base,(max(len(image),4096)+4095)&~4095)
  if image:u.mem_write(base,image)
  u.mem_map(0x200000,0x10000);u.mem_map(0x600000,0x20000);u.mem_map(END,4096)
  g=bytes(8)+descriptor(0x9a)+descriptor(0x92)+descriptor(0xfa)+descriptor(0xf2)
  u.mem_write(0x600000,g);u.reg_write(UC_X86_REG_GDTR,(0,0x600000,len(g)-1,0));u.reg_write(UC_X86_REG_CS,8);u.reg_write(UC_X86_REG_SS,0x10)
  for r in [UC_X86_REG_DS,UC_X86_REG_ES,UC_X86_REG_FS,UC_X86_REG_GS]:u.reg_write(r,0x23)
  u.reg_write(UC_X86_REG_ESP,0x209000);u.mem_write(0x209000,struct.pack('<5I',0x610100,0x1b,0x202,SP,0x23));u.mem_write(0x610000,b'\xcf');u.mem_write(0x610100,b'\x90')
  u.emu_start(0x610000,0x610101,count=5);assert u.reg_read(UC_X86_REG_CS)==0x1b and u.reg_read(UC_X86_REG_SS)==0x23
  self.events=[];self.config={};self.attempts=0;self.injection=False;self.route=[]
  def interrupt(uc,no,_):self.events.append(no);uc.emu_stop()
  def code(uc,address,size,_):
   assert uc.reg_read(UC_X86_REG_CS)&3==3
   cfg=self.config;raw=bytes(uc.mem_read(address,size))
   if not cfg:return
   profile=cfg['profile'];name,idbit,acbit,signature=profile
   if address==cfg.get('fallback'):self.route.append('fallback')
   if address==cfg.get('native'):self.route.append('native')
   if raw==b'\x9d'and cfg['gated']:
    sp=uc.reg_read(UC_X86_REG_ESP);v=int.from_bytes(uc.mem_read(sp,4),'little')
    if not idbit:v&=~0x200000
    if not acbit:v&=~0x40000
    uc.mem_write(sp,v.to_bytes(4,'little'))
   if raw==b'\x0f\xa2'and cfg['gated']:
    assert idbit,'Unavailable CPUID reached'
    leaf=uc.reg_read(UC_X86_REG_EAX);uc.reg_write(UC_X86_REG_EAX,1 if leaf==0 else signature)
    for r in [UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:uc.reg_write(r,0xcccccccc)
    uc.reg_write(UC_X86_REG_EIP,address+size)
   i=next(lab.MD.disasm(raw,address))
   if cfg['gated']and name=='386':assert not any(k in i.mnemonic for k in ['cmpxchg','xadd','bswap'])
   assert i.mnemonic not in ['cli','sti','hlt'],'Privileged instruction in user replacement'
   if any(k in i.mnemonic for k in ['cmpxchg','xadd'])or i.mnemonic in ['xchg','lock add','lock inc','lock dec','lock sub','lock and','lock or','lock xor','lock not','lock neg','lock bts','lock btr','lock btc']:
    # XCHG in selector never occurs, but ignore unrelated register exchanges.
    if i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_MEM:
     self.attempts+=1
     if cfg.get('inject')and not self.injection and uc.reg_read(UC_X86_REG_EFLAGS)&0x200:
      p=cfg['pointer'];old=int.from_bytes(uc.mem_read(p,4),'little');uc.mem_write(p,struct.pack('<I',(old+7)&0xffffffff));self.injection=True
  u.hook_add(UC_HOOK_INTR,interrupt);u.hook_add(UC_HOOK_CODE,code)
 def run(self,start,stop,old,value,flags,profile,gated=False,site=None,align=0,inject=False,helper=False):
  u=self.u;self.events=[];self.route=[];self.attempts=0;self.injection=False;ptr=0x200000+align
  self.config={'profile':profile,'gated':gated,'pointer':ptr,'inject':inject}
  if site:self.config.update(fallback=self.base+site['fallback_rva'],native=self.base+site['native_rva'])
  initial=[value,ptr,0x76543210,0x12345678,0x31415926,0x87654321,0x202000,SP]
  for r,v in zip(lab.REG,initial):u.reg_write(r,v)
  u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(0x200000,b'\xa5'*32);u.mem_write(ptr,struct.pack('<I',old))
  u.mem_write(SP,struct.pack('<4I',END,ptr,value,0x13579bdf))
  u.emu_start(start,stop,count=400)
  assert not self.events,(self.events,hex(u.reg_read(UC_X86_REG_EIP)))
  assert u.reg_read(UC_X86_REG_EIP)==stop
  assert u.reg_read(UC_X86_REG_CS)==0x1b and u.reg_read(UC_X86_REG_SS)==0x23
  if gated:assert self.route==['fallback'if profile[0]=='386'else'native'],self.route
  return ([u.reg_read(r)for r in lab.REG],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(0x200000,32)),bytes(u.mem_read(SP,16)))

controls=[]
for name,op in [('CLI',b'\xfa'),('STI',b'\xfb'),('HLT',b'\xf4')]:
 c=CPU();c.u.mem_write(BASE,op);c.u.emu_start(BASE,BASE+1,count=2);assert c.events==[13],(name,c.events)
 controls.append({'instruction':name,'CPL':3,'IOPL':0,'exception':13})
c=CPU();c.u.reg_write(UC_X86_REG_ESP,SP);c.u.reg_write(UC_X86_REG_EFLAGS,0x202);c.u.mem_write(SP,struct.pack('<I',2));c.u.mem_write(BASE,b'\x9d');c.u.emu_start(BASE,BASE+1,count=2)
assert c.u.reg_read(UC_X86_REG_EFLAGS)&0x200 and not c.events
controls.append({'instruction':'POPFD attempting to clear IF','CPL':3,'IOPL':0,'IF_remains_set':True})

profiles=[('386',False,False,0),('486 no CPUID',False,True,0),('486 CPUID',True,True,0x400),('Pentium',True,True,0x500)]
edges=[0,1,0xf,0x10,0x7fffffff,0x80000000,0xfffffffe,0xffffffff]
rawrows=json.loads((P/'full-audit/instruction-candidates.json').read_text());v2=json.loads((R/'386-cpuid-dispatch-v2/PE-build.json').read_text());r2=json.loads((P/'r2/PE/build.json').read_text())
targets=[]
for system,entry in [('98se',0x1448),('me',0x1860)]:
 rec=next(r for r in v2 if r['system']==system and r['file']=='MSJAVA.DLL');row=next(r for r in rawrows if r['system']==system and r['name']=='msjava.dll');site=next(s for s in rec['sites']if s['entry_rva']==entry)
 targets.append((system,'MSJAVA.DLL','CMPXCHG to XCHG',row['path'],rec['output'],site,True))
for system in ['98fe','98se','me']:
 rec=next(r for r in r2 if r['system']==system and r['file'].lower()=='wbemcomn.dll');row=next(r for r in rawrows if r['system']==system and r['name']=='wbemcomn.dll');site=rec['sites'][0]
 targets.append((system,'WBEMCOMN.DLL','XADD to LOCK ADD, not a CMPXCHG conversion',row['path'],rec['output'],site,False))
actual=[];total=0
for system,name,kind,orig,patched,site,helper in targets:
 p=lab.pefile.PE(orig);q=lab.pefile.PE(patched);a=CPU(p.get_memory_mapped_image());b=CPU(q.get_memory_mapped_image());count=0;forced=0
 for old in edges:
  for val in edges:
   for flags in [0x202,0xcd7]:
    for profile in profiles:
     for align in [0,1,2,3]:
      for inject in [False,True]:
       start=BASE+site['entry_rva'];stop=END if helper else BASE+site['resume_rva']
       x=a.run(start,stop,old,val,flags,profile,False,align=align,inject=inject,helper=helper)
       y=b.run(start,stop,old,val,flags,profile,True,site,align,inject,helper)
       assert x==y,(system,name,old,val,flags,profile,align,inject,x,y)
       if inject and flags&0x200 and helper:
        assert a.attempts==2 and b.attempts==(1 if profile[0]=='386' else 2),(a.attempts,b.attempts)
        forced+=1
       count+=1
 actual.append({'system':system,'file':name,'operation':kind,'source_sha256':lab.sha(Path(orig).read_bytes()),'output_sha256':lab.sha(Path(patched).read_bytes()),'comparisons':count,'forced_retry_comparisons':forced})
 total+=count;print('CPL3 actual passed',system,name,count,flush=True)

ops=[('inc edx','lock inc dword ptr [ecx]'),('dec edx','lock dec dword ptr [ecx]'),('add edx,7','lock add dword ptr [ecx],7'),('sub edx,7','lock sub dword ptr [ecx],7'),('and edx,0xffffffdf','lock and dword ptr [ecx],0xffffffdf'),('or edx,0x20','lock or dword ptr [ecx],0x20'),('xor edx,0x20','lock xor dword ptr [ecx],0x20'),('not edx','lock not dword ptr [ecx]'),('neg edx','lock neg dword ptr [ecx]'),('bts edx,5','lock bts dword ptr [ecx],5'),('btr edx,5','lock btr dword ptr [ecx],5'),('btc edx,5','lock btc dword ptr [ecx],5')]
template=[];rng=random.Random(386);values=edges+[rng.getrandbits(32)for _ in range(64)]
for original,replacement in ops:
 native=lab.asm('mov eax,[ecx];retry:mov edx,eax;'+original+';lock cmpxchg [ecx],edx;jne retry;xor eax,eax;xor edx,edx;ret',BASE)
 new=lab.asm(replacement+';xor eax,eax;xor edx,edx;ret',BASE)
 a=CPU(native);b=CPU(new);count=0
 for old in values:
  for flags in [0x202,0xcd7]:
   for inject in [False,True]:
    x=a.run(BASE,END,old,0x87654321,flags,profiles[0],False,inject=inject)
    y=b.run(BASE,END,old,0x87654321,flags,profiles[0],False,inject=inject)
    assert x==y,(original,old,flags,inject,x,y);count+=1
 template.append({'transform':original,'replacement':replacement,'comparisons':count,'scope':'synthetic dead-result loop; not an additional patched Windows site'})
result={'CPL':3,'IOPL':0,'entry':'IRETD through DPL3 code/data descriptors; not just CS label assignment',
        'privilege_controls':controls,'actual_binary_comparisons':total,'actual_files':actual,'template_comparisons':sum(x['comparisons']for x in template),'templates':template,
        'scope':'Actual user-mode selectors and direct replacements plus synthetic loop templates in protected ring 3. IRQ interference is modeled as a context-preserving RAM update before the atomic operation, only when IF=1. No Windows exception dispatcher or complete guest boot is emulated.'}
(O/'CPL3-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'actual':total,'templates':result['template_comparisons']}),flush=True)
