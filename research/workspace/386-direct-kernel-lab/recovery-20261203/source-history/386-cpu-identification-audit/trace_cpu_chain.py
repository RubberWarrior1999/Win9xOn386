"""Read-only disassembly of the CPU reporting chain in extracted binaries."""
from pathlib import Path
import json,struct,sys,hashlib
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'xp486-cpuid/tools/python'))
import capstone,pefile

lines=[]
hashes=[]
def block(title,path,offset,size,bits,origin=None):
    b=path.read_bytes()
    hashes.append({'path':str(path),'sha256':hashlib.sha256(b).hexdigest()})
    lines.append('\n'+title+'\nFILE: '+str(path)+'\nFILE OFFSET: '+hex(offset))
    md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16 if bits==16 else capstone.CS_MODE_32)
    data=b[offset:offset+size];at=0;address=offset if origin is None else origin
    while at<len(data):
        i=next(md.disasm(data[at:],address+at,count=1),None)
        if i is None:break
        lines.append(f'{i.address:08x} {i.bytes.hex():24} {i.mnemonic} {i.op_str}')
        at+=i.size
        if bits==32 and i.bytes==b'\xcd\x20' and at+4<=len(data):
            service=struct.unpack_from('<I',data,at)[0]
            lines.append(f'{address+at:08x} {data[at:at+4].hex():24} dd 0x{service:08x} ; VxD service operand, not instructions')
            at+=4

block('Me ORIGINAL DOS loader: unconditional 486 flag',root.parent/'winme-386-audit/payload/vmm32.vxd',0x1074,64,16)
block('98 FE INSTALLED DOS loader: conditional 486 flag',root/'98fe/vmm-extraction/WINDOWS/SYSTEM/VMM32.VXD',0x18cb,64,16)
block('98 FE DOS loader CPU detection: EFLAGS.AC',root/'98fe/vmm-extraction/WINDOWS/SYSTEM/VMM32.VXD',0x12e8,90,16)
block('Me VMM: boot flag to internal system flags',root/'me/vmm-object-21.bin',0x101f0,160,32)
block('Me VMM: service 000100BB flags source',root/'me/vmm-object-06.bin',0x10ac,48,32)
block('Me VMM: DPMI int 2F/1687 CPU family',root/'me/vmm-object-06.bin',0x1a40,76,32)
block('Me VMM: DPMI int 31/0400 CPU family',root/'me/vmm-object-07.bin',0xc82,64,32)
krnl=root/'me/installed/WINDOWS/SYSTEM/KRNL386.EXE'
b=krnl.read_bytes();ne=struct.unpack_from('<I',b,60)[0]
table=ne+struct.unpack_from('<H',b,ne+0x22)[0]
shift=struct.unpack_from('<H',b,ne+0x32)[0]
seg1=struct.unpack_from('<H',b,table)[0]<<shift
block('Me KRNL386 startup: int 2F/1687 to GetWinFlags family',krnl,seg1+0xca70,96,16,0xca70)
dx=root/'me/installed/WINDOWS/SYSTEM/DXDIAG.EXE'
pe=pefile.PE(str(dx));base=pe.OPTIONAL_HEADER.ImageBase
block('Me DXDIAG: processor-type 386/486 text selection',dx,pe.get_offset_from_rva(0x17198),112,32,base+0x17198)
block('Me DXDIAG: no-CPUID vendor default',dx,pe.get_offset_from_rva(0x1762a),36,32,base+0x1762a)
for va in [0x1005624,0x100561c,0x10055d4]:
    text=pe.get_data(va-base,40).split(b'\0')[0].decode('ascii')
    lines.append(f'DXDIAG string {va:#x}: {text!r}')

# Translate an observed VMM virtual address using the captured page tables.
ram=(root.parent/'winme-386-audit/reports/install-386-v2/boot-failure/cpu-identity-live70/ram.bin').read_bytes()
pd=0x588000;va=0xc0263050
de=struct.unpack_from('<I',ram,pd+(va>>22)*4)[0]
te=struct.unpack_from('<I',ram,(de&~4095)+((va>>12)&1023)*4)[0]
assert de&1 and te&1
physical=(te&~4095)+(va&4095)
flags=struct.unpack_from('<I',ram,physical)[0]
evidence={'system':'me','snapshot_page_directory':hex(pd),'VMM_system_flags_virtual':hex(va),'physical':hex(physical),'value':hex(flags),'486_or_later_bit_00010000':bool(flags&0x10000)}
assert flags&0x10000
lines.append('\nLIVE VMM FLAGS: '+json.dumps(evidence))
(root/'cpu-chain-disassembly.txt').write_text('\n'.join(lines),encoding='utf-8')
(root/'cpu-chain-evidence.json').write_text(json.dumps({'live_VMM_flags':evidence,'source_hashes':hashes},indent=2),encoding='utf-8')
print(json.dumps(evidence,indent=2))
print('Saved cpu-chain-disassembly.txt and cpu-chain-evidence.json')
