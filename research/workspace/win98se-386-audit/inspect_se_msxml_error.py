"""Read-only DLL copy integrity and static 386 compatibility audit."""
from pathlib import Path
import sys,json,hashlib,struct
R=Path(__file__).resolve().parent;H=R.parent;O=R/'reports/se-msxml-load-error';O.mkdir(exist_ok=True)
sys.path.insert(0,str(H/'386-cpu-identification-audit/me/ac-detection-patch'));from fat_file import locate
sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pefile,capstone
D=R/'vm70/Windows 98 SE - 386 - automatic detection/disk.img';rows=[];data=None
with D.open('rb') as f:
 for name in ['MSXML.DLL','KERNEL32.DLL','MSVCRT.DLL','OLE32.DLL','OLEAUT32.DLL','URLMON.DLL','SHLWAPI.DLL']:
  try:
   b,_,_=locate(f,('WINDOWS','SYSTEM',name));(O/name).write_bytes(b);rows.append({'file':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
   if name=='MSXML.DLL':data=b
  except AssertionError:rows.append({'file':name,'present_or_consistent_snapshot':False})
assert data is not None,'Need a consistent installed MSXML snapshot.'
pe=pefile.PE(data=data);imports=[]
for d in getattr(pe,'DIRECTORY_ENTRY_IMPORT',[]):imports.append({'dll':d.dll.decode(),'functions':[x.name.decode() if x.name else '#'+str(x.ordinal) for x in d.imports]})
cs=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);cs.skipdata=True;sites=[]
for s in pe.sections:
 if not s.Characteristics&0x20000000:continue
 for i in cs.disasm(s.get_data(),pe.OPTIONAL_HEADER.ImageBase+s.VirtualAddress):
  if i.mnemonic in ['bswap','xadd','cmpxchg','cmpxchg8b','cpuid']:
   rva=i.address-pe.OPTIONAL_HEADER.ImageBase;off=pe.get_offset_from_rva(rva);sites.append({'VA':hex(i.address),'RVA':hex(rva),'file_offset':hex(off),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str})
source_matches=[]
for p in (R/'original/WIN98').glob('*.CAB'):
 b=p.read_bytes()
 if b[:4]!=b'MSCF':continue
 at=struct.unpack_from('<I',b,16)[0]
 for _ in range(struct.unpack_from('<H',b,28)[0]):
  size,off,folder,date,time,attrs=struct.unpack_from('<II4H',b,at);end=b.index(0,at+16);name=b[at+16:end].decode('cp1252');at=end+1
  if name.lower()=='msxml.dll':source_matches.append({'cab':str(p),'member':name,'bytes':size,'folder':folder,'offset':off})
report={'installed_files':rows,'MSXML_image_base':hex(pe.OPTIONAL_HEADER.ImageBase),'MSXML_entry_RVA':hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint),'imports':imports,'static_instruction_candidates':sites,'source_members':source_matches,'scope':'Static code-section disassembly can include embedded data; execution of each candidate has not been proven. Guest disk was read only.'}
(O/'inspection.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
