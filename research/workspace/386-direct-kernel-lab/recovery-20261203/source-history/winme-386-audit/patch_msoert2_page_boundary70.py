"""Semantics-preserving relocation of a reproduced page-boundary fetch fault.
This is an experimental workaround, not an asserted emulator root cause.
"""
from pathlib import Path
import sys,struct,json,hashlib,random
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile,capstone
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UC_HOOK_CODE
from unicorn.x86_const import *
root=Path(__file__).resolve().parent;r=root/'reports/install-386-v2/boot-failure'
src=r/'java-stage70/installed/WINDOWS/SYSTEM/MSOERT2.DLL';original=src.read_bytes();pe=pefile.PE(data=original);base=pe.OPTIONAL_HEADER.ImageBase
site=0x4fef;end=0x5009;cave=0xe0a0;old=pe.get_data(site,end-site)
assert old.hex()=='a180f4a2783bc70f85ec640000a184f4a2783bc70f85ed640000',old.hex()
assert pe.get_data(cave,40)==bytes(40)
def jmp(at,target):return b'\xe9'+struct.pack('<i',target-at-5)
def jne(at,target):return b'\x0f\x85'+struct.pack('<i',target-at-6)
stub=b'\xa1'+struct.pack('<I',base+0xf480)+b'\x3b\xc7'+jne(cave+7,0xb4e8)
stub+=b'\xa1'+struct.pack('<I',base+0xf484)+b'\x3b\xc7'+jne(cave+20,0xb4f6)+jmp(cave+26,end)
assert len(stub)==31
b=bytearray(original);off=pe.get_offset_from_rva(site);b[off:off+len(old)]=jmp(site,cave)+b'\x90'*(len(old)-5)
off=pe.get_offset_from_rva(cave);b[off:off+len(stub)]=stub
text=pe.sections[0];assert text.Name.startswith(b'.text');newvs=cave+len(stub)-text.VirtualAddress;assert newvs<=text.SizeOfRawData
struct.pack_into('<I',b,text.get_file_offset()+8,newvs)
# Clear the two overwritten HIGHLOW slots and append a valid relocation block.
removed={site+1,site+14};found=set()
for block in pe.DIRECTORY_ENTRY_BASERELOC:
 for e in block.entries:
  if e.type==3 and e.rva in removed:
   struct.pack_into('<H',b,e.struct.get_file_offset(),0);found.add(e.rva)
assert found==removed
dd=pe.OPTIONAL_HEADER.DATA_DIRECTORY[5];append=pe.get_offset_from_rva(dd.VirtualAddress)+dd.Size
assert original[append:append+12]==bytes(12)
newblock=struct.pack('<IIHH',cave&~4095,12,0x3000|((cave+1)&4095),0x3000|((cave+14)&4095))
b[append:append+12]=newblock;struct.pack_into('<I',b,dd.get_file_offset()+4,dd.Size+12)
relocsection=pe.get_section_by_rva(dd.VirtualAddress);assert dd.VirtualAddress+dd.Size+12-relocsection.VirtualAddress<=relocsection.SizeOfRawData
struct.pack_into('<I',b,relocsection.get_file_offset()+8,max(relocsection.Misc_VirtualSize,dd.VirtualAddress+dd.Size+12-relocsection.VirtualAddress))
new=bytes(b);q=pefile.PE(data=new)
oldrel={e.rva for bl in pe.DIRECTORY_ENTRY_BASERELOC for e in bl.entries if e.type==3}
newrel={e.rva for bl in q.DIRECTORY_ENTRY_BASERELOC for e in bl.entries if e.type==3}
assert newrel==(oldrel-removed)|{cave+1,cave+14}
assert [(x.dll,[(i.name,i.ordinal)for i in x.imports])for x in pe.DIRECTORY_ENTRY_IMPORT]==[(x.dll,[(i.name,i.ordinal)for i in x.imports])for x in q.DIRECTORY_ENTRY_IMPORT]
assert [(x.name,x.ordinal,x.address)for x in pe.DIRECTORY_ENTRY_EXPORT.symbols]==[(x.name,x.ordinal,x.address)for x in q.DIRECTORY_ENTRY_EXPORT.symbols]
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
ins=list(md.disasm(stub,base+cave));assert sum(i.size for i in ins)==len(stub)
assert all((i.address&4095)+i.size<=4096 for i in ins)
assert not any(i.mnemonic in ['cmpxchg','xadd','bswap','cpuid']or i.mnemonic.startswith('cmov')for i in ins)
regs=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
rng=random.Random(386);edge=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]
cases=[(a,c,d)for a in edge for c in edge for d in edge]+[(rng.getrandbits(32),rng.getrandbits(32),rng.getrandbits(32))for _ in range(4096)]
tests=0
for loadbase in [base,base-0x01000000]:
 machines=[]
 for dll in [pe,q]:
  uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(loadbase,0x18000);image=bytearray(dll.get_memory_mapped_image());delta=loadbase-base
  for bl in dll.DIRECTORY_ENTRY_BASERELOC:
   for e in bl.entries:
    if e.type==3:struct.pack_into('<I',image,e.rva,(struct.unpack_from('<I',image,e.rva)[0]+delta)&0xffffffff)
  uc.mem_write(loadbase,bytes(image));stops={loadbase+x for x in [end,0xb4e8,0xb4f6]}
  def stop(u,a,size,arg):
   if a in stops:u.emu_stop()
  uc.hook_add(UC_HOOK_CODE,stop);machines.append(uc)
 for a,c,d in cases:
  initial=[rng.getrandbits(32)for _ in regs];initial[-1]=d;flags=0x202|(rng.getrandbits(12)&0x8d5);outputs=[]
  for uc in machines:
   for reg,v in zip(regs,initial):uc.reg_write(reg,v)
   uc.reg_write(UC_X86_REG_EFLAGS,flags);uc.mem_write(loadbase+0xf480,struct.pack('<II',a,c));uc.emu_start(loadbase+site,loadbase+0x18000,count=20)
   outputs.append(([uc.reg_read(reg)for reg in regs],uc.reg_read(UC_X86_REG_EFLAGS),uc.reg_read(UC_X86_REG_EIP),bytes(uc.mem_read(loadbase+0xf480,8))))
  assert outputs[0]==outputs[1],(hex(loadbase),a,c,d,outputs);tests+=1
out=r/'runtime-patch/MSOERT2-page-boundary.DLL';out.write_bytes(new)
report={'file':str(out),'source_sha256':hashlib.sha256(original).hexdigest(),'sha256':hashlib.sha256(new).hexdigest(),'size':len(new),'semantics_and_rebase_tests':tests,'site_rva':hex(site),'reproduced_fault_rva':'0x4ffc','trampoline_rva':hex(cave),'original_bytes':old.hex(),'trampoline_bytes':stub.hex(),'relocations_moved':[hex(x)for x in sorted(removed)],'file_size_unchanged':len(new)==len(original),'imports_exports_unchanged':True,'hypothesis':'Avoid the instruction immediate crossing a 4 KiB page boundary; two observed fault records report address FFFFFFFF for a MOV with a valid absolute data address. Emulator root cause not yet proven.','real_boot_validation':'pending'}
(out.parent/'msoert2-page-boundary-patch.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
