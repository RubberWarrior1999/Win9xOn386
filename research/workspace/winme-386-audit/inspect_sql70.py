from pathlib import Path
import sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile,capstone
p=next((Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/regsvr32-sqloledb-live/installed').rglob('SQLOLEDB.DLL'))
b=p.read_bytes();pe=pefile.PE(data=b);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
base=pe.OPTIONAL_HEADER.ImageBase;r=0x75371d2b-base;print('FILE',len(b),'BASE',hex(base),'RVA',hex(r))
for s in pe.sections:print(s.Name,hex(s.VirtualAddress),hex(s.Misc_VirtualSize),hex(s.SizeOfRawData),hex(s.PointerToRawData))
for e in pe.DIRECTORY_ENTRY_IMPORT:
 print(e.dll,[(i.name,hex(i.address-base))for i in e.imports if i.name and (b'Interlocked' in i.name or i.name in (b'GetProcAddress',b'GetModuleHandleA'))])
o=pe.get_offset_from_rva(r-13);print('HELPER',[(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)for i in md.disasm(b[o:o+70],r-13)])
md.skipdata=True
for s in pe.sections:
 if s.Characteristics&0x20000000:
  ins=list(md.disasm(b[s.PointerToRawData:s.PointerToRawData+s.Misc_VirtualSize],s.VirtualAddress))
  print('UNSUPPORTED',[(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)for i in ins if any(x in i.mnemonic for x in ['cmpxchg','xadd','bswap','cpuid'])])
