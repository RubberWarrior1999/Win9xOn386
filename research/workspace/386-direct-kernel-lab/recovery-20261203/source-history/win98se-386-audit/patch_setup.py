"""Experimental single-gate patch; not a completed 386 compatibility patch."""
from pathlib import Path
import hashlib,json,sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
from unicorn.x86_const import UC_X86_REG_AX,UC_X86_REG_IP
root=Path(__file__).resolve().parent
source=root/'original/WIN98/W98SETUP.BIN';b=source.read_bytes()
assert len(b)==168096
assert b[0x4acb:0x4acf]==bytes.fromhex('0bc0751a')
patched=bytearray(b);patched[0x4acd]=0xeb
out=root/'experimental';out.mkdir(exist_ok=True)
(out/'W98SETUP.BIN').write_bytes(patched)
cases=[]
for label,data in [('original',b),('experimental',patched)]:
 for ax in [0,1]:
  u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,65536)
  u.mem_write(0x1000,bytes(data[0x4acb:0x4acf])+b'\x90'*64)
  u.reg_write(UC_X86_REG_AX,ax);u.emu_start(0x1000,0x1040,count=2)
  ip=u.reg_read(UC_X86_REG_IP)
  expected=0x101e if label=='experimental' or ax else 0x1004
  assert ip==expected,(label,ax,ip)
  cases.append({'binary':label,'cpu_detector_result_AX':ax,'next_IP':hex(ip),'passed':True})
report={'input_sha256':hashlib.sha256(b).hexdigest(),'output_sha256':hashlib.sha256(patched).hexdigest(),'offset':'0x4ACD','before':'75','after':'EB','changed_bytes':sum(x!=y for x,y in zip(b,patched)), 'tests':cases,'status':'Only the identified minimum-hardware CPU gate is bypassed. Installer startup and a complete installation on a 386 are NOT verified.'}
(root/'reports/experimental-patch.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
