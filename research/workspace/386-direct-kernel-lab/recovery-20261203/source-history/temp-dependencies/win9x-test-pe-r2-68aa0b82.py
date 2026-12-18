from pathlib import Path
import collections,importlib.util,json,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r2/PE'
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
from unicorn import UC_HOOK_MEM_INVALID,UC_HOOK_MEM_WRITE,UC_MEM_FETCH_UNMAPPED,UC_MEM_FETCH_PROT
REG=lab.REG;SP=0x70008000;PATTERN=struct.pack('<I',0x202000)*1024
profiles=[('386',False,False,0),('486 no CPUID',False,True,0),('486 CPUID',True,True,0x400),('Pentium',True,True,0x500)]

def reloc_image(p,base):
 b=bytearray(p.get_memory_mapped_image());delta=base-p.OPTIONAL_HEADER.ImageBase
 for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[]):
  for e in bl.entries:
   if e.type==3:struct.pack_into('<I',b,e.rva,(struct.unpack_from('<I',b,e.rva)[0]+delta)&0xffffffff)
 return bytes(b)

class Runner:
 def __init__(self,p,base):
  self.u=lab.Uc(lab.UC_ARCH_X86,lab.UC_MODE_32);self.base=base;image=reloc_image(p,base)
  self.u.mem_map(base,(len(image)+4095)&~4095);self.u.mem_write(base,image)
  self.u.mem_map(0x70000000,0x10000);self.pages=set(range(base&~4095,(base+len(image)+4095)&~4095,4096))|set(range(0x70000000,0x70010000,4096))
  self.dirty={};self.writes=set();self.profile=profiles[0];self.site=None;self.visited=[];self.gated=False
  def invalid(uc,access,address,size,value,_):
   if access in [UC_MEM_FETCH_UNMAPPED,UC_MEM_FETCH_PROT]:return False
   for page in range(address&~4095,(address+size+4095)&~4095,4096):
    if page not in self.pages:uc.mem_map(page,4096);uc.mem_write(page,PATTERN);self.pages.add(page)
   return True
  def write(uc,access,address,size,value,_):
   for page in range(address&~4095,(address+size+4095)&~4095,4096):
    if page not in self.pages:uc.mem_map(page,4096);uc.mem_write(page,PATTERN);self.pages.add(page)
    if page not in self.dirty:self.dirty[page]=bytes(uc.mem_read(page,4096))
   self.writes.update(range(address,address+size))
  def code(uc,address,size,_):
   if not self.gated:return
   site=self.site;name,idbit,acbit,signature=self.profile
   if address==self.base+site['fallback_rva']:self.visited.append('fallback')
   if address==self.base+site['native_rva']:self.visited.append('native')
   op=bytes(uc.mem_read(address,size))
   if op==b'\x9d':
    sp=uc.reg_read(lab.UC_X86_REG_ESP);v=struct.unpack('<I',uc.mem_read(sp,4))[0]
    if not idbit:v&=~0x200000
    if not acbit:v&=~0x40000
    uc.mem_write(sp,struct.pack('<I',v))
   if op==b'\x0f\xa2':
    assert idbit
    leaf=uc.reg_read(lab.UC_X86_REG_EAX);uc.reg_write(lab.UC_X86_REG_EAX,1 if leaf==0 else signature)
    for r in [lab.UC_X86_REG_EBX,lab.UC_X86_REG_ECX,lab.UC_X86_REG_EDX]:uc.reg_write(r,0xcccccccc)
    uc.reg_write(lab.UC_X86_REG_EIP,address+size)
   if name=='386':
    i=next(lab.MD.disasm(op,address))
    assert not any(x in i.mnemonic for x in ['bswap','xadd','cmpxchg']),('386 unsupported',hex(address),i.mnemonic)
  self.u.hook_add(UC_HOOK_MEM_INVALID,invalid);self.u.hook_add(UC_HOOK_MEM_WRITE,write);self.u.hook_add(lab.UC_HOOK_CODE,code)
 def run(self,site,value,flags,profile,gated):
  for page,data in self.dirty.items():self.u.mem_write(page,data)
  self.dirty.clear();self.writes.clear();self.visited=[];self.profile=profile;self.site=site;self.gated=gated
  initial=[0x202000]*7+[SP]
  # Exercise non-palindromic register values while using fault-mapped ordinary
  # RAM for memory operands. This is not a device/MMIO behavior test.
  first=next(lab.MD.disasm(bytes.fromhex(site['original_span']),site['entry_rva']))
  if first.mnemonic=='bswap':initial[list(['eax','ecx','edx','ebx','esi','edi','ebp']).index(first.op_str)]=value
  else:initial[0]=value;initial[2]=0x12345678
  if site.get('change_kind','').startswith('kernel-CLI-atomic-')or site.get('change_kind')=='direct-LOCK-ADD':
   if 0x202000 not in self.pages:self.u.mem_map(0x202000,4096);self.u.mem_write(0x202000,PATTERN);self.pages.add(0x202000)
   self.u.mem_write(0x202000,struct.pack('<I',value))
  for r,v in zip(REG,initial):self.u.reg_write(r,v)
  self.u.reg_write(lab.UC_X86_REG_EFLAGS,flags)
  stop=self.base+site['resume_rva'];self.u.mem_write(SP,struct.pack('<4I',stop,0x202000,0x202000,0x202000))
  self.writes.clear()
  self.u.emu_start(self.base+site['entry_rva'],stop,count=300)
  assert self.u.reg_read(lab.UC_X86_REG_EIP)==stop,('continuation not reached',hex(self.u.reg_read(lab.UC_X86_REG_EIP)),hex(stop))
  if gated:
   expected='fallback'if profile[0]=='386'else'native'
   assert self.visited and all(x==expected for x in self.visited),self.visited
  return ([self.u.reg_read(r)for r in REG],self.u.reg_read(lab.UC_X86_REG_EFLAGS))

reports=[];failed=[];total=0
for rec in json.loads((O/'build.json').read_text()):
 old=Path(next(r['path']for r in json.loads((P/'full-audit/PE-decisions.json').read_text())if r['system']==rec['system']and r['name']==rec['file'])).read_bytes()
 p=lab.pefile.PE(data=old);q=lab.pefile.PE(rec['output']);assert q.verify_checksum()
 count=0
 try:
  for base in [0x1000000,0x10000000]:
   a=Runner(p,base);b=Runner(q,base)
   for site in rec['sites']:
    site['change_kind']=next(s['kind']for s in rec['new_changes']if s['rva']==site['entry_rva'])
    values=[0,1,2,3,0x7fffffff,0x80000003,0xffffffff,0x12345678]if site['change_kind'].startswith('kernel-CLI-atomic-')else[0x202000,0x303000,0x201000,0x12345678]
    for profile in profiles:
     for value in values:
      for flags in [0x2,0xed7]:
       x=a.run(site,value,flags,profile,False);y=b.run(site,value,flags,profile,True)
       assert x==y,('register/flags',rec['file'],hex(site['entry_rva']),profile[0],hex(value),hex(flags),x,y)
       writes=a.writes|b.writes
       for address in writes:
        if 0x70000000<=address<SP:continue # dead stack scratch below incoming ESP
        xx=bytes(a.u.mem_read(address,1));yy=bytes(b.u.mem_read(address,1))
        assert xx==yy,('memory',rec['file'],hex(site['entry_rva']),hex(address),xx,yy)
       count+=1
  reports.append({'system':rec['system'],'file':rec['file'],'sites':len(rec['sites']),'comparisons':count,'sha256':lab.sha(Path(rec['output']).read_bytes())});total+=count
  print('PE tested',rec['system'],rec['file'],count,flush=True)
 except Exception as e:
  failed.append({'system':rec['system'],'file':rec['file'],'error':repr(e),'completed_comparisons':count})
  print('PE FAILED',rec['system'],rec['file'],repr(e),flush=True)
result={'comparisons':total,'files':reports,'failures':failed,'two_load_bases':True,'profiles':[p[0]for p in profiles],
        'scope':'Actual output PE entries, guards, relocated native paths and new fallbacks versus original blocks in Unicorn; complete GPRs, EFLAGS and written live memory, dead stack scratch excluded. Fault-mapped ordinary RAM is a test fixture, not real device MMIO, SMP or Windows boot validation.'}
(O/'tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'comparisons':total,'failed_files':len(failed)}),flush=True)
if failed:raise SystemExit(1)
