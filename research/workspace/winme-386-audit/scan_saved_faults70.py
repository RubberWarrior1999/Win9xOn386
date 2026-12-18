from pathlib import Path
import sys,struct,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/post-cmpxchg-live'
ram=(out/'guest-ram-after.bin').read_bytes();pd=0x4db000
u=lambda p:struct.unpack_from('<I',ram,p)[0]
def read(va,n):
    de=u(pd+(va>>22)*4)
    if not de&1:return b''
    te=u((de&0xfffff000)+((va>>12)&1023)*4)
    if not te&1:return b''
    p=(te&0xfffff000)+(va&4095)
    return ram[p:p+n]
md=Cs(CS_ARCH_X86,CS_MODE_32);hits=[]
for st,size in [(0xc25e7000,4096),(0xc0361000,4096)]:
    b=read(st,size)
    for i in range(0,len(b)-48,4):
        pc,cs,flags=struct.unpack_from('<3I',b,i+0x24)
        if cs==0x28 and 0xc0000000<=pc<0xc0400000 and flags&2 and flags<0x100000:
            code=read(pc,40);frame=b[i:i+0x30]
            h={'frame_va':hex(st+i),'eip':hex(pc),'flags':hex(flags),'frame':frame.hex(),'code':code.hex()};hits.append(h)
            print(h)
            print('\n'.join(hex(ins.address)+' '+ins.mnemonic+' '+ins.op_str for ins in md.disasm(code,pc)))
(out/'saved-fault-candidates.json').write_text(json.dumps(hits,indent=2))
