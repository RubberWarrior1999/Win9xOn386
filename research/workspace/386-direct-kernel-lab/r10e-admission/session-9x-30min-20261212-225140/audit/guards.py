"""Conditional 386 CPU-path controls over actual unmodified LE instructions with rebased fields.
No guest. No attempt to execute CPUID, CR4, MSR, or WBINVD in Unicorn. Entry to first such instruction stops.
All synthetic call ABI and boot data are explicit. Does not emulate VxD service dispatch."""
from core import *
import re
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
def u32(x):return struct.pack('<I',x&0xffffffff)
def addr(o,p):return 0x1000000+o*0x40000+p
sp=0x31f000;out=0x300000;esi=0x301000;ret=0x300a00
def execute(s):
 me=s=='me';sv=json.loads((A/(s+'-services.json')).read_bytes())
 also=json.loads((A/(s+'-also.json')).read_bytes())
 win=json.loads((A/(s+'-VMM-windows.json')).read_bytes())
 boot=also['startup'];o=boot['object']
 pair=(19,0x50) if me else (7,0x148)
 assert tuple(boot['fixes'][-1][2])==pair and tuple(sv['0xbb']['fixes'][1][2])==pair
 dispatch=sv['table']; assert dispatch['service_for_entry']==['0x1b5']
 pc=0x111fc if me else 0x15b2
 init=next(w for w in win if w['o']==o and w['pc']<=pc<w['pc']+len(w['hex'])//2)
 init_fields=[f for f in init['fixes'] if f[0]>=pc]
 assert tuple(init_fields[0][2])==pair
 store=init_fields[1:3]
 assert [f[2] for f in store]==[f[2] for f in sv['0x1ab']['fixes'][:2]]
 emu=Uc(UC_ARCH_X86,UC_MODE_32)
 emu.mem_map(0xff000,0x1000);emu.mem_map(0x300000,0x20000)
 for ob in (1,5,6,7,13,19,20,21):emu.mem_map(addr(ob,0),0x40000)
 rr=emu.reg_read;wr=emu.reg_write;write=emu.mem_write
 rd=lambda p:int.from_bytes(emu.mem_read(p,4),'little')
 def loadblk(w):
  ob=w.get('o',w.get('object'));p=w['pc']
  write(addr(ob,p),bytes.fromhex(w['hex']))
  for field,ty,t in w['fixes']:
   assert ty in (7,8) and t
   where=addr(ob,field);v=addr(*t)
   write(where,u32(v if ty==7 else v-where-4))
  return addr(ob,p)
 start=loadblk(boot);end=start+len(boot['hex'])//2
 loadblk(init);service=loadblk(sv['0x1ab']);bb=loadblk(sv['0xbb']);entry=loadblk(dispatch)
 caller=next(w for w in win if w['o']==o and w['pc']<= (0x10479 if me else 0x803)<w['pc']+len(w['hex'])//2);loadblk(caller)
 bad={};seen=set()
 for w in [boot,init,dispatch,caller]:
  ob=w.get('o',w.get('object'))
  for sig,op in [('0fa2','CPUID'),('0f20e0','read CR4'),('0f22e0','write CR4'),('0f09','WBINVD')]:
   for i in re.finditer(re.escape(bytes.fromhex(sig)),bytes.fromhex(w['hex'])):bad[addr(ob,w['pc']+i.start())]=op
 def stop(uc,at,n,arg):
  if at in bad:
   seen.add((at,bad[at]));uc.emu_stop()
 emu.hook_add(UC_HOOK_CODE,stop)
 def run(a,b):
  seen.clear();emu.emu_start(a,b,count=96)
  return rr(UC_X86_REG_EIP)
 def call(a,b=ret,arg=out):
  wr(UC_X86_REG_ESP,sp);write(sp,u32(ret)+u32(arg))
  return run(a,b)
 cpu=addr(*pair);tag=addr(*store[0][2]);feature=addr(*store[1][2])
 good=blocked=first=0;products=set();hist=collections.Counter()
 for flag in range(256):
  # Independent byte takes all 256 values. Other BIOS variables varied but not exhaustively.
  write(esi+(0xaa if me else 0xa6),bytes([flag]));write(esi+(0xb0 if me else 0xac),bytes([(flag*7)&255]))
  bios=(0xfe,0xff,0xfb,0x00)[(flag>>1)&3]
  write(0xffffe,bytes([bios]));write(0xfffd9,b'EISA' if flag&8 else b'----')
  write(addr(*boot['fixes'][0][2]),bytes([2 if flag&32 else 0]))
  wr(UC_X86_REG_ESI,esi);wr(UC_X86_REG_ECX,1 if flag&64 else 0);wr(UC_X86_REG_ESP,sp)
  wr(UC_X86_REG_EFLAGS,2|(flag&1)|((flag&128)<<2));write(cpu,u32(-1))
  at=run(start,end)
  if flag&16:
   assert at==addr(o,0x10232 if me else 0x5c4) and seen=={(at,'CPUID')}
   first+=1;continue
  assert at==end and not seen
  expected=bios|(((flag*7)&255)<<8)|((flag&1)<<16)|(0x20000 if bios else 0)|(0x40000 if flag&32 and flag&64 else 0)|(0x80000 if flag&8 else 0)
  assert rd(cpu)==expected and not expected&0x100000
  products.add(expected)
  write(tag,u32(0x11223344));write(feature,u32(0x55667788))
  for reg,v in [(UC_X86_REG_EAX,flag),(UC_X86_REG_EBX,0x5678),(UC_X86_REG_EDX,0x11223344)]:wr(reg,v)
  assert call(addr(o,pc))==ret and not seen and rd(tag)==0x80000000 and rd(feature)==0
  assert [rr(g) for g in [UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_EDX,UC_X86_REG_ESP]]==[flag,0x5678,0x11223344,sp+4]
  assert call(bb)==ret and rr(UC_X86_REG_EBX)==expected
  for cf in (0,1):
   wr(UC_X86_REG_EFLAGS,2|cf);write(out,u32(0xffffffff))
   assert call(service)==ret and not seen and rr(UC_X86_REG_EFLAGS)&1 and rr(UC_X86_REG_EAX)==rd(out)==0
   assert run(addr(o,0x10479 if me else 0x803),addr(o,0x10552 if me else 0x8dc))==addr(o,0x10552 if me else 0x8dc) and not seen
   good+=1
  # Negative: corrupted flag between boot and initializer reaches CPUID. Not injected into Windows.
  write(cpu,u32(expected|0x100000))
  at=call(addr(o,pc));assert at==addr(o,0x1120d if me else 0x15c3) and seen=={(at,'CPUID')};blocked+=1
 # Counterexample if bit31 of service state is wrongly zero. Preserve the branch pair untouched.
 wrong=[]
 for tag0 in [0,0x7fffffff,0x80000000,0xffffffff]:
  for cf in [0,1]:
   write(tag,u32(tag0));write(feature,u32(0xdeadbeef));wr(UC_X86_REG_EFLAGS,2|cf)
   assert call(service)==ret and rd(out)==0xdeadbeef
   eax=rr(UC_X86_REG_EAX);carry=rr(UC_X86_REG_EFLAGS)&1
   assert carry==tag0>>31 and eax==((tag0<<1)&0xffffff00)|((tag0>>7)&255)
   at=run(addr(o,0x10479 if me else 0x803),addr(o,0x10552 if me else 0x8dc))
   assert bool(seen)==(tag0==0)
   wrong.append(dict(stored=hex(tag0),input_cf=cf,output_cf=carry,eax=hex(eax),reaches_cpuid=bool(seen)))
 return dict(system=s,boot_input_offset=hex(0xaa if me else 0xa6),boot_input_mask='0x10',CPU_flags=pair,classification=store[0][2],features=store[1][2],input_bytes=256,first_cpuid_when_flag_set=first,computed_values=len(products),no_cpuid_composed_including_two_input_carries=good,bad_capability_bit_reaches_cpuid=blocked,service_1ab_sanity=wrong,scope='Original bytes, synthetic addresses, independent fragments. No guarantee about producer, scheduler, preservation of globals or service dispatcher. No privileged instruction executed.')
if __name__=='__main__':
 for s in ['98fe','98se','me']:
  a=execute(s);save(s+'-guard-tests.json',a);print(s,a['no_cpuid_composed_including_two_input_carries'],flush=True)

