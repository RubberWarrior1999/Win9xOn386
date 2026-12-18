"""Execute SE instruction paths; Windows API behavior is explicitly modeled."""
from pathlib import Path
import json,sys,struct
R=Path(__file__).resolve().parent;H=R.parent;O=R/'cpu-detection'
src=(H/'386-cpu-identification-audit/verify_sysdm98_paths.py').read_text()
src=src.replace("root/'98fe/sysdm-ne-metadata.json'","O/'sysdm-ne-metadata.json'")
src=src.replace("root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL'","O/('patched/SYSDM.CPL' if patched else 'original/sysdm.cpl')")
src=src.replace('uc.emu_start(0x10f90','uc.emu_start(0x10f44').replace('uc.emu_start(0x10cb5,0x10cf3','uc.emu_start(0x10ca7,0x10cee')
src=src.replace("if prototype or vendor=='GenuineIntel'","if patched or vendor=='GenuineIntel'")
src=src.replace("else 'original'","else 'patched' if patched else 'original'")
src=src.replace("(root/'98fe'/(","(O/(")
src=src.replace("'verified-sysdm-paths.json'","'verified-patched-paths.json' if patched else 'verified-original-paths.json'")
sys.argv=[sys.argv[0]]
for patched in [False,True]:
 code=src.replace("['', 'AuthenticAMD','GenuineIntel']","['', 'AuthenticAMD','GenuineIntel','UnknownCPU']") if patched else src
 exec(compile(code,'SE CPU name and General page test','exec'),{'__file__':str(H/'386-cpu-identification-audit/verify_sysdm98_paths.py'),'O':O,'patched':patched})
sys.path.insert(0,str(H/'xp486-cpuid/tools/python'))
from unicorn import *
from unicorn.x86_const import *
tests=[];setup=(R/'original/WIN98/W98SETUP.BIN').read_bytes()
for patched in [False,True]:
 b=(O/'patched/W98SETUP.BIN').read_bytes() if patched else setup
 for family,flags in [(286,0x13),(386,0x15),(486,0x19),(586,0x29)]:
  u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x10000);u.mem_write(0x2e6a,b[0x2e6a:0x2e73]);u.mem_write(0x57e6,struct.pack('<H',flags))
  u.emu_start(0x2e6a,0x2e73,count=2);reject=u.reg_read(UC_X86_REG_IP)==0x3087
  assert reject==(family==286 or (family==386 and not patched))
  tests.append({'patched':patched,'cpu':family,'rejected':reject})
assert setup[0x2e80:0x2e87]==bytes.fromhex('833e7207007408')
nm=[]
for disabled in [False,True]:
 u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x10000);u.mem_write(0x2e80,setup[0x2e80:0x2e87]);u.mem_write(0x772,struct.pack('<H',1))
 if disabled:
  u.mem_write(0x32e9,setup[0x32e9:0x32ef]);u.emu_start(0x32e9,0x32ef,count=1);assert bytes(u.mem_read(0x772,2))==b'\x00\x00'
 u.emu_start(0x2e80,0x2e87,count=2);assert u.reg_read(UC_X86_REG_IP)==(0x2e8f if disabled else 0x2e87);nm.append({'NM':disabled,'late_guard_skipped':disabled})
m=json.loads((O/'sysdm-ne-metadata.json').read_text());seg=m['segments'][0];b=(O/'patched/SYSDM.CPL').read_bytes();branches=[]
for at,end in [(0x1170,0x1177),(0x153b,0x1542)]:
 u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x20000);u.mem_write(0x10000,b[seg['file_offset']:seg['file_offset']+seg['size']]);u.reg_write(UC_X86_REG_CS,0x1000);u.reg_write(UC_X86_REG_AX,0x2829)
 u.emu_start(0x10000+at,0x10000+end,count=2);assert u.reg_read(UC_X86_REG_IP)==end;branches.append({'at':hex(at),'CPUID_branch_fallthrough_unchanged':True})
# SE already uses a real AC check. Run its AC portion and caller carry branch.
v=(O/'original/vmm32.vxd').read_bytes();assert v[0x18cb:0x18ce]==bytes.fromhex('e81afa')
assert v[0x18ce:0x18e1]==bytes.fromhex('750833dbba0200e9cefc7207830ed60001eb22')
ac=[]
for cpu in [386,486]:
 for alignment in range(4):
  for features in [0,0x10,0x55aa]:
   u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x40000);u.reg_write(UC_X86_REG_CS,0x1000);u.reg_write(UC_X86_REG_DS,0x2000);u.reg_write(UC_X86_REG_SS,0x3000);sp=0xf000+alignment
   u.reg_write(UC_X86_REG_SP,sp);u.reg_write(UC_X86_REG_EAX,0);u.reg_write(UC_X86_REG_CX,0x1234);u.mem_write(0x30000+sp,struct.pack('<H',0x18ce));u.mem_write(0x200d6,struct.pack('<H',features))
   u.mem_write(0x10000,v[:0x10000]);u.reg_write(UC_X86_REG_EFLAGS,0x246)
   def hook(uc,address,size,_):
    if bytes(uc.mem_read(address,2))==b'\x66\x9d' and cpu==386:
     a=0x30000+uc.reg_read(UC_X86_REG_SP);flags=struct.unpack('<I',uc.mem_read(a,4))[0];uc.mem_write(a,struct.pack('<I',flags&~0x40000))
    if address in [0x118e1,0x11903]:uc.emu_stop()
   u.hook_add(UC_HOOK_CODE,hook)
   u.emu_start(0x11302,0x11903,count=100)
   got=struct.unpack('<H',u.mem_read(0x200d6,2))[0]
   assert got==features|(cpu==486),(cpu,alignment,hex(got),hex(u.reg_read(UC_X86_REG_IP)))
   assert u.reg_read(UC_X86_REG_SP)==sp+2 and u.reg_read(UC_X86_REG_CX)==0x1234
   ac.append({'cpu':cpu,'stack_alignment':alignment,'features_before':hex(features),'features_after':hex(got),'model':'386 POPFD masks AC; 486 native Unicorn flags'})
report={'setup_gate_cases':tests,'NM_cases':nm,'original_CPU_name_cases':json.loads((O/'verified-original-paths.json').read_text()),'patched_CPU_name_cases':json.loads((O/'verified-patched-paths.json').read_text()),'CPUID_branch_cases':branches,'original_VMM_AC_cases':ac,'passed':8+2+6+8+2+len(ac),'scope':'Isolated actual binary code; APIs and 386 AC reserved-bit behavior explicitly modeled. Full installation remains separate.'}
(O/'tests.json').write_text(json.dumps(report,indent=2));print('Passed',report['passed'],'isolated cases')
