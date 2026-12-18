from pathlib import Path
import json,sys,random,hashlib,collections,time
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6';A=O/'arithmetic'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import unicorn
from unicorn.x86_const import *
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
reports=[]
for f in list(A.glob('*.json'))+[A/'NE-review.json']:
 if not f.exists()or f.name in ['summary.json','PE-review.json','NE-review.json']and f!=A/'NE-review.json':continue
 x=json.loads(f.read_text());reports+=x if isinstance(x,list)else[x]
forms={}
for r in reports:
 if not isinstance(r,dict):continue
 for s in r.get('sites',[]):
  if s['safe']:forms.setdefault((s['bytes'],s['replacement'],s.get('mode',32),s['kind']),s)
rng=random.Random(38640);comparisons=0;details=[];start=time.monotonic()
for n,((oldhex,newhex,mode,kind),site)in enumerate(forms.items(),1):
 old=bytes.fromhex(oldhex);new=bytes.fromhex(newhex);assert len(old)==len(new)
 engines=[];base=0x1000
 for code in [old,new]:
  u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32 if mode==32 else unicorn.UC_MODE_16);u.mem_map(0,0x10000);u.mem_write(base,code+b'\x39\xd2');engines.append(u)
 edges=[0,1,2,3,4,5,7,8,9,15,16,31,32,63,64,127,128,255,256,32767,32768,65535,65536,0x7fffffff,0x80000000,0xffffffff]
 values=edges+[rng.getrandbits(32)for _ in range(512)]
 for value in values:
  initial=[rng.getrandbits(32)for _ in regs]
  # Cover small, sign-boundary and wrapping inputs in every participating register.
  initial=[value if j%2==0 else(value^0xa5a55a5a)for j in range(8)]
  for fl in [0x202,0xad7]:
   states=[]
   for u,code in zip(engines,[old,new]):
    for reg,v in zip(regs,initial):u.reg_write(reg,v)
    u.reg_write(UC_X86_REG_EFLAGS,fl);u.emu_start(base,base+len(code),count=8)
    first=([u.reg_read(reg)for reg in regs],u.reg_read(UC_X86_REG_EFLAGS))
    u.emu_start(base+len(code),base+len(code)+2,count=1)
    states.append((first,([u.reg_read(reg)for reg in regs],u.reg_read(UC_X86_REG_EFLAGS))))
   assert states[0][0][0]==states[1][0][0],(kind,oldhex,newhex,value,'registers')
   mask=0xffffffff^0x10 if kind=='SHL1_ADD'else 0xffffffff^0x8d5
   assert (states[0][0][1]^states[1][0][1])&mask==0,(kind,oldhex,newhex,value,'defined flags')
   assert states[0][1]==states[1][1],(kind,oldhex,newhex,value,'post-kill full state')
   comparisons+=1
 details.append({'old':oldhex,'new':newhex,'mode':mode,'kind':kind,'comparisons':len(values)*2})
 if n%25==0:print('forms',n,'/',len(forms),'comparisons',comparisons,flush=True)
result={'unique_encoding_pairs':len(forms),'input_comparisons':comparisons,'full_register_comparisons':True,'all_flags_compared_after_defined_overwrite':True,'failures':[],'seconds':time.monotonic()-start,'scope':'Instruction/short-sequence equivalence only; no claim of complete DLL/driver initialization or workload safety. AF excluded before overwrite for SHL/ADD. All status flags excluded before overwrite for IMUL alternatives.','forms':details}
(O/'arithmetic-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items()if k!='forms'}),flush=True)
