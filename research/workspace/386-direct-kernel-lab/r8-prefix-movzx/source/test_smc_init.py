from pathlib import Path
import sys,json,struct,random,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
import unicorn,pefile,capstone
from unicorn.x86_const import *
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI];SP=0x70008000;MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True;rng=random.Random(38666)
profiles=[('386',False,False),('486-no-CPUID',True,False),('486-CPUID',True,True),('Pentium',True,True),('Am5x86',True,True)];count=0;rows=[]
for r in json.loads((O/'build.json').read_text()):
 pe=pefile.PE(r['output']);n=0
 for base in[0x10000,0x1000000,0x33000000]:
  image=bytearray(pe.get_memory_mapped_image());delta=base-pe.OPTIONAL_HEADER.ImageBase
  for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]):
   for e in block.entries:
    if e.type==3:struct.pack_into('<I',image,e.rva,(int.from_bytes(image[e.rva:e.rva+4],'little')+delta)&0xffffffff)
  for name,ac,idbit in profiles:
   for trial in range(16):
    u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(base,(len(image)+4095)&~4095);u.mem_write(base,bytes(image));u.mem_map(0x70000000,0x10000);live=bytes(range(128));u.mem_write(SP,live);initial=[rng.getrandbits(32)for _ in REG];initial[4]=SP;flags=[0x2,0x202,0x602,0xcd7][trial%4]|(0x40000 if ac and trial&4 else 0)|(0x200000 if idbit and trial&8 else 0);u.reg_write_batch(list(zip(REG,initial)));u.reg_write(UC_X86_REG_EFLAGS,flags);writes=[]
    def hook(uc,a,size,_):
     raw=bytes(uc.mem_read(a,size))
     if raw==b'\x9d':
      sp=uc.reg_read(UC_X86_REG_ESP);v=int.from_bytes(uc.mem_read(sp,4),'little')
      if not ac:v&=~0x40000
      if not idbit:v&=~0x200000
      uc.mem_write(sp,v.to_bytes(4,'little'))
     i=next(MD.disasm(raw,a));assert i.mnemonic not in['cpuid','bswap','xadd','cmpxchg','cmpxchg8b','invlpg']
    def write(uc,kind,a,size,value,data):
     if base<=a<base+len(image):writes.append((a-base,size,value))
    u.hook_add(unicorn.UC_HOOK_CODE,hook);u.hook_add(unicorn.UC_HOOK_MEM_WRITE,write)
    if ac:
     # Native CPU paths must not need writable executable pages.
     for page in range(base&~4095,(base+len(image)+4095)&~4095,4096):u.mem_protect(page,4096,unicorn.UC_PROT_READ|unicorn.UC_PROT_EXEC)
    u.emu_start(base+r['initializer_rva'],base+r['original_entry_rva'],count=512)
    assert list(u.reg_read_batch(REG))==initial and u.reg_read(UC_X86_REG_EFLAGS)==flags and bytes(u.mem_read(SP,len(live)))==live
    expected=bytearray(image)
    for site in r['sites']:
     rv=site['instruction_rva'];payload=bytes.fromhex(site['replacement_instruction']if not ac else site['original_instruction']);expected[rv:rv+3]=payload
    assert bytes(u.mem_read(base,len(image)))==bytes(expected),(r['system'],name,trial)
    assert len(writes)==(0 if ac else len(r['sites'])),(name,writes);n+=1
 rows.append({'system':r['system'],'initializer_cases':n,'file_sha256':r['output_sha256']});count+=n
report={'initializer_comparisons':count,'systems':rows,'profiles':[p[0]for p in profiles],'relocated_bases':[0x10000,0x1000000,0x33000000],'native_paths_tested_with_readonly_image':True,'full_GPR_EFLAGS_and_live_stack_preserved':True,'only_expected_386_code_bytes_changed':True,'failures':[],'scope':'Actual complete initialized images; AC/ID mutability is supplied by the test CPU profile because Unicorn has no complete 386 CPU model. Kernel flat resident initialization contract. Real protected-mode 86Box tests and CAB/ISO verification are separate.'};(O/'initializer-tests.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
