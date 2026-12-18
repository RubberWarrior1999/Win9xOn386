from pathlib import Path
import json,sys,struct,random,collections
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6/graphics-selector'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,unicorn
from unicorn.x86_const import *
REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
reports=json.loads((O/'build.json').read_text());count=0;routes=collections.Counter();rng=random.Random(38640)
for r in reports:
 p=pefile.PE(r['output']);image=p.get_memory_mapped_image();source=pefile.PE(r['source']);original=source.get_memory_mapped_image()
 for base in [0x10000000,0x18100000]:
  for cpu in ['386','486-no-cpuid','486-cpuid','Pentium']:
   for reason in [0,1,2,3]:
    for flag in [0x202,0xad7,0x602,0x2]:
     for success in [False,True]:
      u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(base,(len(image)+4095)//4096*4096);u.mem_write(base,image)
      stack=0x60000000;sp=stack+0x8000;u.mem_map(stack,0x10000);api=0x70000000;stop=0x71000000;u.mem_map(api,4096);u.mem_write(api,b'\xc2\x10\x00');u.mem_map(stop,4096)
      u.mem_write(base+r['virtualprotect_iat_rva'],struct.pack('<I',api));u.mem_write(sp,struct.pack('<4I',stop,base,reason,0))
      initial=[rng.getrandbits(32)for _ in REGS];initial[4]=sp
      for reg,val in zip(REGS,initial):u.reg_write(reg,val)
      u.reg_write(UC_X86_REG_EFLAGS,flag);expected_flags=u.reg_read(UC_X86_REG_EFLAGS);calls=[];opcodes=[]
      def hook(uc,addr,size,_):
       raw=bytes(uc.mem_read(addr,size));opcodes.append(raw.hex())
       if cpu=='386'and raw==b'\x9d':
        at=uc.reg_read(UC_X86_REG_ESP);v=struct.unpack('<I',uc.mem_read(at,4))[0];uc.mem_write(at,struct.pack('<I',v&~0x40000))
       if addr==api:
        st=uc.reg_read(UC_X86_REG_ESP);ret,address,n,protect,old=struct.unpack('<5I',uc.mem_read(st,20));calls.append((address,n,protect))
        if success:uc.mem_write(old,struct.pack('<I',0x20));uc.reg_write(UC_X86_REG_EAX,1)
        else:uc.reg_write(UC_X86_REG_EAX,0)
       if addr==(base+r['native_entry_rva']if r['native_entry_rva']else stop):uc.emu_stop()
      u.hook_add(unicorn.UC_HOOK_CODE,hook);u.emu_start(base+r['init_entry_rva'],0,count=4096)
      actual=[u.reg_read(reg)for reg in REGS];expected=list(initial)
      if not r['native_entry_rva']:expected[0]=1;expected[4]=sp+16
      assert actual==expected,(cpu,reason,success,'registers',actual,expected)
      assert u.reg_read(UC_X86_REG_EFLAGS)==expected_flags,(cpu,reason,success,'flags')
      optimized=cpu=='386'and reason==1 and success
      for s in r['sites']:
       wanted=bytes.fromhex(s['replacement']if optimized else s['bytes']);assert bytes(u.mem_read(base+s['rva'],len(wanted)))==wanted,(cpu,reason,success,s)
      if cpu!='386'or reason!=1:assert not calls
      assert '0fa2'not in opcodes,'CPUID must not execute on a no-CPUID CPU'
      # Apart from selected sites and the private stub/import section, original image data stays exact.
      allowed={s['rva']+j for s in r['sites']for j in range(len(bytes.fromhex(s['bytes'])))}if optimized else set()
      after=bytes(u.mem_read(base,len(original)));baseline=image[:len(original)]
      assert all(x==y or j in allowed for j,(x,y)in enumerate(zip(after,baseline))),('unexpected original-image write',cpu,reason)
      count+=1;routes[(cpu,'optimized'if optimized else'native')]+=1
result={'comparisons':count,'routes':{a+':'+b:n for(a,b),n in routes.items()},'relocated_bases':2,'entry_reasons':[0,1,2,3],'virtualprotect_success_and_failure':True,'registers_flags_stack_verified':True,'no_CPUID_executed':True,'original_site_bytes_on_disk_preserved':True,'failures':[],'scope':'Actual appended initialization stub in Unicorn, with explicitly modeled AC mutability and VirtualProtect. This does not validate the Windows 9x loader or graphics workload.'}
(O/'tests.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
