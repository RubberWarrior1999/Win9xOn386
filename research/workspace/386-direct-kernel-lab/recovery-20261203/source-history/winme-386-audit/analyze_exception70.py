from pathlib import Path
import struct, json, sys
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from capstone import Cs, CS_ARCH_X86, CS_MODE_32
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/86box70'
t=json.loads((out/'boot-trace.json').read_text())
md=Cs(CS_ARCH_X86,CS_MODE_32)
for name in ['guest-ram-first-protected.bin','guest-ram-after.bin']:
    ram=(out/name).read_bytes()
    def read(va,count):
        de=struct.unpack_from('<I',ram,0x4c8000+(va>>22)*4)[0]
        if not de&1:return b''
        te=struct.unpack_from('<I',ram,(de&0xfffff000)+((va>>12)&1023)*4)[0]
        if not te&1:return b''
        p=(te&0xfffff000)+(va&4095)
        return ram[p:p+count]
    print(name)
    for va in [0xc03611cc,0xc03611dc,0xc0361188]:
        b=read(va,128)
        print('Frame',hex(va),[(hex(i),hex(struct.unpack_from('<I',b,i)[0])) for i in range(0,len(b)-3,4)])
    if name.endswith('after.bin'):
        for f in t['frames'][-30:]:
            state=bytes.fromhex(f['state']); pc=f['cpu'][4]
            print('PC',hex(pc),'ESI',hex(struct.unpack_from('<I',state,24)[0]))
            print('\n'.join(hex(i.address)+' '+i.mnemonic+' '+i.op_str for i in md.disasm(read(pc,40),pc)))
