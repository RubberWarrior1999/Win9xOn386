"""Read distribution DLL metadata and disassemble CPU opcode candidates."""
from pathlib import Path
import sys,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'))
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'))
from fat_file import locate
import pefile,capstone
rows=[]
with (R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img').open('rb') as f:
 for name in ['MSJAVA.DLL','DAJAVA.DLL']:
  try:b=locate(f,('WINDOWS','SYSTEM',name))[0]
  except AssertionError:rows.append({'file':name,'present':False});continue
  (O/name).write_bytes(b);p=pefile.PE(data=b)
  exports=[e.name.decode()for e in p.DIRECTORY_ENTRY_EXPORT.symbols if e.name]
  cs=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);cs.skipdata=True;sites=[]
  for s in p.sections:
   if not s.Characteristics&0x20000000:continue
   for i in cs.disasm(s.get_data(),s.VirtualAddress):
    if i.mnemonic in ['xadd','cmpxchg','bswap','cmpxchg8b','cpuid']:
     sites.append({'RVA':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str})
  rows.append({'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'registration_export':'DllRegisterServer' in exports,'package_callback':'JavaPkgMgr_Install' in exports,'static_candidates_not_execution_proof':sites})
(O/'java-runtime-inspection.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
