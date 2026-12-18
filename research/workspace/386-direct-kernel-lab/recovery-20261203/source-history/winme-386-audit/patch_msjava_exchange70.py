"""Replace Java's CMPXCHG exchange loop with 386 memory XCHG.
Retains final EAX/ECX/EDX, nonvolatile registers, stack cleanup and status flags.
No CPUID changes: surrounding dispatch/exception handling remains unchanged.
"""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
root=Path(__file__).resolve().parent;r=root/'reports/install-386-v2/boot-failure'
src=r/'java-stage70/installed/WINDOWS/SYSTEM/MSJAVA.DLL';old=src.read_bytes();pe=pefile.PE(data=old)
rva=0x1860;off=pe.get_offset_from_rva(rva)
original=bytes.fromhex('8b4c24048b5424088b010fb11175fbc20800')
replacement=bytes.fromhex('8b4c24048b5424088bc287013bc0c2080090')
assert len(original)==len(replacement)==18 and old[off:off+18]==original
new=old[:off]+replacement+old[off+18:];assert len(new)==len(old)
uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(0x100000,0x1000);uc.mem_map(0x200000,0x1000);uc.mem_map(0x300000,0x1000);uc.mem_map(0x400000,0x1000)
sp=0x200800;ptr=0x300400;stop=0x400000;uc.mem_write(0x100000,replacement)
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP]
rng=random.Random(386);edge=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678,0x87654321,0xfffffffe]
cases=[(a,b)for a in edge for b in edge]+[(rng.getrandbits(32),rng.getrandbits(32))for _ in range(8192)]
for a,b in cases:
 initial=[rng.getrandbits(32)for _ in regs];eflags=0x202|(rng.getrandbits(12)&0x8d5)
 for reg,value in zip(regs,initial):uc.reg_write(reg,value)
 uc.reg_write(UC_X86_REG_EFLAGS,eflags);uc.reg_write(UC_X86_REG_ESP,sp)
 uc.mem_write(sp,struct.pack('<III',stop,ptr,b));uc.mem_write(ptr,struct.pack('<I',a))
 uc.emu_start(0x100000,stop,count=20)
 assert uc.reg_read(UC_X86_REG_EAX)==a and uc.reg_read(UC_X86_REG_ECX)==ptr and uc.reg_read(UC_X86_REG_EDX)==b
 assert [uc.reg_read(reg)for reg in regs[3:]]==initial[3:]
 assert struct.unpack('<I',uc.mem_read(ptr,4))[0]==b and uc.reg_read(UC_X86_REG_ESP)==sp+12
 assert uc.reg_read(UC_X86_REG_EFLAGS)&0x8d5==0x44
 assert uc.reg_read(UC_X86_REG_EFLAGS)&~0x8d5==eflags&~0x8d5
out=r/'runtime-patch/MSJAVA-386.DLL';out.write_bytes(new)
j={'file':str(out),'rva':hex(rva),'original':original.hex(),'replacement':replacement.hex(),'exchange_semantic_cases':len(cases),'file_size_unchanged':len(new),'imports_exports_relocations_unchanged':True,'cpuid_sites_unchanged':True,'sha256':hashlib.sha256(new).hexdigest()}
(out.parent/'msjava-patch.json').write_text(json.dumps(j,indent=2));print(json.dumps(j,indent=2))
