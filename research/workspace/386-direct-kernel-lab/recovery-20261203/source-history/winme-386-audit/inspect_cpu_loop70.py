"""Read-only disassembly around observed guest loop addresses."""
from pathlib import Path
import sys,struct,json,collections
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs,CS_ARCH_X86,CS_MODE_16,CS_MODE_32
root=Path(__file__).resolve().parent;r=root/'reports/install-386-v2/boot-failure'
ram=(r/'normal-explorer-gray70/ram.bin').read_bytes();samples=json.loads((r/'post-setup-gray-second70/execution-samples.json').read_text());u=lambda p:struct.unpack_from('<I',ram,p)[0]
def read(pd,va,n):
 b=b''
 while n:
  de=u(pd+(va>>22)*4)
  if not de&1 or(de&0xfffff000)>=len(ram):return b
  te=u((de&0xfffff000)+((va>>12)&1023)*4)
  if not te&1 or(te&0xfffff000)>=len(ram):return b
  p=(te&0xfffff000)+(va&4095);take=min(n,4096-(va&4095));b+=ram[p:p+take];va+=take;n-=take
 return b
pd=next(p for p in range(0,len(ram),4096)if read(p,0xbff60000,2)==b'MZ')
hot=[s for s in samples if s['cs']=='0x1a97'];print('Loop segments',collections.Counter(s['csbase']for s in hot));print('ECX range',min(int(s['ecx'],16)for s in hot),max(int(s['ecx'],16)for s in hot))
base=int(hot[0]['csbase'],16);md=Cs(CS_ARCH_X86,CS_MODE_16)
for addr in [0x6545,0x66bd,0x66ed]:
 print('Code',hex(base+addr));print([(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(read(pd,base+addr,96),addr)])
md=Cs(CS_ARCH_X86,CS_MODE_32);print('Kernel code',[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(read(pd,0xc004a600,96),0xc004a600)])
