"""Execute extracted GetSystemInfo machine code with captured GetWinFlags.

This does not call or change either guest. Only the Win16 thunk is stubbed;
the actual installed KERNEL32 implementation fills SYSTEM_INFO in Unicorn.
"""
from pathlib import Path
import json, struct, sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'xp486-cpuid/tools/python'))
import pefile, capstone
from unicorn import Uc, UC_ARCH_X86, UC_MODE_32, UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_ESP, UC_X86_REG_EIP, UC_X86_REG_EAX

results=[]
input_path=Path(sys.argv[1]) if len(sys.argv)>1 else root/'live-winflags.json'
for capture in json.loads(input_path.read_text()):
    label=capture['system']
    pe=pefile.PE(str(root/label/'installed/WINDOWS/SYSTEM/KERNEL32.DLL'))
    base=pe.OPTIONAL_HEADER.ImageBase
    export=next(e.address for e in pe.DIRECTORY_ENTRY_EXPORT.symbols if e.name==b'GetSystemInfo')
    instructions=list(capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32).disasm(pe.get_data(export,192),base+export))
    thunk=int(next(i.op_str for i in instructions if i.mnemonic=='call'),16)
    flags=int(capture['winflags'],16)
    uc=Uc(UC_ARCH_X86,UC_MODE_32)
    uc.mem_map(base,(pe.OPTIONAL_HEADER.SizeOfImage+4095)&~4095)
    uc.mem_write(base,pe.get_memory_mapped_image())
    uc.mem_map(0x100000,0x20000)
    stop,buffer,stack=0x100000,0x101000,0x110000
    uc.mem_write(stack,struct.pack('<II',stop,buffer))
    uc.reg_write(UC_X86_REG_ESP,stack)
    def hook(uc,address,size,data):
        if address==thunk:
            sp=uc.reg_read(UC_X86_REG_ESP)
            ret=struct.unpack('<I',uc.mem_read(sp,4))[0]
            uc.reg_write(UC_X86_REG_EAX,flags)
            uc.reg_write(UC_X86_REG_ESP,sp+4)
            uc.reg_write(UC_X86_REG_EIP,ret)
        elif uc.mem_read(address,2)==b'\x0f\xa2':
            raise AssertionError('Unexpected CPUID execution for a captured 386')
    uc.hook_add(UC_HOOK_CODE,hook)
    uc.emu_start(base+export,stop,count=1000)
    system_info=bytes(uc.mem_read(buffer,36))
    cpu_type=struct.unpack_from('<I',system_info,0x18)[0]
    level,revision=struct.unpack_from('<HH',system_info,0x20)
    expected=int(sys.argv[3]) if len(sys.argv)>3 else {'me':486,'98fe':386}[label]
    assert cpu_type==expected
    assert level==revision==0
    results.append({'system':label,'input_GetWinFlags':hex(flags),'executed_export':hex(base+export),'stubbed_Win16_thunk':hex(thunk),'dwProcessorType':cpu_type,'wProcessorLevel':level,'wProcessorRevision':revision,'CPUID_executed':False,'system_info_hex':system_info.hex()})
dest=Path(sys.argv[2]) if len(sys.argv)>2 else root/'verified-api-results.json'
dest.write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
