from pathlib import Path
import json,sys,random,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab/r6';D=P/'multiply/plans-v4';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import unicorn
from unicorn.x86_const import *
REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI];NAMES=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];PARENT={'ax':'eax','cx':'ecx','dx':'edx','bx':'ebx','sp':'esp','bp':'ebp','si':'esi','di':'edi'}
cases={}
for file in D.glob('*.json'):
 r=json.loads(file.read_text())
 for s in r['sites']:
  for a in s.get('alternatives',[]):cases.setdefault((s['constant'],s['destination'],s['variable_register'],s['operand_bits'],s['mode'],a['bytes']),a)
rng=random.Random(386);count=0
for number,((k,dst,src,width,mode,h),alt)in enumerate(cases.items(),1):
 raw=bytes.fromhex(h);u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_16 if mode==16 else unicorn.UC_MODE_32);u.mem_map(0,0x10000);u.mem_write(0x1000,raw+b'\x39\xd2');di=NAMES.index(PARENT.get(dst,dst));si=NAMES.index(PARENT.get(src,src));mask=(1<<width)-1
 accesses=[]
 def memory(uc,kind,addr,size,value,_):accesses.append((kind,addr,size))
 hook=u.hook_add(unicorn.UC_HOOK_MEM_READ|unicorn.UC_HOOK_MEM_WRITE,memory)
 values=[0,1,2,3,7,8,15,16,127,128,255,256,32767,32768,65535,65536,0x7fffffff,0x80000000,0xffffffff]+[rng.getrandbits(32)for _ in range(24)]
 for v in values:
  initial=[rng.getrandbits(32)for _ in REGS];initial[si]=v;expected=list(initial);low=(v*k)&mask;expected[di]=low if width==32 else(initial[di]&0xffff0000)|low
  for flags in [0x202,0xcd7]:
   u.reg_write_batch(list(zip(REGS,initial)))
   u.reg_write(UC_X86_REG_EFLAGS,flags);normalized=u.reg_read(UC_X86_REG_EFLAGS);accesses.clear()
   if raw:u.emu_start(0x1000,0x1000+len(raw),count=16)
   actual=list(u.reg_read_batch(REGS));assert actual==expected,(k,dst,src,width,mode,h,v,actual,expected)
   assert not accesses,(alt,accesses)
   assert (u.reg_read(UC_X86_REG_EFLAGS)^normalized)&~0x8d5==0,(alt,'unrelated flags')
   u.emu_start(0x1000+len(raw),0x1002+len(raw),count=1)
   assert u.reg_read(UC_X86_REG_EFLAGS)==(normalized&~0x8d5)|0x44,(alt,'post-kill status')
   count+=1
 u.hook_del(hook)
 if number%100==0:print('synthesized forms',number,'/',len(cases),'comparisons',count,flush=True)
report={'unique_generated_shapes_encodings':len(cases),'full_register_input_comparisons':count,'arithmetic_reference':'low operand-width bits of k*x; all other registers and upper half of 16-bit destinations preserved','no_extra_memory_accesses':True,'unrelated_EFLAGS_preserved':True,'all_status_flags_correct_after_defined_overwrite':True,'failures':[],'scope':'Tests every generated register-only encoding present in the planning snapshot. Flags that differ from IMUL still require the recorded liveness proof; this does not validate boundaries or the Windows loader.'}
(P/'multiply/synthesis-tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
