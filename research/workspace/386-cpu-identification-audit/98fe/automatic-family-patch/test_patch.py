"""Execute original and patched NE routines with isolated registry API models."""
from pathlib import Path
import json,sys,struct
OUT=Path(__file__).resolve().parent;AUDIT=OUT.parents[1];ROOT=AUDIT.parent
source=(AUDIT/'verify_sysdm98_paths.py').read_text()
source=source.replace("prototype='--prototype' in sys.argv","prototype=False\nautomatic=True")
source=source.replace("manual='--manual' in sys.argv","manual=False")
source=source.replace("else 'original'","else 'automatic'")
source=source.replace("'in_memory_prototype':prototype","'automatic_family_patch':True,'in_memory_prototype':prototype")
source=source.replace("['', 'AuthenticAMD','GenuineIntel']","['', 'AuthenticAMD','GenuineIntel','UnknownCPU']")
source=source.replace("if prototype or vendor=='GenuineIntel'", "if automatic or vendor=='GenuineIntel'")
source=source.replace("'verified-sysdm-paths.json'", "'automatic-family-patch/verified-patched-paths.json'")
needle="b=(root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()"
assert needle in source
source=source.replace(needle,"b=(root/'98fe/automatic-family-patch/SYSDM-automatic-family.CPL').read_bytes()")
exec(compile(source,'FE patched NE path tests','exec'),{'__file__':str(AUDIT/'verify_sysdm98_paths.py')})
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
from unicorn.x86_const import UC_X86_REG_CS,UC_X86_REG_AX,UC_X86_REG_IP
meta=json.loads((AUDIT/'98fe/sysdm-ne-metadata.json').read_text());seg=meta['segments'][0]
branch_tests=[]
for at,fallthrough in [(0x1145,0x114c),(0x14a3,0x14aa)]:
 uc=Uc(UC_ARCH_X86,UC_MODE_16);uc.mem_map(0,0x20000)
 b=(OUT/'SYSDM-automatic-family.CPL').read_bytes();uc.mem_write(0x10000,b[seg['file_offset']:seg['file_offset']+seg['size']])
 uc.reg_write(UC_X86_REG_CS,0x1000);uc.reg_write(UC_X86_REG_AX,0x2829)
 uc.emu_start(0x10000+at,0x10000+fallthrough,count=2)
 assert uc.reg_read(UC_X86_REG_IP)==fallthrough
 branch_tests.append({'test':hex(at),'CPUID_supported_path_preserved':True,'fallthrough':hex(fallthrough)})
baseline=json.loads((AUDIT/'98fe/verified-sysdm-paths.json').read_text())
patched=json.loads((OUT/'verified-patched-paths.json').read_text())
assert len(baseline)==6 and len(patched)==8
(OUT/'tests.json').write_text(json.dumps({'original_cases':baseline,'patched_cases':patched,'CPUID_supported_branch_cases':branch_tests,'passed':len(baseline)+len(patched)+len(branch_tests)},indent=2))
print('Passed 6 baseline + 8 patched CPU/name/display + 2 CPUID fallthrough tests = 16')
