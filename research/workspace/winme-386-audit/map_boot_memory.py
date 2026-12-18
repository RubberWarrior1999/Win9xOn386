from pathlib import Path
import struct,json,sys,collections
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure'
ram=(out/'guest-ram-first-protected.bin').read_bytes(); glob=(out/'host-cpu-globals.bin').read_bytes()
u=lambda p:struct.unpack_from('<I',ram,p)[0]
trace=json.loads((out/'boot-trace.json').read_text()); pcs=collections.Counter(s[4] for s in trace['samples'] if s[1]&1)
print('Common PC:',[(hex(pc),count) for pc,count in pcs.most_common(15)])
candidates=[]
for pd in range(0,len(ram)-4096,4096):
    de=u(pd+768*4)
    if not de&1 or de&0x80 or (de&0xfffff000)>=len(ram):continue
    pt=de&0xfffff000
    e=u(pt+0x370*4)
    if not e&1 or (e&0xfffff000)>=len(ram):continue
    physical=(e&0xfffff000)+0x125
    code=ram[physical:physical+16]
    if code==bytes(16):continue
    candidates.append({'pd':pd,'pt':pt,'physical':physical,'code':code.hex(),'global_offsets':[hex(0x419c000+p) for p in range(0,len(glob)-4,4) if struct.unpack_from('<I',glob,p)[0]&0xfffff000==pd]})
print('Candidates',json.dumps(candidates,indent=2))
(out/'page-directory-candidates.json').write_text(json.dumps(candidates,indent=2))
md=Cs(CS_ARCH_X86,CS_MODE_32)
for c in candidates[:6]:
    pd=c['pd']
    print('PD',hex(pd))
    for va in [0xc0370125,0xc0009900,0xc0009980,0xc0218060,0xc021d090]:
        de=u(pd+(va>>22)*4)
        if not de&1 or (de&0xfffff000)>=len(ram):continue
        e=u((de&0xfffff000)+((va>>12)&1023)*4)
        if not e&1 or (e&0xfffff000)>=len(ram):continue
        phys=(e&0xfffff000)+(va&4095)
        print('VA',hex(va),'physical',hex(phys),'bytes',ram[phys:phys+32].hex())
        print('\n'.join(hex(i.address)+' '+i.mnemonic+' '+i.op_str for i in md.disasm(ram[phys:phys+96],va)))
