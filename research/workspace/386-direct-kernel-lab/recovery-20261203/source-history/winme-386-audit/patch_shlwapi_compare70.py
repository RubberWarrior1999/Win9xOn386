"""Route SHLWAPI's captured inline CMPXCHG helper to KERNEL32's existing API."""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
import pefile
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
out=Path(__file__).resolve().parent/'reports/install-386-v2/boot-failure/runtime-patch'
original=(out.parent/'installed/WINDOWS/SYSTEM/SHLWAPI.DLL').read_bytes();b=bytearray(original);pe=pefile.PE(data=b);text=pe.sections[0]
imports={i.name:i.address-pe.OPTIONAL_HEADER.ImageBase for e in pe.DIRECTORY_ENTRY_IMPORT for i in e.imports if i.name}
assert imports[b'GetModuleHandleA']==0x1164 and imports[b'GetProcAddress']==0x139c
src_rva=0x172a5;src=pe.get_offset_from_rva(src_rva)
needle=bytes.fromhex('558bec8b4d088b550c8b4510f00fb1115dc20c00');assert b[src:src+len(needle)]==needle
cave_rva=text.VirtualAddress+text.Misc_VirtualSize;cave=text.PointerToRawData+text.Misc_VirtualSize
dll=b'KERNEL32.DLL\0';proc=b'InterlockedCompareExchange\0';dll_rva=cave_rva+128;proc_rva=dll_rva+len(dll)
asm=f'''push ebx;call here;here:pop ebx;sub ebx,{cave_rva+6};
lea eax,[ebx+{dll_rva}];push eax;call dword ptr [ebx+{imports[b'GetModuleHandleA']}];
lea edx,[ebx+{proc_rva}];push edx;push eax;call dword ptr [ebx+{imports[b'GetProcAddress']}];
push dword ptr [esp+16];push dword ptr [esp+16];push dword ptr [esp+16];call eax;pop ebx;ret 12'''
ks=Ks(KS_ARCH_X86,KS_MODE_32);code=bytes(ks.asm(asm,addr=cave_rva)[0]);assert len(code)<=128
stub=code+bytes(128-len(code))+dll+proc
assert text.Misc_VirtualSize+len(stub)<=text.SizeOfRawData and bytes(b[cave:cave+len(stub)])==bytes(len(stub))
jump=bytes(ks.asm(f'jmp {cave_rva}',addr=src_rva)[0]);assert len(jump)==5
# API-contract comparison, including relocation of SHLWAPI to a different base.
compare_code=bytes.fromhex('8b4c24048b5424088b44240c0fb111c20c00')
regs=[UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP]
def run(base,acc,mem,exchange,patched):
    uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(base,0x50000);uc.mem_map(0x200000,0x2000);uc.mem_map(0x300000,0x1000)
    uc.mem_write(base+src_rva,jump if patched else needle)
    if patched:
        uc.mem_write(base+cave_rva,stub)
        uc.mem_write(base+imports[b'GetModuleHandleA'],struct.pack('<I',0x300000));uc.mem_write(base+imports[b'GetProcAddress'],struct.pack('<I',0x300010))
        uc.mem_write(0x300000,bytes.fromhex('b80000f6bfc20400'));uc.mem_write(0x300010,bytes.fromhex('b820003000c20800'));uc.mem_write(0x300020,compare_code)
    for i,r in enumerate(regs):uc.reg_write(r,0x12345678+i)
    uc.reg_write(UC_X86_REG_ESP,0x201000);uc.reg_write(UC_X86_REG_EFLAGS,0x246)
    uc.mem_write(0x201000,struct.pack('<4I',base+0x4f000,0x200000,exchange,acc));uc.mem_write(0x200000,struct.pack('<I',mem))
    uc.emu_start(base+src_rva,base+0x4f000,count=100)
    return [uc.reg_read(r)for r in regs]+[bytes(uc.mem_read(0x200000,4)).hex()]
values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678];random.seed(386)
cases=[(a,m,e)for a in values for m in values for e in values]+[(random.getrandbits(32),random.getrandbits(32),random.getrandbits(32))for _ in range(200)]
for base in [pe.OPTIONAL_HEADER.ImageBase,0x10000000]:
    for acc,mem,exchange in cases:assert run(base,acc,mem,exchange,False)==run(base,acc,mem,exchange,True),(base,acc,mem,exchange)
b[src:src+5]=jump;b[cave:cave+len(stub)]=stub;struct.pack_into('<I',b,text.get_file_offset()+8,text.Misc_VirtualSize+len(stub))
(out/'SHLWAPI-386.DLL').write_bytes(b)
report={'fault_address':'0x631972b1','exception':'STATUS_ILLEGAL_INSTRUCTION','helper_rva':hex(src_rva),'stub_rva':hex(cave_rva),'stub_size':len(stub),'method':'Resolve KERNEL32.InterlockedCompareExchange through existing imports and call its patched VxD path','abi_tests':len(cases)*2,'tested_bases':['0x63180000','0x10000000'],'preserved':'return value, memory result, EBX/ESI/EDI/EBP and stack; volatile registers and arithmetic flags follow the Windows API contract','file_size_unchanged':len(b)==len(original),'sha256':hashlib.sha256(b).hexdigest()}
(out/'shlwapi-compare-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
