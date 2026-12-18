from pathlib import Path
import sys,struct,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/rundll32-kernel32-live'
ram=(out/'ram.bin').read_bytes();md=Cs(CS_ARCH_X86,CS_MODE_32)
u=lambda p:struct.unpack_from('<I',ram,p)[0]
def read(pd,va,n):
    result=b''
    while n:
        de=u(pd+(va>>22)*4)
        if not de&1 or (de&0xfffff000)>=len(ram):return result
        te=u((de&0xfffff000)+((va>>12)&1023)*4)
        if not te&1 or (te&0xfffff000)>=len(ram):return result
        phy=(te&0xfffff000)+(va&4095);take=min(n,4096-(va&4095));result+=ram[phy:phy+take];va+=take;n-=take
    return result
pds=[p for p in range(0,len(ram),4096)if read(p,0xbff60000,2)==b'MZ']
print('PDs mapping KERNEL32',list(map(hex,pds)))
assert pds;pd=0x514000 if 0x514000 in pds else pds[0]
hits=[]
for code in [0xc000001d,0xc0000005,0xc0000096,0xc0000094,0xc0000095,0xc00000fd]+list(range(0xc000008c,0xc0000094)):
    needle=struct.pack('<I',code);pos=0
    while (pos:=ram.find(needle,pos))>=0:
        at=pos;pos+=4
        if at+80>len(ram):continue
        c,flags,ptr,pc,num=struct.unpack_from('<5I',ram,at)
        if flags<=0x3f and 0x400000<=pc<0xc0000000 and num<=15:
            b=read(pd,pc,48);h={'record_physical':hex(at),'code':hex(c),'pc':hex(pc),'parameter_count':num,'parameters':[hex(u(at+20+i*4))for i in range(num)],'bytes':b.hex(),'disassembly':[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(b,pc)]};hits.append(h);print(h)
(out/'exception-analysis.json').write_text(json.dumps({'pd':pd,'hits':hits},indent=2))
for needle in [b'KERNEL32',b'RUNDLL32',b'Rundll32']:
    p=0;matches=[]
    while (p:=ram.find(needle,p))>=0:
        matches.append(hex(p));p+=len(needle)
    print('Names',needle,matches[:40])
contexts=[]
for at in range(0,len(ram)-24,4):
    pc,cs,flags,esp,ss=struct.unpack_from('<5I',ram,at)
    if 0xbff60000<=pc<0xbfff0000 and cs<0x2000 and cs&3==3 and flags&2 and flags<0x40000 and ss<0x2000 and ss&3==3 and 0<esp<0xc4000000:
        b=read(pd,pc,32);h={'at':hex(at),'pc':hex(pc),'cs':hex(cs),'flags':hex(flags),'esp':hex(esp),'ss':hex(ss),'prior':ram[max(0,at-0xb0):at].hex(),'code':b.hex(),'disassembly':[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(b,pc)]};contexts.append(h);print('CONTEXT',h)
(out/'context-candidates.json').write_text(json.dumps(contexts,indent=2))
for h in hits:
    at=int(h['record_physical'],16);print('RECORD AROUND',hex(at),[(hex(i-at),hex(u(i)))for i in range(max(0,at-192),at+128,4)])
