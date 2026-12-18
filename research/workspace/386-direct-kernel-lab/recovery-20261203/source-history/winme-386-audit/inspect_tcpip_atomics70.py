from pathlib import Path
import sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/runtime-patch'
b=(out/'TCPIP-386.SYS').read_bytes();q=pefile.PE(data=b);md=Cs(CS_ARCH_X86,CS_MODE_32)
relocs=[e.rva for r in q.DIRECTORY_ENTRY_BASERELOC for e in r.entries if e.type==3]
for s in q.sections:
    if not s.Characteristics&0x20000000:continue
    for i in md.disasm(s.get_data()[:s.Misc_VirtualSize],s.VirtualAddress):
        if 'xadd' in i.mnemonic or 'cmpxchg' in i.mnemonic:
            a=i.address;print('ATOM',hex(a),i.mnemonic,i.op_str,'bytes',i.bytes.hex(),'prior',b[a-12:a].hex(),'after',[(hex(j.address),j.mnemonic,j.op_str,j.bytes.hex())for j in md.disasm(b[a:a+24],a)],'relocs',[hex(r)for r in relocs if a-12<=r<a+24])
