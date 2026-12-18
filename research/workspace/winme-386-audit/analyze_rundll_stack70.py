from pathlib import Path
import sys,struct,collections,json,array
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/rundll32-kernel32-live';ram=(out/'ram.bin').read_bytes();pd=0x6c2000
u=lambda p:struct.unpack_from('<I',ram,p)[0]
def read(va,n):
    result=b''
    while n:
        de=u(pd+(va>>22)*4)
        if not de&1:return result
        te=u((de&0xfffff000)+((va>>12)&1023)*4)
        if not te&1 or(te&0xfffff000)>=len(ram):return result
        p=(te&0xfffff000)+(va&4095);take=min(n,4096-(va&4095));result+=ram[p:p+take];va+=take;n-=take
    return result
mods=[]
for name,base in [('KERNEL32.DLL',0xbff60000),('SHLWAPI.DLL',0x63180000)]:
    b=(out/f'installed/WINDOWS/SYSTEM/{name}').read_bytes();p=pefile.PE(data=b)
    exports=sorted((base+e.address,(e.name or str(e.ordinal).encode()).decode())for e in p.DIRECTORY_ENTRY_EXPORT.symbols if not e.forwarder);mods.append((base,base+p.OPTIONAL_HEADER.SizeOfImage,name,exports))
def label(pc):
    for lo,hi,name,exports in mods:
        if lo<=pc<hi:
            prior=next(((a,n)for a,n in reversed(exports)if a<=pc),None)
            return name+':'+str(prior)+(f'+{hex(pc-prior[0])}'if prior else '')
    return ''
counts=collections.Counter();pages=[]
words=array.array('I');words.frombytes(ram)
physicalcounts=collections.Counter(x for x in words if 0xbff60000<=x<0xbfff0000 or 0x63180000<=x<0x631d0000)
for pc,n in physicalcounts.most_common(30):print('PHYSICAL COMMON',hex(pc),n,label(pc))
for pc,n in physicalcounts.most_common(5):
    needle=struct.pack('<I',pc);pos=0;examples=[]
    while (pos:=ram.find(needle,pos))>=0 and len(examples)<4:
        examples.append((hex(pos),ram[max(0,pos-32):pos+48].hex()));pos+=4
    print('EXAMPLES',hex(pc),examples)
for va in range(0x540000,0x640000,4096):
    b=read(va,4096)
    for i in range(0,len(b)-3,4):
        pc=struct.unpack_from('<I',b,i)[0]
        if any(lo<=pc<hi for lo,hi,_,_ in mods):counts[pc]+=1
for pc,n in counts.most_common(25):print('COMMON',hex(pc),n,label(pc))
for va in [0x541000,0x550000,0x580000,0x600000,0x63f000]:
    b=read(va,128);print('STACK',hex(va),[(hex(va+i),hex(struct.unpack_from('<I',b,i)[0]),label(struct.unpack_from('<I',b,i)[0]))for i in range(0,len(b)-3,4)])
md=Cs(CS_ARCH_X86,CS_MODE_32)
for pc,n in counts.most_common(12):print('CODE',hex(pc),[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(read(pc-12,48),pc-12)])
(out/'stack-common.json').write_text(json.dumps([(hex(p),n,label(p))for p,n in counts.most_common()],indent=2))
