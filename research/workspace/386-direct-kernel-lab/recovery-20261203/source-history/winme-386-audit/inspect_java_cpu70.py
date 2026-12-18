"""Map sampled guest code to module exports using an existing read-only RAM capture."""
from pathlib import Path
import struct,sys,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
root=Path(__file__).resolve().parent;folder=sys.argv[1];ram=(root/'reports/install-386-v2/boot-failure'/folder/'ram.bin').read_bytes()
u=lambda p:struct.unpack_from('<I',ram,p)[0]
def read(pd,va,n):
 result=b''
 while n:
  de=u(pd+(va>>22)*4)
  if not de&1 or (de&0xfffff000)>=len(ram):return result
  te=u((de&0xfffff000)+((va>>12)&1023)*4)
  if not te&1 or (te&0xfffff000)>=len(ram):return result
  p=(te&0xfffff000)+(va&4095);take=min(n,4096-(va&4095));result+=ram[p:p+take];va+=take;n-=take
 return result
pd=next(p for p in range(0,len(ram),4096)if read(p,0xbff60000,2)==b'MZ')
md=Cs(CS_ARCH_X86,CS_MODE_32)
for addr in [0x79f886fe,0x79f89141,0xc0281b0d]:
 for base in range(addr&~4095,max(0,(addr&~4095)-0x100000),-4096):
  h=read(pd,base,512)
  if h[:2]!=b'MZ':continue
  try:
   peoff=struct.unpack_from('<I',h,60)[0];pe=read(pd,base+peoff,256)
   if pe[:4]!=b'PE\0\0':continue
   size=struct.unpack_from('<I',pe,24+56)[0]
   if addr>=base+size:continue
   er=struct.unpack_from('<I',pe,24+96)[0];ed=read(pd,base+er,40)
   name=read(pd,base+struct.unpack_from('<I',ed,12)[0],128).split(b'\0')[0].decode('ascii',errors='replace')
   print('Module',name,'base',hex(base),'rva',hex(addr-base));break
  except (struct.error,ValueError):continue
 print('Instructions',[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(read(pd,addr-16,64),addr-16)])
