from pathlib import Path
import sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile,capstone
p=next((Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/regsvr32-mtxdm-live/installed').rglob('MTXDM.DLL'))
b=p.read_bytes();pe=pefile.PE(data=b);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);base=pe.OPTIONAL_HEADER.ImageBase
print('FILE',len(b),'BASE',hex(base))
for s in pe.sections:print(s.Name,hex(s.VirtualAddress),hex(s.Misc_VirtualSize),hex(s.SizeOfRawData),hex(s.PointerToRawData))
for e in pe.DIRECTORY_ENTRY_IMPORT:
 print(e.dll,[(i.name,hex(i.address-base))for i in e.imports if i.name and (b'Interlocked' in i.name or i.name in (b'GetProcAddress',b'GetModuleHandleA'))])
md.skipdata=True
for s in pe.sections:
 if s.Characteristics&0x20000000:
  ins=list(md.disasm(b[s.PointerToRawData:s.PointerToRawData+s.Misc_VirtualSize],s.VirtualAddress))
  bad=[i for i in ins if any(x in i.mnemonic for x in ['cmpxchg','xadd','bswap','cpuid'])]
  print('UNSUPPORTED',[(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)for i in bad])
  for i in bad:
   r=i.address-13;o=pe.get_offset_from_rva(r);print('AROUND',hex(i.address),[(hex(k.address),k.bytes.hex(),k.mnemonic,k.op_str)for k in md.disasm(b[o:o+48],r)])
