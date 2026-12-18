from pathlib import Path
import sys,json,struct
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch-v2';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
import pefile,capstone
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
tests=0
for row in json.loads((O/'PE-build.json').read_text()):
 p=pefile.PE(data=Path(row['output']).read_bytes());mapped=p.get_memory_mapped_image();relocs={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}
 for site in row['sites']:
  src=site['entry_rva'];orig=bytes.fromhex(site['original_span']);oi=list(md.disasm(orig,src));ni=list(md.disasm(bytes.fromhex(site['native_hex']),site['native_rva']))[:len(oi)]
  assert len(oi)==len(ni)
  exits={site['resume_rva']};internal={i.address for i in oi}
  for ins in oi:
   if(ins.group(capstone.CS_GRP_JUMP)or ins.group(capstone.CS_GRP_CALL))and ins.operands[0].type==capstone.x86.X86_OP_IMM:
    if ins.operands[0].imm not in internal:exits.add(ins.operands[0].imm)
  for base in [row['original_image_base'],0x10000000]:
   delta=base-p.OPTIONAL_HEADER.ImageBase;image=bytearray(mapped)
   for r in relocs:struct.pack_into('<I',image,r,(struct.unpack_from('<I',image,r)[0]+delta)&0xffffffff)
   original=bytearray(orig)
   for a,b in zip(oi,ni):
    for rel in relocs:
     if b.address<=rel<b.address+b.size:
      off=a.address-src+rel-b.address;struct.pack_into('<I',original,off,(struct.unpack_from('<I',original,off)[0]+delta)&0xffffffff)
   for profile,idbit,signature in [('486 no CPUID',False,0),('486 CPUID',True,0x400),('Pentium',True,0x500)]:
    for value in [0x00102000,0x00201000,0x00202000]:
     results=[]
     for gated in [False,True]:
      u=Uc(UC_ARCH_X86,UC_MODE_32);span=(len(image)+4095)&~4095;u.mem_map(base,span);u.mem_write(base,bytes(image));u.mem_map(0x100000,0x400000)
      u.mem_write(0x100000,struct.pack('<I',0x202000)*(0x400000//4))
      if not gated:u.mem_write(base+src,bytes(original))
      initial=[value,0x202000,0x202000,0x202000,0x208000,0x209000,0x202000,0x202000]
      for r,v in zip(REG,initial):u.reg_write(r,v)
      u.reg_write(UC_X86_REG_EFLAGS,0x246);u.mem_write(0x208000,struct.pack('<4I',0x400100,0x202000,0x202000,0x202000))
      stops={base+r for r in exits}|{0x400100};reached=[]
      def hook(uc,addr,size,data):
       if addr in stops:reached.append(addr);uc.emu_stop();return
       op=bytes(uc.mem_read(addr,size))
       if op==b'\x9d'and not idbit:
        sp=uc.reg_read(UC_X86_REG_ESP);v=struct.unpack('<I',uc.mem_read(sp,4))[0];uc.mem_write(sp,struct.pack('<I',v&~0x200000))
       if op==b'\x0f\xa2':
        assert idbit,'CPUID reached on no-CPUID 486'
        leaf=uc.reg_read(UC_X86_REG_EAX);uc.reg_write(UC_X86_REG_EAX,1 if leaf==0 else signature)
        for r in[UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:uc.reg_write(r,0xcccccccc)
        uc.reg_write(UC_X86_REG_EIP,addr+size)
      u.hook_add(UC_HOOK_CODE,hook)
      try:u.emu_start(base+(site['guard_rva']if gated else src),0,count=500)
      except Exception:
       print('NATIVE TEST ERROR',row['system'],row['file'],hex(src),hex(base),gated,hex(u.reg_read(UC_X86_REG_EIP)),flush=True);raise
      assert reached,(row['file'],src,'did not reach continuation')
      results.append(([u.reg_read(r)for r in REG],u.reg_read(UC_X86_REG_EFLAGS),reached,bytes(u.mem_read(0x202000,256)),bytes(u.mem_read(0x208000,128))))
     assert results[0]==results[1],(row['file'],hex(src),hex(base),hex(value),results[0][:3],results[1][:3]);tests+=1
 print('Native equivalence:',row['system'],row['file'],flush=True)
report={'native_execution_comparisons':tests,'sites':sum(len(r['sites'])for r in json.loads((O/'PE-build.json').read_text())),'native_CPU_profiles':['486 no CPUID','486 CPUID','Pentium'],'family_4_no_CPUID_native':True,'two_load_bases':True,'registers_flags_stack_and_target_memory_compared':True,'scope':'Actual original stolen instruction blocks versus guarded relocated native blocks in Unicorn; covers branch relocation and absolute operand base relocations. Kernel VMM/NTKERN native blocks have separate guarded route checks, not these PE execution comparisons.'}
(O/'native-tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
