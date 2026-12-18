from pathlib import Path
import struct,sys,json
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure'/(sys.argv[1]if len(sys.argv)>1 else 'hardware-protection-live')
ram=(out/'ram.bin').read_bytes();state=(out/'cpu.bin').read_bytes();glob=(out/'globals.bin').read_bytes()
u=lambda at:struct.unpack_from('<I',ram,at)[0]
md=Cs(CS_ARCH_X86,CS_MODE_32)
def read(pd,va,n):
    result=b''
    while n:
        de=u(pd+(va>>22)*4)
        if not de&1 or (de&0xfffff000)>=len(ram):return result
        te=u((de&0xfffff000)+((va>>12)&1023)*4)
        if not te&1 or (te&0xfffff000)>=len(ram):return result
        physical=(te&0xfffff000)+(va&4095);take=min(n,4096-(va&4095));result+=ram[physical:physical+take];va+=take;n-=take
    return result
pc=struct.unpack_from('<I',state,0x44)[0];esp=struct.unpack_from('<I',state,16)[0]
pdlist=[]
for pd in range(0,len(ram),4096):
    code=read(pd,pc,16)
    if len(code)==16 and code[:1] in [b'\xf4',b'\xeb'] and read(pd,esp,4):pdlist.append(pd)
print('PD candidates',list(map(hex,pdlist)))
if not pdlist:
    pdlist=[p for p in range(0,len(ram),4096)if read(p,pc,8) and read(p,esp,8) and read(p,0xc0009984,8)]
pd=next((p for p in pdlist if p==0x514000),next((p for p in pdlist if p==0x4db000),pdlist[0]))
print('PD',hex(pd),'globals',[hex(0x5def000+i)for i in range(0,len(glob)-4,4)if struct.unpack_from('<I',glob,i)[0]&0xfffff000==pd])
print('HALT',[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(read(pd,pc-24,64),pc-24)])
stack=read(pd,esp&~4095,4096);start=esp&~4095
print('Stack',[(hex(start+i),hex(struct.unpack_from('<I',stack,i)[0]))for i in range(max(0,(esp&4095)-64),min(4096,(esp&4095)+512),4)])
hits=[]
for va in [start,0xc0361000,0xc25e7000]:
    b=read(pd,va,4096)
    for i in range(0,len(b)-48,4):
        fpc,cs,flags=struct.unpack_from('<3I',b,i+0x24)
        if cs==0x28 and 0xc0000000<=fpc<0xc4000000 and flags&2 and flags<0x100000:
            code=read(pd,fpc,48);h={'frame_va':hex(va+i),'pc':hex(fpc),'flags':hex(flags),'frame':b[i:i+48].hex(),'code':code.hex(),'disassembly':[(hex(ins.address),ins.mnemonic,ins.op_str)for ins in md.disasm(code,fpc)]};hits.append(h);print('Saved frame',h)
(out/'analysis.json').write_text(json.dumps({'pd':pd,'hits':hits},indent=2))
if len(sys.argv)>2:
    va=int(sys.argv[2],16);print('TARGET',hex(va),read(pd,va,48).hex(),[(hex(i.address),i.mnemonic,i.op_str)for i in md.disasm(read(pd,va,48),va)])
for va in range(0xc2900000,0xc2a00000,4096):
    b=read(pd,va,4096)
    if b[:2]==b'MZ':print('MODULE',hex(va),'header',b[:128].hex())
    for needle in [b'.sys',b'.SYS',b'.vxd',b'.VXD',b'.pdb',b'.PDB']:
        at=0
        while (at:=b.find(needle,at))>=0:
            print('NAME',hex(va+at),repr(b[max(0,at-64):at+24]));at+=len(needle)
