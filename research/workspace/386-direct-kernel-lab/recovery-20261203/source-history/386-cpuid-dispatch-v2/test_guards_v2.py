from pathlib import Path
import sys,json,struct,collections
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch-v2'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_MODE_16,UC_HOOK_CODE
from unicorn.x86_const import *
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
models=[('386',False,False,0,0),('486 no CPUID',False,True,0,0),('486 CPUID',True,True,1,0x400),('Pentium',True,True,1,0x500),('P6',True,True,1,0x600),('extended family',True,True,1,0x100f00),('leaf zero AC available',True,True,0,0),('leaf zero AC unavailable',True,False,0,0),('legacy family 3',True,False,1,0x300),('reserved family zero',True,True,1,0),('CPUID 486 AC masked',True,False,1,0x400),('later CPU CPUID disabled',False,True,0,0)]
totals=[]
for mode,rows,filename in [(32,json.loads((O/'PE-build.json').read_text())+json.loads((O/'VMM-build.json').read_text()),'guard-tests.json'),(16,json.loads((O/'NE-build.json').read_text()),'NE-guard-tests.json')]:
 tests=0;counts=collections.Counter();alignment_tests=0
 for row in rows:
  for s in row['sites']:
   for location in [0,1]:
    base=(row['original_image_base']if location==0 else 0x10000000)if mode==32 else(0x10000 if location==0 else 0x40000)
    cases=list(models)
    if mode==16 and s.get('legacy_flag_address')is not None:cases.append(('286 rejection',False,False,0,0))
    for name,idbit,acbit,maxleaf,signature in cases:
     for aflags in [0x246,0x497]:
      for initial_ac in([0,0x40000]if acbit else[0]):
       for initial_id in([0,0x200000]if idbit else[0]):
        for unaligned in([0,2]if mode==16 and not initial_ac else[0]):
         u=Uc(UC_ARCH_X86,UC_MODE_32 if mode==32 else UC_MODE_16)
         flags=aflags|initial_ac|initial_id
         if mode==32:
          lo=(base+s['guard_rva'])&~4095;u.mem_map(lo,0x4000);u.mem_map(0x200000,0x10000)
          for address in[base+s['native_rva'],base+s['fallback_rva']]:
           if not lo<=address<lo+0x4000:u.mem_map(address&~4095,0x1000)
          sp=0x208000;stack=sp
         else:
          u.mem_map(0,0x100000);u.reg_write(UC_X86_REG_CS,base>>4);u.reg_write(UC_X86_REG_SS,0x7000);sp=0x8000+unaligned;stack=0x70000+sp
         initial=[0x12345678,0x87654321,0xfedcba98,0x31415926,sp,0xdeadbeef,0xabcdef12,0x23456789]
         for r,v in zip(REG,initial):u.reg_write(r,v)
         u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(base+s['guard_rva'],bytes.fromhex(s['guard_hex']));u.mem_write(stack,b'\xa5'*128)
         if mode==16 and s.get('legacy_flag_address')is not None:u.mem_write(s['legacy_flag_address'],b'\x13'if name=='286 rejection'else b'\x15')
         route=[];cpuid=[];ac_stack_ops=[]
         def hook(uc,address,size,data):
          if address in[base+s['native_rva'],base+s['fallback_rva']]:route.append('native'if address==base+s['native_rva']else'fallback');uc.emu_stop();return
          op=bytes(uc.mem_read(address,size))
          if name=='286 rejection':assert not op.startswith(b'\x66'),'386 instruction reached on 286'
          popfd=op==(b'\x9d'if mode==32 else b'\x66\x9d')
          if popfd:
           at=uc.reg_read(UC_X86_REG_ESP)if mode==32 else(uc.reg_read(UC_X86_REG_SS)<<4)+uc.reg_read(UC_X86_REG_SP)
           value=struct.unpack('<I',uc.mem_read(at,4))[0]
           if not idbit:value&=~0x200000
           if not acbit:value&=~0x40000
           uc.mem_write(at,struct.pack('<I',value))
          if uc.reg_read(UC_X86_REG_EFLAGS)&0x40000 and op in([b'\x9c',b'\x9d']if mode==32 else[b'\x66\x9c',b'\x66\x9d']):
           actual=uc.reg_read(UC_X86_REG_ESP)if mode==32 else(uc.reg_read(UC_X86_REG_SS)<<4)+uc.reg_read(UC_X86_REG_SP)
           assert actual%4==0,'Unaligned dword stack access with AC enabled';ac_stack_ops.append(actual)
          if op==b'\x0f\xa2':
           assert idbit,'CPUID executed when unavailable';leaf=uc.reg_read(UC_X86_REG_EAX);cpuid.append(leaf)
           uc.reg_write(UC_X86_REG_EAX,maxleaf if leaf==0 else signature)
           for r in[UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:uc.reg_write(r,0xcccccccc)
           uc.reg_write(UC_X86_REG_EIP,address+size-(base if mode==16 else 0))
         u.hook_add(UC_HOOK_CODE,hook)
         u.emu_start(base+s['guard_rva'],0,count=250)
         if name=='286 rejection':expected='native';expected_cpuid=[]
         else:
          expected=('native'if (signature>>8)&15>=4 else'fallback')if idbit and maxleaf>=1 else('native'if acbit else'fallback')
          expected_cpuid=[]if not idbit else[0]if maxleaf==0 else[0,1]
         assert route==[expected],(mode,row['file'],name,route,expected,hex(flags))
         assert cpuid==expected_cpuid
         assert [u.reg_read(r)for r in REG]==initial
         assert u.reg_read(UC_X86_REG_EFLAGS)==flags,(name,hex(flags),hex(u.reg_read(UC_X86_REG_EFLAGS)))
         assert bytes(u.mem_read(stack,128))==b'\xa5'*128
         if unaligned and name=='486 no CPUID':assert ac_stack_ops,'AC alignment path was not exercised';alignment_tests+=1
         tests+=1;counts[name]+=1
 report={'revision':2,'guard_tests':tests,'models':dict(counts),'sites':sum(len(r['sites'])for r in rows),'files':len(rows),'386_uses_fallback':True,'CPUID_486_uses_native':True,'no_CPUID_486_uses_native':True,'AC_probed_only_without_usable_CPUID_signature':True,'original_AC_ID_flags_restored':True,'registers_flags_live_stack_preserved':True,'two_code_load_addresses':True,'word_aligned_Win16_stack_checked':mode==16,'word_aligned_486_no_CPUID_tests':alignment_tests,'scope':'Actual assembled code in Unicorn with AC/ID mutability and CPUID explicitly modeled; not a hardware or full Windows boot test.'}
 (O/filename).write_text(json.dumps(report,indent=2));totals.append(report);print(json.dumps(report,indent=2),flush=True)
print('Total guard executions',sum(x['guard_tests']for x in totals),flush=True)
