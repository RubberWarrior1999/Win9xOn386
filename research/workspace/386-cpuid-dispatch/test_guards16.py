from pathlib import Path
import sys,json,struct
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16,UC_HOOK_CODE
from unicorn.x86_const import *
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
models=[('286 rejection',False,0,0),('386',False,0,0),('486 no CPUID',False,0,0),('486 CPUID',True,1,0x400),('Pentium',True,1,0x500),('P6',True,1,0x600),('extended family',True,1,0x100f00),('unknown maximum leaf zero',True,0,0),('reserved family zero',True,1,0)]
rows=json.loads((O/'NE-build.json').read_text());tests=0
for row in rows:
 for site in row['sites']:
  for cs in [0x1000,0x4000]:
   base=cs<<4
   for name,idbit,maxleaf,signature in models:
    if name=='286 rejection'and site.get('legacy_flag_address')is None:continue
    for flags in [0x246,0x497]:
     u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x100000);u.reg_write(UC_X86_REG_CS,cs);u.reg_write(UC_X86_REG_SS,0x7000)
     initial=[0x12345678,0x87654321,0xfedcba98,0x31415926,0x8000,0xdeadbeef,0xabcdef12,0x23456789]
     for r,v in zip(REG,initial):u.reg_write(r,v)
     u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(base+site['guard_rva'],bytes.fromhex(site['guard_hex']));u.mem_write(0x78000,b'\xa5'*128)
     if site.get('legacy_flag_address')is not None:u.mem_write(site['legacy_flag_address'],b'\x13'if name=='286 rejection'else b'\x15')
     route=[];cpuid=[]
     def hook(uc,address,size,data):
      if address in [base+site['native_rva'],base+site['fallback_rva']]:route.append('native'if address==base+site['native_rva']else'fallback');uc.emu_stop();return
      op=bytes(uc.mem_read(address,size))
      if name=='286 rejection':assert not op.startswith(b'\x66'),'386 instruction reached on 286'
      if op==b'\x66\x9d'and not idbit:
       sp=(uc.reg_read(UC_X86_REG_SS)<<4)+uc.reg_read(UC_X86_REG_SP);v=struct.unpack('<I',uc.mem_read(sp,4))[0];uc.mem_write(sp,struct.pack('<I',v&~0x200000))
      if op==b'\x0f\xa2':
       assert idbit;leaf=uc.reg_read(UC_X86_REG_EAX);cpuid.append(leaf);uc.reg_write(UC_X86_REG_EAX,maxleaf if leaf==0 else signature)
       for r in[UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:uc.reg_write(r,0xcccccccc)
       uc.reg_write(UC_X86_REG_EIP,address+size-base)
     u.hook_add(UC_HOOK_CODE,hook);u.emu_start(base+site['guard_rva'],0,count=200)
     expected='native'if name=='286 rejection'or(idbit and maxleaf>=1 and(signature>>8)&15>=5)else'fallback'
     assert route==[expected],(row['system'],row['file'],name,route)
     assert [u.reg_read(r)for r in REG]==initial
     assert u.reg_read(UC_X86_REG_EFLAGS)==flags
     assert bytes(u.mem_read(0x78000,128))==b'\xa5'*128
     assert cpuid==([]if not idbit else [0]if maxleaf==0 else[0,1]);tests+=1
report={'NE16_guard_tests':tests,'files':len(rows),'sites':sum(len(r['sites'])for r in rows),'two_CS_load_addresses':True,'old_CPU_ID_bit_modeled':True,'family_5_plus_native':True,'family_4_or_lower_fallback':True,'registers_flags_stack_preserved':True,'full_Windows_boot_tested':False}
(O/'NE-guard-tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))

