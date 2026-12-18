from pathlib import Path
import sys,json,struct,random,collections
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
import pefile
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
models=[('386',False,0,0),('486 no CPUID',False,0,0),('486 CPUID',True,1,0x400),('Pentium',True,1,0x500),('P6',True,1,0x600),('extended family',True,1,0x100f00),('unknown maximum leaf zero',True,0,0),('CPUID reserved family zero',True,1,0)]
rows=json.loads((O/'PE-build.json').read_text())+json.loads((O/'VMM-build.json').read_text());tests=0;counts=collections.Counter()
for row in rows:
 for s in row['sites']:
  for delta in [0,1]:
   base=row['original_image_base']if delta==0 else 0x10000000
   for name,idbit,maxleaf,signature in models:
    for flags in [0x246,0x497]:
     u=Uc(UC_ARCH_X86,UC_MODE_32);lo=(base+s['guard_rva'])&~4095;u.mem_map(lo,0x4000);u.mem_map(0x200000,0x10000)
     for address in [base+s['native_rva'],base+s['fallback_rva']]:
      if not lo<=address<lo+0x4000:u.mem_map(address&~4095,0x1000)
     u.mem_write(base+s['guard_rva'],bytes.fromhex(s['guard_hex']))
     initial=[0x12345678,0x87654321,0xfedcba98,0x31415926,0x208000,0xdeadbeef,0xabcdef12,0x23456789]
     for r,v in zip(REG,initial):u.reg_write(r,v)
     u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(0x208000,b'\xa5'*128)
     cpuid=[];route=[];trace=[]
     def hook(uc,address,size,data):
      if address in [base+s['native_rva'],base+s['fallback_rva']]:route.append('native'if address==base+s['native_rva']else'fallback');uc.emu_stop();return
      op=bytes(uc.mem_read(address,size))
      trace.append((hex(address),op.hex()))
      if op==b'\x9d'and not idbit:
       sp=uc.reg_read(UC_X86_REG_ESP);v=struct.unpack('<I',uc.mem_read(sp,4))[0];uc.mem_write(sp,struct.pack('<I',v&~0x200000))
      if op==b'\x0f\xa2':
       assert idbit,'CPUID reached on 386/no-CPUID model'
       leaf=uc.reg_read(UC_X86_REG_EAX);cpuid.append(leaf)
       uc.reg_write(UC_X86_REG_EAX,maxleaf if leaf==0 else signature)
       for r in[UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX]:uc.reg_write(r,0xcccccccc)
       uc.reg_write(UC_X86_REG_EIP,address+size)
     u.hook_add(UC_HOOK_CODE,hook)
     try:u.emu_start(base+s['guard_rva'],0,count=200)
     except Exception:
      print(row['file'],name,s,hex(u.reg_read(UC_X86_REG_EIP)),trace[-16:],flush=True);raise
     expected='native'if idbit and maxleaf>=1 and (signature>>8)&15>=5 else'fallback'
     assert route==[expected],(row['file'],s['entry_rva'],name,route)
     assert [u.reg_read(r)for r in REG]==initial,(row['file'],name,'registers')
     assert u.reg_read(UC_X86_REG_EFLAGS)==flags,(row['file'],name,'flags',hex(u.reg_read(UC_X86_REG_EFLAGS)))
     assert bytes(u.mem_read(0x208000,128))==b'\xa5'*128
     assert cpuid==([]if not idbit else [0]if maxleaf==0 else[0,1])
     tests+=1;counts[name]+=1
report={'guard_tests':tests,'models':dict(counts),'sites':sum(len(r['sites'])for r in rows),'files':len(rows),'no_CPUID_on_386_or_no_CPUID_486':True,'CPUID_486_uses_fallback':True,'family_5_plus_uses_native':True,'registers_flags_stack_preserved':True,'two_load_bases':True,'test_scope':'Actual assembled dispatch executed in Unicorn; old-CPU EFLAGS.ID semantics and CPUID results are explicitly modeled. This is not a full guest boot or hardware validation.'}
(O/'guard-tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))

