"""Replace ODBC32's 14 inline CMPXCHG instructions with one API bridge."""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
import pefile,capstone
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
root=Path(__file__).resolve().parent;out=root/'reports/install-386-v2/boot-failure/runtime-patch'
original=(out.parent/'regsvr32-odbc-live/installed/WINDOWS/SYSTEM/ODBC32.DLL').read_bytes();b=bytearray(original);pe=pefile.PE(data=b)
imports={i.name:i.address-pe.OPTIONAL_HEADER.ImageBase for e in pe.DIRECTORY_ENTRY_IMPORT for i in e.imports if i.name}
assert imports[b'GetProcAddress']==0x1080 and imports[b'GetModuleHandleA']==0x1138
sec=pe.sections[0];helper=sec.VirtualAddress+sec.Misc_VirtualSize;ks=Ks(KS_ARCH_X86,KS_MODE_32)
dll=b'KERNEL32.DLL\0';proc=b'InterlockedCompareExchange\0';dr=helper+128;pr=dr+len(dll)
asm=f'''push ecx;push edx;push ebx;push eax;call here;here:pop ebx;sub ebx,{helper+9};
lea eax,[ebx+{dr}];push eax;call dword ptr [ebx+{imports[b'GetModuleHandleA']}];
lea edx,[ebx+{pr}];push edx;push eax;call dword ptr [ebx+{imports[b'GetProcAddress']}];
push dword ptr [esp];push dword ptr [esp+12];push dword ptr [esp+20];call eax;
cmp dword ptr [esp],eax;lea esp,[esp+4];pop ebx;pop edx;pop ecx;ret'''
code=bytes(ks.asm(asm,addr=helper)[0]);assert len(code)<=128
stub=code+bytes(128-len(code))+dll+proc;cursor=helper+len(stub);patches=[];moves=[]
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
sites=[0x222e,0x2296,0x385d,0x1ae26,0x2d0b6,0x2d325,0x2d3ce,0x2d498,0x2d53c,0x2d598,0x2d61b,0x2d661,0x2d735,0x2d79a]
for src in sites:
 off=pe.get_offset_from_rva(src);ins=list(md.disasm(original[off:off+16],src));assert ins[0].mnemonic=='lock cmpxchg' and ins[0].size==4
 displaced=ins[1];assert not (displaced.mnemonic.startswith('j')or displaced.mnemonic=='call');size=4+displaced.size
 needle=original[off:off+size];is_esi=ins[0].op_str=='dword ptr [esi], ecx'
 assert is_esi or ins[0].op_str=='dword ptr [ecx], edx'
 prefix=bytes(ks.asm(f'push ecx;push edx;mov edx,ecx;mov ecx,esi;call {helper};pop edx;pop ecx'if is_esi else f'call {helper}',addr=cursor)[0])
 tr=prefix+displaced.bytes
 if src==0x2d325:
  # The following MOV is also a short-branch target. Keep it in place and
  # displace the preceding MOV EDX,[EBP-8] instead; neither needs relocation.
  src=0x2d322;size=7;off=pe.get_offset_from_rva(src);needle=original[off:off+size]
  assert needle==bytes.fromhex('8b55f8f00fb111')
  tr=bytes.fromhex('8b55f8')+bytes(ks.asm(f'call {helper}',addr=cursor+3)[0])
 tr+=bytes(ks.asm(f'jmp {src+size}',addr=cursor+len(tr))[0])
 for block in pe.DIRECTORY_ENTRY_BASERELOC:
  for rel in block.entries:
   if src<=rel.rva<src+size:
    assert rel.type==3 and rel.rva>=src+4
    moves.append((rel,cursor+len(prefix)+rel.rva-(src+4)))
 jump=bytes(ks.asm(f'jmp {cursor}',addr=src)[0])+b'\x90'*(size-5)
 b[off:off+size]=jump;co=pe.get_offset_from_rva(cursor);assert b[co:co+len(tr)]==bytes(len(tr));b[co:co+len(tr)]=tr
 patches.append((src,size,needle,cursor,tr,jump,is_esi));cursor+=len(tr)
assert cursor<=sec.VirtualAddress+sec.SizeOfRawData
co=pe.get_offset_from_rva(helper);assert b[co:co+len(stub)]==bytes(len(stub));b[co:co+len(stub)]=stub
assert not moves
md.skipdata=True;checks=0
for i in md.disasm(original[sec.PointerToRawData:sec.PointerToRawData+sec.Misc_VirtualSize],sec.VirtualAddress):
 if i.mnemonic.startswith('j')or i.mnemonic=='call':
  try:t=int(i.op_str,16)
  except ValueError:continue
  checks+=1;assert not any(src<t<src+size for src,size,*_ in patches),(hex(i.address),hex(t))
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EFLAGS]
def run(base,p,case,flags,patched):
 src,size,needle,cr,tr,jump,is_esi=p;acc,mem,exchange=case;delta=base-pe.OPTIONAL_HEADER.ImageBase
 uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(base,0x34000);uc.mem_map(0x200000,0x3000);uc.mem_map(0x300000,0x1000)
 n=bytearray(jump if patched else needle);tt=bytearray(tr)
 uc.mem_write(base+src,bytes(n));uc.mem_write(base+0x307f4,struct.pack('<I',0x81234567))
 if patched:
  uc.mem_write(base+cr,bytes(tt));uc.mem_write(base+helper,stub)
  uc.mem_write(base+imports[b'GetModuleHandleA'],struct.pack('<I',0x300000));uc.mem_write(base+imports[b'GetProcAddress'],struct.pack('<I',0x300020))
  uc.mem_write(0x300000,bytes.fromhex('b900efcdabbaba98fedcb80000f6bfc20400'))
  uc.mem_write(0x300020,bytes.fromhex('b900efcdabbaba98fedcb840003000c20800'))
  uc.mem_write(0x300040,bytes.fromhex('8b4c24048b5424088b44240cf00fb111c20c00'))
 for n,r in enumerate(regs[:-1]):uc.reg_write(r,0x12345678+n)
 uc.reg_write(UC_X86_REG_EAX,acc);uc.reg_write(UC_X86_REG_ECX,exchange if is_esi else 0x200000);uc.reg_write(UC_X86_REG_EDX,0x81597a34 if is_esi else exchange)
 uc.reg_write(UC_X86_REG_ESI,0x200000);uc.reg_write(UC_X86_REG_ESP,0x202000);uc.reg_write(UC_X86_REG_EBP,0x202010);uc.reg_write(UC_X86_REG_EFLAGS,flags)
 uc.mem_write(0x200000,struct.pack('<I',mem));uc.mem_write(0x202000,b'\xa5'*64)
 uc.mem_write(0x202008,struct.pack('<I',exchange))
 uc.emu_start(base+src,base+src+size,count=100)
 return [uc.reg_read(r)for r in regs]+[bytes(uc.mem_read(0x200000,4)).hex(),bytes(uc.mem_read(0x202000,64)).hex()]
vals=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678];rng=random.Random(386)
cases=[(a,m,e)for a in vals for m in vals for e in vals]+[tuple(rng.getrandbits(32)for _ in range(3))for _ in range(40)];tests=0
for p in patches:
 for base in [pe.OPTIONAL_HEADER.ImageBase,0x10000000]:
  for flags in [0x246,0x497]:
   for case in cases:
    assert run(base,p,case,flags,False)==run(base,p,case,flags,True),(base,hex(p[0]),case,flags)
    tests+=1
struct.pack_into('<I',b,sec.get_file_offset()+8,cursor-sec.VirtualAddress);assert len(b)==len(original)
(out/'ODBC32-386.DLL').write_bytes(b)
report={'fault_pc':'0x1f7d385d','exception':'C000001D','sites':[hex(p[0])for p in patches],'helper_rva':hex(helper),'added_text_bytes':cursor-helper,
 'semantic_tests':tests,'direct_branch_checks':checks,'relocations_unchanged':True,
 'preserved':'all registers, CMPXCHG arithmetic flags, displaced instructions, memory and active stack; file size unchanged',
 'original_sha256':hashlib.sha256(original).hexdigest(),'sha256':hashlib.sha256(b).hexdigest()}
(out/'odbc-compare-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
