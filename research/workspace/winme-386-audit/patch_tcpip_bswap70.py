"""Replace all 15 captured TCPIP BSWAP sites with 386-compatible trampolines."""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
import pefile
from capstone import Cs,CS_ARCH_X86,CS_MODE_32
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/runtime-patch'
original=(out.parent/'hardware-protection-live/installed/WINDOWS/SYSTEM32/DRIVERS/TCPIP.SYS').read_bytes()
b=bytearray(original);pe=pefile.PE(data=b);md=Cs(CS_ARCH_X86,CS_MODE_32);md.detail=True;ks=Ks(KS_ARCH_X86,KS_MODE_32)
sites=[0x13023,0x13755,0x139ec,0x139f3,0x13b36,0x13bc0,0x13d45,0x13daf,0x13e31,0x13ea9,0x13ecb,0x13ed8,0x1b3c1,0x1b57d,0x1b70d]
found=[sec.VirtualAddress+i for sec in pe.sections if sec.Characteristics&0x20000000 for i in range(min(sec.Misc_VirtualSize,len(sec.get_data()))-1) if sec.get_data()[i]==15 and 200<=sec.get_data()[i+1]<=207]
assert found==sites
relocs=[e.rva for block in pe.DIRECTORY_ENTRY_BASERELOC for e in block.entries if e.type==3]
last=pe.sections[-1];assert last.Name.startswith(b'.reloc') and last.PointerToRawData==last.VirtualAddress
align=pe.OPTIONAL_HEADER.FileAlignment;assert align==pe.OPTIONAL_HEADER.SectionAlignment==32
cursor=(len(b)+align-1)//align*align;b+=bytes(cursor-len(b))
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
random.seed(386);values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]+[random.getrandbits(32)for _ in range(64)]
memory=bytes((i*37+i//7)%256 for i in range(0x4000))
def run(base,value,flags,patched):
    uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(base,0x40000);uc.mem_map(0x200000,0x4000);uc.mem_write(0x200000,memory)
    uc.mem_write(base+src,jump+b'\x90'*(length-len(jump)) if patched else stolen)
    if patched:uc.mem_write(base+cursor,stub)
    for r,v in zip(regs,[value,0x200900,0x200800,0x200a00,0x202800,0x201800,0x200b00,0x200c00]):uc.reg_write(r,v)
    uc.reg_write(UC_X86_REG_EFLAGS,flags)
    uc.emu_start(base+src,base+src+length,count=100)
    result=bytes(uc.mem_read(0x200000,0x4000));result=result[:0x27fc]+bytes(4)+result[0x2800:]
    return [uc.reg_read(r)for r in regs]+[uc.reg_read(UC_X86_REG_EFLAGS),result]
reports=[]
for src in sites:
    assert b[src:src+2]==bytes.fromhex('0fc8')
    length=0;instructions=[]
    for ins in md.disasm(original[src:src+16],src):
        instructions.append(ins);length+=ins.size
        if length>=5:break
    assert instructions[0].mnemonic=='bswap' and instructions[0].op_str=='eax'
    assert not any(ins.group(1)or ins.group(2) for ins in instructions[1:])
    assert not any(src<=r<src+length for r in relocs)
    stolen=original[src:src+length]
    swap=bytes(ks.asm('pushfd;xchg al,ah;rol eax,16;xchg al,ah;popfd',addr=cursor)[0])
    stub=swap+stolen[2:];stub+=bytes(ks.asm(f'jmp {src+length}',addr=cursor+len(stub))[0])
    jump=bytes(ks.asm(f'jmp {cursor}',addr=src)[0]);assert len(jump)==5
    for base in [0x100000,0x400000]:
        for value in values:
            for flags in [0x2,0x246,0x293,0xad7]:assert run(base,value,flags,False)==run(base,value,flags,True),(src,base,value,flags)
    b[src:src+length]=jump+b'\x90'*(length-5);b+=stub
    reports.append({'rva':hex(src),'original':stolen.hex(),'stub_rva':hex(cursor),'stub_bytes':stub.hex(),'tests':len(values)*8});cursor+=len(stub)
end=(len(b)+align-1)//align*align;b+=bytes(end-len(b));newsize=end-last.VirtualAddress
struct.pack_into('<I',b,last.get_file_offset()+8,newsize);struct.pack_into('<I',b,last.get_file_offset()+16,newsize)
struct.pack_into('<I',b,last.get_file_offset()+36,(last.Characteristics&~0x02000000)|0x20000000)
struct.pack_into('<I',b,pe.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),end)
updated=pefile.PE(data=b);struct.pack_into('<I',b,updated.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),updated.generate_checksum())
updated=pefile.PE(data=b)
assert updated.OPTIONAL_HEADER.DATA_DIRECTORY[5].VirtualAddress==pe.OPTIONAL_HEADER.DATA_DIRECTORY[5].VirtualAddress
assert updated.OPTIONAL_HEADER.DATA_DIRECTORY[5].Size==pe.OPTIONAL_HEADER.DATA_DIRECTORY[5].Size
assert b[last.PointerToRawData:last.PointerToRawData+pe.OPTIONAL_HEADER.DATA_DIRECTORY[5].Size]==original[last.PointerToRawData:last.PointerToRawData+pe.OPTIONAL_HEADER.DATA_DIRECTORY[5].Size]
(out/'TCPIP-386.SYS').write_bytes(b)
report={'fault_address':'0xc29bed2f','fault_rva':'0x13daf','module':'TCPIP.SYS','instruction':'BSWAP EAX','method':'386 pushfd / xchg AL,AH / rol EAX,16 / xchg AL,AH / popfd with relocated following instructions','patches':reports,'semantic_tests':sum(p['tests']for p in reports),'original_size':len(original),'patched_size':len(b),'relocation_directory_preserved':True,'last_section':'Extended .reloc, made executable and retained in memory; original relocation data unchanged','sha256':hashlib.sha256(b).hexdigest()}
(out/'tcpip-bswap-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
