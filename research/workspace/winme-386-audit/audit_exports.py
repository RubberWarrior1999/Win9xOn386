from pathlib import Path
import sys,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
root=Path(__file__).resolve().parent
p=root/'payload/kernel32.dll';d=p.read_bytes();pe=pefile.PE(data=d)
md=Cs(CS_ARCH_X86,CS_MODE_32);result=[]
for e in pe.DIRECTORY_ENTRY_EXPORT.symbols:
 name=e.name.decode() if e.name else '#'+str(e.ordinal)
 if 'Interlocked' not in name:continue
 off=pe.get_offset_from_rva(e.address)
 lines=[]
 for ins in md.disasm(d[off:off+96],e.address):
  lines.append({'rva':hex(ins.address),'file_offset':hex(off+ins.address-e.address),'bytes':ins.bytes.hex(),'instruction':ins.mnemonic+' '+ins.op_str})
  if ins.mnemonic.startswith('ret') or ins.mnemonic=='jmp':break
 result.append({'export':name,'ordinal':e.ordinal,'rva':hex(e.address),'file_offset':hex(off),'code':lines})
(root/'reports/kernel32-interlocked.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
