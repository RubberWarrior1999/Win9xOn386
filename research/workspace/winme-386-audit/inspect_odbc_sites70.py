from pathlib import Path
import sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile,capstone
p=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/regsvr32-odbc-live/installed/WINDOWS/SYSTEM/ODBC32.DLL'
b=p.read_bytes();pe=pefile.PE(data=b);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
sites=[0x222e,0x2296,0x385d,0x1ae26,0x2d0b6,0x2d325,0x2d3ce,0x2d498,0x2d53c,0x2d598,0x2d61b,0x2d661,0x2d735,0x2d79a]
for r in sites:
 o=pe.get_offset_from_rva(r);print(hex(r),[(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)for i in md.disasm(b[o:o+20],r)])
o=pe.get_offset_from_rva(0x2d305);print('PREVIOUS',[(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)for i in md.disasm(b[o:o+0x30],0x2d305)])
