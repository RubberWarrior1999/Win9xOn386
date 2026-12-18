"""Read-only import and live KERNEL32 atomic-dispatch checks for SE."""
from pathlib import Path
import sys,json,ctypes as C,struct
R=Path(__file__).resolve().parent;O=R/'reports/se-msxml-load-error'
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'))
sys.path.insert(0,str(R.parent/'xp486-cpuid'))
import pefile,probe_guest_memory as p
ms=pefile.PE(str(O/'MSXML.DLL'));checks=[]
for imp in ms.DIRECTORY_ENTRY_IMPORT:
 path=O/imp.dll.decode().upper();dep=pefile.PE(str(path))
 named={e.name:e for e in dep.DIRECTORY_ENTRY_EXPORT.symbols if e.name}
 ordinal={e.ordinal:e for e in dep.DIRECTORY_ENTRY_EXPORT.symbols}
 for symbol in imp.imports:
  e=named.get(symbol.name) if symbol.name else ordinal.get(symbol.ordinal)
  checks.append({'dll':imp.dll.decode(),'symbol':symbol.name.decode() if symbol.name else '#'+str(symbol.ordinal),'export_present':e is not None,'forwarder':e.forwarder.decode() if e and e.forwarder else None})
kp=pefile.PE(str(O/'KERNEL32.DLL'));kb=kp.OPTIONAL_HEADER.ImageBase
report={'import_checks':checks,'all_direct_import_exports_present':all(x['export_present'] for x in checks),'KERNEL32_image_base':hex(kb)}
if len(sys.argv)>1:
 pid=int(sys.argv[1]);h=p.k.OpenProcess(0x410,False,pid);assert h
 try:
  n=p.W.DWORD(32768);name=C.create_unicode_buffer(n.value);assert p.k.QueryFullProcessImageNameW(h,0,name,C.byref(n))
  assert Path(name.value).resolve()==(R/'emulator70/86Box.exe').resolve()
  exe=pefile.PE(str(R/'emulator70/86Box.exe'),fast_load=True);base=ramaddr=None;ram_candidates=[]
  for reg in p.regions(h):
   if reg.Type==0x1000000 and reg.BaseAddress==reg.AllocationBase:
    try:
     q=pefile.PE(data=p.read(h,reg.BaseAddress,4096),fast_load=True)
     if q.FILE_HEADER.TimeDateStamp==exe.FILE_HEADER.TimeDateStamp and q.OPTIONAL_HEADER.SizeOfImage==exe.OPTIONAL_HEADER.SizeOfImage:base=reg.BaseAddress
    except(OSError,pefile.PEFormatError):pass
   if reg.Type==0x20000 and reg.Protect==4 and 32*1024**2<=reg.RegionSize<=32*1024**2+4096:ramaddr=reg.BaseAddress;ram_candidates.append(reg.BaseAddress)
  assert base and ramaddr
  state=p.read(h,base+0x5def100,416);cr3=struct.unpack_from('<I',state,0x194)[0];ram=p.read(h,ramaddr,32*1024**2)
  report['unvalidated_CPU_structure_fields']={n:hex(struct.unpack_from('<I',state,offset)[0]) for n,offset in [('pc',0x44),('csbase',0xfc),('cr0',0x18c),('cr3',0x194)]}
  report['ram_candidates']=[]
  signature=kp.get_data(0x4338,64)
  for address in ram_candidates:
   candidate=p.read(h,address,32*1024**2)
   found=candidate.find(signature)
   report['ram_candidates'].append({'host_address':hex(address),'kernel_code_physical':hex(found) if found>=0 else None})
   if found>=0:ram=candidate;ramaddr=address
  def u32(at):assert 0<=at<=len(ram)-4;return struct.unpack_from('<I',ram,at)[0]
  # CPU structure offsets copied from an earlier diagnostic may not be valid
  # for every build. Independently discover page tables from exact code bytes.
  codeva=kb+0x4338;found=ram.find(signature);directories=[]
  if found>=0:
   assert found&4095==codeva&4095
   pts=[at for at in range(0,len(ram),4096) if (u32(at+((codeva>>12)&1023)*4)&0xfffff001)==((found&~4095)|1)]
   for at in range(0,len(ram),4096):
    entry=u32(at+((codeva>>22)&1023)*4)
    if entry&1 and entry&~4095 in pts:directories.append(at)
  report['independently_discovered_kernel_page_directories']=[hex(x) for x in directories]
  if directories:cr3=directories[0]
  def translate(va):
   pde=u32((cr3&~4095)+((va>>22)&1023)*4);assert pde&1,'PDE absent'
   pte=u32((pde&~4095)+((va>>12)&1023)*4);assert pte&1,'PTE absent'
   return (pte&~4095)+(va&4095)
  dispatch=[]
  for symbol,slot,expected in [('InterlockedIncrement',0xbffc9e24,0xbff7434e),('InterlockedDecrement',0xbffc9e28,0xbff74375),('InterlockedExchangeAdd',0xbffc9e2c,0xbff743de),('InterlockedCompareExchange',0xbffc9e30,0xbff743b1)]:
   try:
    actual=u32(translate(slot));physical=translate(actual);rva=actual-kb
    source=kp.get_data(rva,16);match=ram[physical:physical+16]==source
    dispatch.append({'API':symbol,'slot':hex(slot),'target':hex(actual),'expected_386_target':hex(expected),'uses_386_VxD_fallback':actual==expected,'target_code_matches_installed_KERNEL32':match})
   except (AssertionError,pefile.PEFormatError) as e:dispatch.append({'API':symbol,'unavailable':str(e)})
  report['live_dispatch']=dispatch;report['independent_page_directory_used']=hex(cr3) if directories else None
 finally:p.k.CloseHandle(h)
(O/('dependencies-and-dispatch-'+sys.argv[1]+'.json' if len(sys.argv)>1 else 'dependencies-and-dispatch.json')).write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='import_checks'},indent=2));print('Imports checked:',len(checks),'missing:',[x for x in checks if not x['export_present']])
