"""Compare loaded PE selections with actual CPU detection scaffold and modeled flag availability.
No PE is persisted. Run python -B pairs.py. All intervals USE32; no Win32/driver API emulation."""
from scan import *
import unicorn as U
from unicorn.x86_const import *
regs=(UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP,UC_X86_REG_EFLAGS,UC_X86_REG_EIP)
SP=0x50000800;BP=0x60000800
cpu={'386':(0,0,0),'486':(0,1,0),'486id':(1,1,0x400),'586':(1,1,0x500)}
def flatten(u):return tuple(u.reg_read(i) for i in regs)
def restore(u,values):
 for k,v in zip(regs,values):u.reg_write(k,v)
def relocate(pe,base):
 data=bytearray(pe.get_memory_mapped_image());delta=base-pe.OPTIONAL_HEADER.ImageBase
 for bl in pe.DIRECTORY_ENTRY_BASERELOC:
  for e in bl.entries:
   if e.type:assert e.type==3;data[e.rva:e.rva+4]=mov(int.from_bytes(data[e.rva:e.rva+4],'little')+delta)
 return bytes(data)
class Run:
 def __init__(self,model,pe,base,profile,do_init=True):
  self.model=model;self.pe=pe;self.base=base;self.profile=profile
  self.id,self.ac,self.sig=cpu[profile]
  self.u=u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32)
  image=relocate(pe,base);length=(len(image)+4095)&~4095
  u.mem_map(base,length);u.mem_write(base,image)
  for page in [SP&~4095,BP&~4095]:u.mem_map(page,4096)
  self.log=[];self.access=[];self.fault=[]
  u.hook_add(U.UC_HOOK_CODE,self.code)
  u.hook_add(U.UC_HOOK_MEM_WRITE|U.UC_HOOK_MEM_READ,self.memory)
  u.hook_add(U.UC_HOOK_MEM_INVALID,self.invalid)
  start=(0x43214321,0x3456,0xabcdef,0x12233344,0x12345678,0xabc,BP,SP,0x602)
  restore(u,start)
  if do_init:
   u.emu_start(base+model['init'],base+model['old_init'],count=2048)
   assert flatten(u)==(*start,base+model['old_init'])
  for s in model['sites']:
   a=s['entry']
   expected=bytes.fromhex(s['new_entry']) if (profile=='386' and do_init) else jmp(a,s['guard'])
   assert bytes(u.mem_read(base+a,5))==expected
  self.init_log=list(self.log);self.init_access=list(self.access)
  u.mem_protect(base,length,U.UC_PROT_READ|U.UC_PROT_EXEC)
 def code(self,u,pc,size,_):
  op=bytes(u.mem_read(pc,size));self.log.append(pc-self.base)
  if op==b'\x9d':
   sp=u.reg_read(UC_X86_REG_ESP)
   flags=int.from_bytes(u.mem_read(sp,4),'little')
   if not self.id:flags &=~0x200000
   if not self.ac:flags &=~0x40000
   # The flag-availability model agrees with R6's POPFD harness.
   u.mem_write(sp,mov(flags))
  if op==b'\x0f\xa2':
   assert self.id
   leaf=u.reg_read(UC_X86_REG_EAX)
   u.reg_write(UC_X86_REG_EAX,1 if leaf==0 else self.sig)
   for r in regs[1:4]:u.reg_write(r,0xcccccccc)
   u.reg_write(UC_X86_REG_EIP,pc+2)
  if self.profile=='386':assert op[:1]!=b'\x0f' or op[1] not in [0xc0,0xc1,0xb0,0xb1,*range(0xc8,0xd0)]
 def memory(self,u,access,a,n,v,_):
  self.access.append((u.reg_read(UC_X86_REG_EIP)-self.base,access,a,n,v&((1<<(8*n))-1) if access==U.UC_MEM_WRITE else None))
 def invalid(self,u,access,a,n,v,_):
  self.fault.append((u.reg_read(UC_X86_REG_EIP)-self.base,access,a,n,flatten(u)));return False
 def begin(self,site,value,flags,chain=False,mode='ok'):
  u=self.u
  u.mem_write(SP-0x100,bytes(range(256)))
  u.mem_write(BP-128,bytes(range(256)))
  d=int.from_bytes(bytes.fromhex(site['original_span'])[2:3],'little',signed=True)
  addr=BP+d;u.mem_write(addr,mov(value))
  initial=(value,0x98765432,0x12345678,0x100004,0x1020908,0xfedcba98,BP,SP,flags)
  restore(u,initial)
  self.log=[];self.access=[];self.fault=[]
  a=site['chain']['start'] if chain else site['entry']
  if mode=='input':u.mem_protect(BP&~4095,4096,U.UC_PROT_NONE)
  if mode=='stack':u.mem_protect(SP&~4095,4096,U.UC_PROT_READ)
  if mode=='slot':u.mem_protect(BP&~4095,4096,U.UC_PROT_READ)
  return a
 def run(self,site,value,flags,chain=False,mode='ok'):
  a=self.begin(site,value,flags,chain,mode)
  u=self.u;stop=self.base+site['final']
  try:u.emu_start(self.base+a,stop,count=150)
  except U.UcError:
   if not self.fault or mode=='ok':raise
   assert self.fault[-1][1]==(U.UC_MEM_READ_PROT if mode=='input' else U.UC_MEM_WRITE_PROT)
   u.mem_protect(self.fault[-1][2]&~4095,4096,U.UC_PROT_ALL)
   restore(u,self.fault[-1][-1])
   u.emu_start(self.base+self.fault[-1][0],stop,count=150)
  assert flatten(u)[-1]==stop
  assert len(self.fault)==int(mode!='ok')
  got=flatten(u);rev=lambda x:int.from_bytes(mov(x),'big')
  expected=rev(value) if not chain else rev(rev(value)+0x1020908)
  assert got[0]==expected and got[1:8]==(0x98765432,0x12345678,0x100004,0x1020908,0xfedcba98,BP,SP),(got,expected)
  if not chain:assert got[8]==flags
  return got,list(self.access),bytes(u.mem_read(BP-128,256)),bytes(u.mem_read(SP-256,256)),list(self.fault)
def check(r,orig,candidate):
 row=dict(os=r['os'],normal=0,chain=0,init_pairs=0,negative=[],fault_restart=0,by_cpu={})
 for base in [0x1000000,0x11230000]:
  for profile in cpu:
   x,y=[Run(r,p,base,profile) for p in [orig,candidate]]
   assert x.init_log==y.init_log and x.init_access==y.init_access
   row['init_pairs']+=1
   q=row['by_cpu'].setdefault(profile,dict(normal=0,chain=0,retired_delta=0))
   for s in r['sites']:
    edges=int(s['resume']!=s['final'])
    for chain in ([False,True] if s['chain'] else [False]):
     for v in [0,0x000000ff,0x12345678,0x80000000,0xffffffff]:
      for flags in [2,0x202,0xed7]:
       left=x.run(s,v,flags,chain);right=y.run(s,v,flags,chain)
       assert left==right,(r['os'],profile,s,chain,v,flags)
       delta=(edges+int(chain)) if profile=='386' else 0
       assert len(x.log)-len(y.log)==delta and ([a for a in x.log if a not in {s['resume'],s['entry']}] if profile=='386' and chain else [a for a in x.log if a!=s['resume']] if profile=='386' else x.log)==y.log
       assert (s['fallback'] in x.log)==(profile=='386') and (s['native'] in x.log)==(profile!='386')
       k='chain' if chain else 'normal'
       row[k]+=1;q[k]+=1;q['retired_delta']+=delta
     if profile=='386' and edges:
      for kind in (['slot','stack'] if chain else ['input','stack']):
       left=x.run(s,0x01020304,0xed7,chain,kind);right=y.run(s,0x01020304,0xed7,chain,kind)
       assert left==right
       row['fault_restart']+=1
  # Before initialization or after initialization failure the chain shortcut
  # would omit a selector, including real temporary stack traffic.
  x,y=[Run(r,p,base,'386',False) for p in [orig,candidate]]
  s=next(z for z in r['sites'] if z['chain'])
  l=x.run(s,0xaaaaaaaa,0x602,True);rr=y.run(s,0xaaaaaaaa,0x602,True)
  assert l[0]==rr[0] and l[1]!=rr[1] and s['guard'] in x.log and s['guard'] not in y.log
  row['negative'].append(dict(case='preinit_link_observable_stack_difference',base=hex(base),original_events=len(l[1]),alternative_events=len(rr[1]),second_guard=hex(s['guard'])))
 return row
if __name__=='__main__':
 rows=[]
 for r,p1,p2 in models():
  result=check(r,p1,p2)
  print(result,flush=True);rows.append(result)
 (O/'pairs.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
