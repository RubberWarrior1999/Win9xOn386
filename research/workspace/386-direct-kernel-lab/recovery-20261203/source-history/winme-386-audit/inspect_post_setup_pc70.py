from pathlib import Path
import sys,struct,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import capstone
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure/post-setup-gray-live70'
ram=(out/'ram.bin').read_bytes();snapshot=json.loads((out/'snapshot.json').read_text());pc=int(snapshot['registers']['pc'],16)
u=lambda p:struct.unpack_from('<I',ram,p)[0]
def read(pd,va,n):
 r=b''
 while n:
  de=u(pd+(va>>22)*4)
  if not de&1 or (de&0xfffff000)>=len(ram):return r
  te=u((de&0xfffff000)+((va>>12)&1023)*4)
  if not te&1 or (te&0xfffff000)>=len(ram):return r
  p=(te&0xfffff000)+(va&4095);take=min(n,4096-(va&4095));r+=ram[p:p+take];va+=take;n-=take
 return r
pds=[p for p in range(0,len(ram),4096)if read(p,0xbff60000,2)==b'MZ']
pd=next(p for p in pds if len(read(p,pc,32))==32)
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
for base in range(pc&~65535,max(0x400000,(pc&~65535)-0x400000),-65536):
 h=read(pd,base,4096)
 if len(h)<4096 or h[:2]!=b'MZ':continue
 peoff=struct.unpack_from('<I',h,60)[0]
 if peoff+0xf8>=4096 or h[peoff:peoff+4]!=b'PE\0\0':continue
 size=struct.unpack_from('<I',h,peoff+24+56)[0]
 if not base<=pc<base+size:continue
 export=struct.unpack_from('<I',h,peoff+24+96)[0];e=read(pd,base+export,40)
 name=read(pd,base+struct.unpack_from('<I',e,12)[0],128).split(b'\0')[0]if len(e)==40 else b'no export'
 print('ACTIVE DLL',hex(base),name, 'RVA',hex(pc-base))
 print('CODE',[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(read(pd,pc-24,96),pc-24)])
 break
sp=int(snapshot['registers']['esp'],16);stack=read(pd,sp,128)
print('STACK', [hex(x)for x in struct.unpack('<'+'I'*(len(stack)//4),stack)])
