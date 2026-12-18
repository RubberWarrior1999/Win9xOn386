from pathlib import Path
import json,sys,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile
reports=[]
for folder in ['graphics-selector','second-pass/acpi-caves-v2','second-pass/xadd','second-pass/bswap-caves']:
 for row in json.loads((O/folder/'build.json').read_text()):
  path=Path(row['output']);b=path.read_bytes();pe=pefile.PE(data=b);assert pe.OPTIONAL_HEADER.CheckSum==pe.generate_checksum(),path
  assert len(b)==path.stat().st_size and hashlib.sha256(b).hexdigest()==row['sha256']
  assert pe.get_section_by_rva(pe.OPTIONAL_HEADER.AddressOfEntryPoint).Characteristics&0x20000000
  assert all(s.PointerToRawData+s.SizeOfRawData<=len(b)for s in pe.sections)
  sections=sorted(pe.sections,key=lambda s:s.VirtualAddress)
  assert all(a.VirtualAddress+max(a.Misc_VirtualSize,a.SizeOfRawData)<=z.VirtualAddress for a,z in zip(sections,sections[1:]))
  for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]):
   for e in block.entries:
    if e.type:assert e.rva+4<=pe.OPTIONAL_HEADER.SizeOfImage
  if folder in ['second-pass/acpi-caves-v2','second-pass/bswap-caves']:
   old=Path(row['baseline']).read_bytes();assert len(old)==len(b);allowed=set()
   for a,n in row['caves']:
    off=pe.get_offset_from_rva(a);allowed.update(range(off,off+n))
   allowed.update(range(pe.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint'),pe.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint')+4));allowed.update(range(pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum')+4))
   assert all(i in allowed for i,(x,y)in enumerate(zip(old,b))if x!=y)
  reports.append({'system':row['system'],'file':str(path),'sha256':row['sha256'],'PE_checksum_valid':True,'raw_sections_in_file':True,'virtual_sections_nonoverlapping':True,'entry_executable':True,'relocations_in_image':True,'zero_growth_arena_changes_only':folder in ['second-pass/acpi-caves-v2','second-pass/bswap-caves']})
(O/'final-binary-validation.json').write_text(json.dumps({'modules_verified':len(reports),'failures':[],'results':reports,'scope':'Static image structure/hash and selected arena-byte ownership; initializer/block execution, real Windows boot, FDI and device workload are separate reports.'},indent=2));print('Final binaries statically verified',len(reports),flush=True)
