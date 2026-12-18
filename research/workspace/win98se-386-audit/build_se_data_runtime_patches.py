"""Replace audited SE user-mode CMPXCHG sites through existing 386 K32 API.

Preserve all registers, arithmetic/nonarithmetic flags, stack and displaced
instructions. Exact sources, code boundaries, incoming branches, relocations,
zero padding and independent original-versus-patched execution are checked.
"""
from pathlib import Path
import sys,json,struct,hashlib,random
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-complete-audit';P=O/'patched';P.mkdir(exist_ok=True)
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'));sys.path.insert(0,str(R.parent/'nt4-386-audit/tools/python'))
import pefile,capstone
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32
from unicorn.x86_const import *
j=json.loads((O/'inventory.json').read_text());names={'ODBC32.DLL','SHLWAPI.DLL','MSADO15.DLL','MSADCE.DLL','MSDATL2.DLL','OLEDB32.DLL','SQLOLEDB.DLL'}
ks=Ks(KS_ARCH_X86,KS_MODE_32);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.skipdata=True
reports=[]
reglist=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EFLAGS]
for row in j['files']:
 name=Path(row['file']).name
 if name not in names:continue
 old=Path(row['source_snapshot']).read_bytes();assert hashlib.sha256(old).hexdigest()==row['sha256'];b=bytearray(old);pe=pefile.PE(data=old)
 imp={i.name:i.address-pe.OPTIONAL_HEADER.ImageBase for g in pe.DIRECTORY_ENTRY_IMPORT for i in g.imports if i.name}
 assert b'GetProcAddress'in imp and b'GetModuleHandleA'in imp
 decoded=[]
 for s in pe.sections:
  if s.Characteristics&0x20000000:decoded+=list(md.disasm(s.get_data()[:s.Misc_VirtualSize],s.VirtualAddress))
 byaddr={i.address:n for n,i in enumerate(decoded)};incoming=set();branch_checks=0
 for i in decoded:
  if i.mnemonic.startswith('j')or i.mnemonic=='call':
   try:t=int(i.op_str,16)
   except ValueError:continue
   incoming.add(t);branch_checks+=1
 relocs={e.rva for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type}
 spaces=[]
 for s in pe.sections:
  if s.SizeOfRawData>s.Misc_VirtualSize:
   at=s.PointerToRawData+s.Misc_VirtualSize;n=s.SizeOfRawData-s.Misc_VirtualSize
   if old[at:at+n]==bytes(n):spaces.append([s,s.VirtualAddress+s.Misc_VirtualSize,s.VirtualAddress+s.SizeOfRawData])
 allocations=[]
 def alloc(size):
  for space in spaces:
   at=(space[1]+3)&~3
   if at+size<=space[2]:space[1]=at+size;allocations.append((space[0],at,size));return at
  raise AssertionError((name,'Insufficient independently checked original section padding',size))
 def put(rva,data):
  off=pe.get_offset_from_rva(rva);assert b[off:off+len(data)]==bytes(len(data));b[off:off+len(data)]=data
 helpers={};patches=[]
 for site in row['sites']:
  if 'cmpxchg 'not in site['instruction']:continue
  src=int(site['rva'],16);idx=byaddr[src];i=decoded[idx]
  assert i.mnemonic=='lock cmpxchg' and i.size==4
  assert i.op_str in ['dword ptr [esi], ecx','dword ptr [ecx], edx']
  key=i.op_str
  if key not in helpers:
   helper=alloc(192);dll=helper+144;proc=dll+13;sourceoff=24 if key.endswith('ecx')else 20;mem='[esi]'if key.startswith('dword ptr [esi]')else '[ecx]'
   asm=f'''pushfd;pushad;lea eax,{mem};push eax;call here;here:pop ebx;sub ebx,BASEHERE;
   lea eax,[ebx+{dll}];push eax;call dword ptr [ebx+{imp[b'GetModuleHandleA']}];
   lea edx,[ebx+{proc}];push edx;push eax;call dword ptr [ebx+{imp[b'GetProcAddress']}];
   push dword ptr [esp+32];push dword ptr [esp+{sourceoff+8}];push dword ptr [esp+8];call eax;
   mov edx,[esp+32];cmp edx,eax;pushfd;pop edx;and edx,0x8d5;
   and dword ptr [esp+36],0xfffff72a;or [esp+36],edx;mov [esp+32],eax;
   add esp,4;popad;popfd;ret'''
   # Derive call/pop's exact return address from the assembled prefix.
   prefix=bytes(ks.asm(f'pushfd;pushad;lea eax,{mem};push eax',addr=helper)[0]);here=helper+len(prefix)+5
   code=bytes(ks.asm(asm.replace('BASEHERE',str(here)),addr=helper)[0]);assert len(code)<=144
   stub=code.ljust(144,b'\0')+b'KERNEL32.DLL\0InterlockedCompareExchange\0';assert len(stub)<=192
   put(helper,stub.ljust(192,b'\0'));helpers[key]=(helper,stub,code)
  helper=helpers[key][0]
  selected=[i,decoded[idx+1]]
  while sum(v.size for v in selected)<5:selected.append(decoded[idx+len(selected)])
  start=selected[0].address;size=sum(v.size for v in selected)
  # When the next instruction contains a relocated absolute operand or is
  # itself an incoming target, move a checked preceding instruction instead.
  if any(start<t<start+size for t in incoming)or any(start<=r<start+size for r in relocs):
   selected=[decoded[idx-1],i];start=selected[0].address;size=sum(v.size for v in selected)
  assert size>=5 and all(not(v.mnemonic.startswith('j')or v.mnemonic=='call'or v.mnemonic=='ret')for v in selected if v.address!=src)
  assert not any(start<t<start+size for t in incoming),(name,hex(start),'incoming branch')
  assert not any(start<=r<start+size for r in relocs),(name,hex(start),'relocation')
  assert all(v.address+v.size==selected[n+1].address for n,v in enumerate(selected[:-1]))
  trva=alloc(32);tr=b''
  for v in selected:
   tr+=bytes(ks.asm(f'call {helper}',addr=trva+len(tr))[0])if v.address==src else v.bytes
  tr+=bytes(ks.asm(f'jmp {start+size}',addr=trva+len(tr))[0]);assert len(tr)<=32;put(trva,tr.ljust(32,b'\0'))
  off=pe.get_offset_from_rva(start);needle=old[off:off+size];jump=bytes(ks.asm(f'jmp {trva}',addr=start)[0]).ljust(size,b'\x90');b[off:off+size]=jump
  patches.append({'instruction_rva':src,'entry_rva':start,'size':size,'original':needle,'jump':jump,'trva':trva,'trampoline':tr,'helper':helper,'operands':key})
 for s,at,n in allocations:
  end=max(x+n-s.VirtualAddress for ss,x,n in allocations if ss is s)
  struct.pack_into('<I',b,s.get_file_offset()+8,max(s.Misc_VirtualSize,end))
  struct.pack_into('<I',b,s.get_file_offset()+36,(s.Characteristics|0x20000000)&~0x02000000)
 assert len(b)==len(old)
 vals=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678];rng=random.Random(386)
 cases=[(a,m,e)for a in vals for m in vals for e in vals]+[tuple(rng.getrandbits(32)for _ in range(3))for _ in range(40)]
 image=pe.get_memory_mapped_image()
 print('Checking',name,len(patches),'sites',flush=True)
 def run(base,p,case,flags,patched):
  u=Uc(UC_ARCH_X86,UC_MODE_32);span=(pe.OPTIONAL_HEADER.SizeOfImage+4095)&~4095
  u.mem_map(base,span);u.mem_write(base,image);u.mem_map(0x200000,0x4000);u.mem_map(0x300000,0x1000)
  if patched:
   for _,(hr,stub,_)in helpers.items():u.mem_write(base+hr,stub)
   u.mem_write(base+p['entry_rva'],p['jump']);u.mem_write(base+p['trva'],p['trampoline'])
   u.mem_write(base+imp[b'GetModuleHandleA'],struct.pack('<I',0x300000));u.mem_write(base+imp[b'GetProcAddress'],struct.pack('<I',0x300040))
   u.mem_write(0x300000,bytes.fromhex('b900efcdabbaba98fedcb80000f7bfc20400'))
   u.mem_write(0x300040,bytes.fromhex('b900efcdabbaba98fedcb880003000c20800'))
   u.mem_write(0x300080,bytes.fromhex('8b4c24048b5424088b44240cf00fb111b900efcdabbaba98fedcc20c00'))
  acc,mem,exchange=case
  for r,val in zip(reglist[:-1],[acc,exchange if p['operands'].endswith('ecx')else 0x200900,0x81234567 if p['operands'].endswith('ecx')else exchange,0x200a00,0x202000,0x202100,0x200900,0x200b00]):u.reg_write(r,val)
  u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(0x200900,struct.pack('<I',mem));u.mem_write(0x202000,b'\xa5'*256)
  u.emu_start(base+p['entry_rva'],base+p['entry_rva']+p['size'],count=200)
  return [u.reg_read(r)for r in reglist]+[bytes(u.mem_read(0x200900,4)),bytes(u.mem_read(0x202000,256))]
 tests=0
 for p in patches:
  for base in [pe.OPTIONAL_HEADER.ImageBase,0x10000000]:
   for flags in [0x246,0x497]:
    for case in cases:
     assert run(base,p,case,flags,False)==run(base,p,case,flags,True),(name,hex(p['entry_rva']),hex(base),case,hex(flags));tests+=1
 for p in patches:print(name,hex(p['instruction_rva']),'verified',flush=True)
 new=bytes(b);dest=P/name;dest.write_bytes(new)
 report={'file':row['file'],'source_sha256':row['sha256'],'patched_sha256':hashlib.sha256(new).hexdigest(),'patched_file':str(dest),'file_size_unchanged':len(new),'unsupported_cmpxchg_instances':len(patches),'semantic_cases':tests,'direct_branch_checks':branch_checks,'patches':[{k:(hex(v)if isinstance(v,int)else v.hex()if isinstance(v,bytes)else v)for k,v in p.items()}for p in patches],'helper_rvas':[hex(v[0])for v in helpers.values()],'method':'Existing KERNEL32 InterlockedCompareExchange 386 VxD path; all registers and CMPXCHG arithmetic flags retained; displaced instructions preserved; no imports or relocation entries added','section_padding_used':sorted({s.Name.strip(b'\0').decode()for s,_,_ in allocations})}
 reports.append(report);(P/(name+'.json')).write_text(json.dumps(report,indent=2))
 (O/'runtime-patch-manifest.json').write_text(json.dumps(reports,indent=2))
print('Verified SE data runtime candidates:',len(reports),'files;',sum(x['semantic_cases']for x in reports),'cases')
