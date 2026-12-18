from pathlib import Path
import sys,struct
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
root=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/hardware-protection-live/installed'
md=Cs(CS_ARCH_X86,CS_MODE_32)
for p in root.rglob('*'):
    if not p.is_file():continue
    b=p.read_bytes();needle=bytes.fromhex('0fc88365b40085c07407ff45b4d1e075f9')
    pos=b.find(needle)
    if pos>=0:
        print('MATCH',p,'file offset',hex(pos));pe=pefile.PE(data=b);rva=pe.get_rva_from_offset(pos);print('RVA',hex(rva),'load base',hex(0xc29bed2f-rva),'imagebase',hex(pe.OPTIONAL_HEADER.ImageBase))
        for s in pe.sections:print('SECTION',s.Name,hex(s.VirtualAddress),hex(s.Misc_VirtualSize),hex(s.PointerToRawData),hex(s.SizeOfRawData),hex(s.Characteristics))
        print('CONTEXT',[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(b[pos-40:pos+80],rva-40)])
        for sec in pe.sections:
            if not sec.Characteristics&0x20000000:continue
            ins=list(md.disasm(sec.get_data()[:sec.Misc_VirtualSize],sec.VirtualAddress))
            for i in ins:
                if i.mnemonic in ['bswap','cmpxchg','xadd']:print('INCOMPATIBLE',hex(i.address),i.mnemonic,i.op_str)
