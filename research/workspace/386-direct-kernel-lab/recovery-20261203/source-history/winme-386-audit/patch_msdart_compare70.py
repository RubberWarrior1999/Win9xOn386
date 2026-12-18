"""Replace two inline MSDART32 CMPXCHG sites, preserving subsequent flags."""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
import pefile,capstone
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure/runtime-patch'
original=(out.parent/'regsvr32-msdart-live/installed/WINDOWS/SYSTEM/MSDART32.DLL').read_bytes();b=bytearray(original);pe=pefile.PE(data=b)
imports={i.name:i.address-pe.OPTIONAL_HEADER.ImageBase for e in pe.DIRECTORY_ENTRY_IMPORT for i in e.imports if i.name}
assert imports[b'GetProcAddress']==0x103c and imports[b'GetModuleHandleA']==0x1040
sec=pe.sections[0];cursor=sec.VirtualAddress+sec.Misc_VirtualSize;ks=Ks(KS_ARCH_X86,KS_MODE_32);patches=[]
for src,tail in [(0x18a3,'test eax,eax'),(0x1ef2,'cmp eax,edx')]:
 needle=bytes.fromhex('f00fb10e'+('85c0'if src==0x18a3 else '3bc2'));assert len(needle)==6
 off=pe.get_offset_from_rva(src);assert b[off:off+6]==needle
 dll=b'KERNEL32.DLL\0';proc=b'InterlockedCompareExchange\0';dr=cursor+128;pr=dr+len(dll)
 asm=f'''push ecx;push edx;push ebx;push eax;call here;here:pop ebx;sub ebx,{cursor+9};
 lea eax,[ebx+{dr}];push eax;call dword ptr [ebx+{imports[b'GetModuleHandleA']}];
 lea edx,[ebx+{pr}];push edx;push eax;call dword ptr [ebx+{imports[b'GetProcAddress']}];
 push dword ptr [esp];push dword ptr [esp+16];push esi;call eax;
 add esp,4;pop ebx;pop edx;pop ecx;{tail};jmp {src+6}'''
 code=bytes(ks.asm(asm,addr=cursor)[0]);assert len(code)<=128
 stub=code+bytes(128-len(code))+dll+proc;co=pe.get_offset_from_rva(cursor)
 assert cursor+len(stub)<=sec.VirtualAddress+sec.SizeOfRawData and b[co:co+len(stub)]==bytes(len(stub))
 jump=bytes(ks.asm(f'jmp {cursor}',addr=src)[0])+b'\x90';assert len(jump)==6
 b[off:off+6]=jump;b[co:co+len(stub)]=stub;patches.append((src,needle,cursor,stub,jump));cursor=(cursor+len(stub)+15)&~15
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.skipdata=True;checks=0
for i in md.disasm(original[sec.PointerToRawData:sec.PointerToRawData+sec.Misc_VirtualSize],sec.VirtualAddress):
 if i.mnemonic.startswith('j')or i.mnemonic=='call':
  try:t=int(i.op_str,16)
  except ValueError:continue
  checks+=1;assert not any(src<t<src+6 for src,*_ in patches)
for block in pe.DIRECTORY_ENTRY_BASERELOC:
 for rel in block.entries:assert not any(src<=rel.rva<src+6 for src,*_ in patches)
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EFLAGS]
def run(base,p,case,flags,patched):
 src,needle,cr,stub,jump=p;acc,mem,exchange,edx=case
 uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(base,0x7000);uc.mem_map(0x200000,0x3000);uc.mem_map(0x300000,0x1000)
 uc.mem_write(base+src,jump if patched else needle)
 if patched:
  uc.mem_write(base+cr,stub)
  uc.mem_write(base+imports[b'GetModuleHandleA'],struct.pack('<I',0x300000));uc.mem_write(base+imports[b'GetProcAddress'],struct.pack('<I',0x300020))
  uc.mem_write(0x300000,bytes.fromhex('b900efcdabbaba98fedcb80000f6bfc20400'))
  uc.mem_write(0x300020,bytes.fromhex('b900efcdabbaba98fedcb840003000c20800'))
  uc.mem_write(0x300040,bytes.fromhex('8b4c24048b5424088b44240cf00fb111c20c00'))
  def hook(u,addr,size,data):
   sp=u.reg_read(UC_X86_REG_ESP)
   if addr==0x300000:
    ptr=struct.unpack('<I',u.mem_read(sp+4,4))[0];assert bytes(u.mem_read(ptr,13))==b'KERNEL32.DLL\0'
   if addr==0x300020:
    handle,ptr=struct.unpack('<II',u.mem_read(sp+4,8));assert handle==0xbff60000
    assert bytes(u.mem_read(ptr,27))==b'InterlockedCompareExchange\0'
  uc.hook_add(UC_HOOK_CODE,hook)
 for n,r in enumerate(regs[:-1]):uc.reg_write(r,0x12345678+n)
 uc.reg_write(UC_X86_REG_EAX,acc);uc.reg_write(UC_X86_REG_ECX,exchange);uc.reg_write(UC_X86_REG_EDX,edx)
 uc.reg_write(UC_X86_REG_ESI,0x200000);uc.reg_write(UC_X86_REG_ESP,0x202000);uc.reg_write(UC_X86_REG_EFLAGS,flags)
 uc.mem_write(0x200000,struct.pack('<I',mem));uc.mem_write(0x202000,b'\xa5'*64)
 uc.emu_start(base+src,base+src+6,count=100)
 return [uc.reg_read(r)for r in regs]+[bytes(uc.mem_read(0x200000,4)).hex(),bytes(uc.mem_read(0x202000,64)).hex()]
vals=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678];rng=random.Random(386)
cases=[(a,m,e,0x8159c0cc)for a in vals for m in vals for e in vals]+[tuple(rng.getrandbits(32)for _ in range(4))for _ in range(200)]
tests=0
for p in patches:
 for base in [pe.OPTIONAL_HEADER.ImageBase,0x10000000]:
  for flags in [0x202,0x246,0x602,0x697]:
   for case in cases:
    assert run(base,p,case,flags,False)==run(base,p,case,flags,True),(base,p[0],case,flags)
    tests+=1
struct.pack_into('<I',b,sec.get_file_offset()+8,cursor-sec.VirtualAddress);assert len(b)==len(original)
(out/'MSDART32-386.DLL').write_bytes(b)
report={'fault_pc':'0x79cd18a3','exception':'C000001D','sites':[{'rva':hex(p[0]),'stub_rva':hex(p[2]),'size':len(p[3])}for p in patches],
 'semantic_tests':tests,'direct_branch_checks':checks,'preserved':'all registers, stack, memory result and flags after displaced TEST/CMP; no new relocations/imports; file size unchanged',
 'original_sha256':hashlib.sha256(original).hexdigest(),'sha256':hashlib.sha256(b).hexdigest()}
(out/'msdart-compare-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
