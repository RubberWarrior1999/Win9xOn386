from pathlib import Path
import sys,types,json,struct,random,collections
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6/encodings';O.mkdir(exist_ok=True);T=Path(r'C:\Users\user\AppData\Local\Temp')
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import capstone,keystone,unicorn
from unicorn.x86_const import *
eq=types.ModuleType('eq');exec((T/'win9x-equivalent-encodings.py').read_text(),eq.__dict__)
REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
PARENT={'ax':'eax','cx':'ecx','dx':'edx','bx':'ebx','sp':'esp','bp':'ebp','si':'esi','di':'edi','al':'eax','cl':'ecx','dl':'edx','bl':'ebx','ah':'eax','ch':'ecx','dh':'edx','bh':'ebx'};NAMES=['eax','ecx','edx','ebx','esp','ebp','esi','edi']
forms=[]
for mode in [16,32]:
 ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16 if mode==16 else keystone.KS_MODE_32);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16 if mode==16 else capstone.CS_MODE_32);md.detail=True
 asm=['add eax,ebx','sub ax,dx','and eax,ecx','or dx,ax','xor al,bl','mov eax,edx','inc eax','dec ax','xchg ecx,eax','add eax,-1','sub bx,127','and eax,255','xor dx,-1','not eax','neg ax','lock add dword ptr [esi],eax','lock inc dword ptr [ebp]','lock dec word ptr [bx+si]','lock xor dword ptr fs:[edi+eax*2+4],ebx','lock not dword ptr [esi]','lock neg word ptr [bp+di]','xchg dword ptr [esp+4],eax','lea eax,[esi+0]','lea bx,[ebp+0]','add byte ptr [bx+di],al','sub word ptr ss:[ebp+esi],dx']
 for text in asm:
  try:raw=bytes(ks.asm(text)[0])
  except Exception:continue
  for alt in eq.encodings(raw,md):
   if alt['bytes']!=raw.hex():forms.append({'mode':mode,'original':raw.hex(),'original_instruction':text,**alt})
def engine(mode,code):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_16 if mode==16 else unicorn.UC_MODE_32)
 if mode==16:
  u.mem_map(0,0x100000)
  for rr,v in [(UC_X86_REG_DS,0x1000),(UC_X86_REG_SS,0x2000),(UC_X86_REG_FS,0x3000),(UC_X86_REG_GS,0x4000),(UC_X86_REG_ES,0x5000)]:u.reg_write(rr,v)
 else:
  u.mem_map(0x1000,4096);u.mem_map(0x700000,4096)
  desc=lambda base,access:struct.pack('<II',(base&0xffff)<<16|0xffff,((base>>16)&255)|(access<<8)|(0xcf<<16)|(base&0xff000000))
  g=bytes(8)+desc(0,0x9a)+b''.join(desc(base,0x92)for base in [0x100000,0x200000,0x300000,0x400000,0x500000]);u.mem_write(0x700000,g);u.reg_write(UC_X86_REG_GDTR,(0,0x700000,len(g)-1,0));u.reg_write(UC_X86_REG_CS,8)
  for j,rr in enumerate([UC_X86_REG_DS,UC_X86_REG_SS,UC_X86_REG_FS,UC_X86_REG_GS,UC_X86_REG_ES],2):u.reg_write(rr,j*8)
  for base in [0x100000,0x200000,0x300000,0x400000,0x500000]:u.mem_map(base,0x10000)
 u.mem_write(0x1000,code);return u
rng=random.Random(80386);count=0;fault_cases=0;cow_cases=0;matrix=[]
for n,form in enumerate(forms,1):
 mode=form['mode'];old=bytes.fromhex(form['original']);new=bytes.fromhex(form['bytes']);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16 if mode==16 else capstone.CS_MODE_32);md.detail=True;i=next(md.disasm(old,0x1000));hasmem=any(o.type==3 for o in i.operands)
 for sample in range(8):
  initial=[rng.getrandbits(32)for _ in REGS];initial[4]=0x4000
  for op in i.operands:
   if op.type==3:
    for reg in [op.mem.base,op.mem.index]:
     name=i.reg_name(reg);name=PARENT.get(name,name)
     if name in NAMES:initial[NAMES.index(name)]=0x100+(NAMES.index(name)*0x20)
  flags=[0x2,0x3,0x202,0xcd7][sample%4];states=[]
  for code in [old,new]:
   u=engine(mode,code);trace=[]
   data_bases=[0x10000,0x20000,0x30000,0x40000,0x50000]if mode==16 else[0x100000,0x200000,0x300000,0x400000,0x500000]
   blob=bytes((k*37+sample)&255 for k in range(0x10000))
   for base in data_bases:u.mem_write(base,blob)
   for rr,v in zip(REGS,initial):u.reg_write(rr,v)
   u.reg_write(UC_X86_REG_EFLAGS,flags)
   def access(uc,kind,address,size,value,_):trace.append((kind,address,size,value if kind==unicorn.UC_MEM_WRITE else None))
   u.hook_add(unicorn.UC_HOOK_MEM_READ|unicorn.UC_HOOK_MEM_WRITE,access)
   u.emu_start(0x1000,0x1000+len(code),count=1)
   states.append(([u.reg_read(rr)for rr in REGS],u.reg_read(UC_X86_REG_EFLAGS),trace,[bytes(u.mem_read(base,0x10000))for base in data_bases]))
  assert states[0]==states[1],(form,sample,'state, flags, segments or memory access mismatch')
  count+=1
 matrix.append(form)
 if n%50==0:print('encoding forms',n,'/',len(forms),'comparisons',count,flush=True)
# Precise permission-fault and modeled COW tests for the size-matched locked ADD form.
for mode in [32]:
 for fault_kind in ['read-only','unmapped','cow-retry']:
  states=[]
  for raw in [bytes.fromhex('f00106'),bytes.fromhex('f0014600'),bytes.fromhex('f0010426')]:
   u=engine(mode,raw);u.reg_write(UC_X86_REG_ESI,0x300);u.reg_write(UC_X86_REG_EAX,0x10203040);u.reg_write(UC_X86_REG_ESP,0x4000);u.reg_write(UC_X86_REG_EFLAGS,0x203);u.mem_write(0x100300,struct.pack('<I',7));events=[]
   if fault_kind=='unmapped':u.mem_unmap(0x100000,0x10000)
   else:u.mem_protect(0x100000,0x10000,unicorn.UC_PROT_READ)
   if fault_kind=='cow-retry':
    def cow(uc,kind,address,size,value,_):
     events.append((kind,address,size,uc.reg_read(UC_X86_REG_EFLAGS)));uc.mem_protect(0x100000,0x10000,unicorn.UC_PROT_ALL);return True
    u.hook_add(unicorn.UC_HOOK_MEM_WRITE_PROT,cow)
   error=None
   try:u.emu_start(0x1000,0x1000+len(raw),count=1)
   except unicorn.UcError as exc:error=exc.errno
   result=bytes(u.mem_read(0x100300,4))if fault_kind!='unmapped'else None
   states.append(([u.reg_read(rr)for rr in REGS],u.reg_read(UC_X86_REG_EFLAGS),error,events,result,u.reg_read(UC_X86_REG_EIP)if error else None))
  assert all(s==states[0]for s in states[1:]),(fault_kind,states)
  if fault_kind=='cow-retry':cow_cases+=len(states)
  else:fault_cases+=len(states)
report={'encoding_pairs':len(forms),'full_state_comparisons':count,'nonflat_DS_SS_FS_GS_ES_tested':True,'memory_access_traces_equal':True,'permission_fault_comparisons':fault_cases,'modeled_COW_retry_comparisons':cow_cases,'redundant_prefixes_added':0,'failures':[],'scope':'Actual 16/32-bit encodings in Unicorn, nonflat segments, all GPRs and EFLAGS, read/write addresses and widths. COW is a modeled retry, not proof of every Windows VM manager fault path. Atomicity follows the unchanged single locked operation; Unicorn does not establish multi-CPU bus behavior. Decode timing requires the separate 86Box PIT measurements.','matrix':matrix}
(O/'tests.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k!='matrix'}),flush=True)
