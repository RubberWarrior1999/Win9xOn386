"""Replace MSXML's two statically verified 486-only atomic helpers in SE with Windows APIs."""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
import pefile,capstone
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
root=Path(__file__).resolve().parent
out=root/'reports/se-msxml-load-error/runtime-patch';out.mkdir(exist_ok=True)
source=out.parent/'MSXML.DLL'
original=source.read_bytes();assert hashlib.sha256(original).hexdigest()=='8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07';b=bytearray(original);pe=pefile.PE(data=b)
imports={i.name:i.address-pe.OPTIONAL_HEADER.ImageBase for e in pe.DIRECTORY_ENTRY_IMPORT for i in e.imports if i.name}
assert imports[b'GetModuleHandleA']==0x11a0 and imports[b'GetProcAddress']==0x117c
sec=pe.sections[0];cave=sec.VirtualAddress+sec.Misc_VirtualSize;cursor=cave
ks=Ks(KS_ARCH_X86,KS_MODE_32)
specs=[(0x194b,bytes.fromhex('8b4c24048b5424088b44240c0fb111c20c00'),b'InterlockedCompareExchange',3),
       (0x13d5,bytes.fromhex('8b4c24048b4424080fc101c20800'),b'InterlockedExchangeAdd',2)]
patches=[]
for src,needle,proc,nargs in specs:
 offset=pe.get_offset_from_rva(src);assert b[offset:offset+len(needle)]==needle
 dll=b'KERNEL32.DLL\0';name=proc+b'\0';dllrva=cursor+128;namer=dllrva+len(dll)
 # call/pop computes the relocated DLL base, requiring no new relocations.
 asm=f'''push ebx;call here;here:pop ebx;sub ebx,{cursor+6};
 lea eax,[ebx+{dllrva}];push eax;call dword ptr [ebx+{imports[b'GetModuleHandleA']}];
 lea edx,[ebx+{namer}];push edx;push eax;call dword ptr [ebx+{imports[b'GetProcAddress']}];
 '''+f'push dword ptr [esp+{(nargs+1)*4}];'*nargs+f'call eax;pop ebx;ret {nargs*4}'
 code=bytes(ks.asm(asm,addr=cursor)[0]);assert len(code)<=128
 stub=code+bytes(128-len(code))+dll+name
 assert cursor+len(stub)<=sec.VirtualAddress+sec.SizeOfRawData
 co=pe.get_offset_from_rva(cursor);assert b[co:co+len(stub)]==bytes(len(stub))
 jump=bytes(ks.asm(f'jmp {cursor}',addr=src)[0]);assert len(jump)==5
 b[offset:offset+5]=jump;b[co:co+len(stub)]=stub
 patches.append((src,needle,proc,nargs,cursor,stub,jump));cursor+=len(stub)
 cursor=(cursor+15)&~15
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.skipdata=True
instructions=list(md.disasm(original[sec.PointerToRawData:sec.PointerToRawData+sec.Misc_VirtualSize],sec.VirtualAddress))
branch_checks=0
for ins in instructions:
 if ins.mnemonic.startswith('j') or ins.mnemonic=='call':
  try:target=int(ins.op_str,16)
  except ValueError:continue
  branch_checks+=1
  assert not any(src<target<src+5 for src,*_ in patches),(hex(ins.address),hex(target))
for block in pe.DIRECTORY_ENTRY_BASERELOC:
 for reloc in block.entries:
  assert not any(src<=reloc.rva<src+5 for src,*_ in patches)
values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]
rng=random.Random(386)
compare=[(a,m,e)for a in values for m in values for e in values]+[tuple(rng.getrandbits(32)for _ in range(3))for _ in range(200)]
addition=[(0,m,a)for m in values for a in values]+[(0,rng.getrandbits(32),rng.getrandbits(32))for _ in range(200)]
regs=[UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP]
def run(base,p,case,patched):
 src,needle,proc,nargs,cr,stub,jump=p;acc,mem,exchange=case
 uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(base,0x85000);uc.mem_map(0x200000,0x2000);uc.mem_map(0x300000,0x1000)
 uc.mem_write(base+src,jump if patched else needle)
 if patched:
  uc.mem_write(base+cr,stub)
  uc.mem_write(base+imports[b'GetModuleHandleA'],struct.pack('<I',0x300000));uc.mem_write(base+imports[b'GetProcAddress'],struct.pack('<I',0x300010))
  uc.mem_write(0x300000,bytes.fromhex('b80000f7bfc20400'));uc.mem_write(0x300010,bytes.fromhex('b820003000c20800'));uc.mem_write(0x300020,needle)
  def hook(u,addr,size,data):
   sp=u.reg_read(UC_X86_REG_ESP)
   if addr==0x300000:
    ptr=struct.unpack('<I',u.mem_read(sp+4,4))[0];assert bytes(u.mem_read(ptr,13))==b'KERNEL32.DLL\0'
   if addr==0x300010:
    handle,ptr=struct.unpack('<II',u.mem_read(sp+4,8));assert handle==0xbff70000
    assert bytes(u.mem_read(ptr,len(proc)+1))==proc+b'\0'
  uc.hook_add(UC_HOOK_CODE,hook)
 for n,r in enumerate(regs):uc.reg_write(r,0x12345678+n)
 uc.reg_write(UC_X86_REG_ESP,0x201000);uc.reg_write(UC_X86_REG_EFLAGS,0x246)
 args=[base+0x84000,0x200000,exchange]+([acc]if nargs==3 else [])
 uc.mem_write(0x201000,struct.pack('<'+'I'*len(args),*args));uc.mem_write(0x200000,struct.pack('<I',mem))
 uc.emu_start(base+src,base+0x84000,count=100)
 return [uc.reg_read(r)for r in regs]+[bytes(uc.mem_read(0x200000,4)).hex()]
tests=0
for p,cases in zip(patches,[compare,addition]):
 for base in [pe.OPTIONAL_HEADER.ImageBase,0x10000000]:
  for case in cases:
   assert run(base,p,case,False)==run(base,p,case,True),(base,p[2],case)
   tests+=1
struct.pack_into('<I',b,sec.get_file_offset()+8,cursor-sec.VirtualAddress)
assert len(b)==len(original)
(out/'MSXML-386.DLL').write_bytes(b)
report={'observed_error':'Windows Update cannot load MSXML.DLL during SE final setup','root_exception_captured':False,
 'helpers':[{'entry_rva':hex(p[0]),'api':p[2].decode(),'stub_rva':hex(p[4]),'stub_size':len(p[5])}for p in patches],
 'abi_tests':tests,'direct_branch_checks':branch_checks,'tested_bases':['0x79350000','0x10000000'],
 'method':'Resolve KERNEL32 Interlocked APIs through existing imports; use original SE KERNEL32 APIs, whose live dispatch was verified to select existing 386 VxD implementations',
 'preserved':'return value, memory result, callee-saved registers and stdcall stack; volatile registers and flags follow API contract',
 'file_size_unchanged':True,'original_sha256':hashlib.sha256(original).hexdigest(),'sha256':hashlib.sha256(b).hexdigest()}
(out/'msxml-atomics-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
