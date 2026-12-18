"""Follow the concrete error2 exit in the exact installed Me SetupAPI image."""
from common import *
import sys,struct,zlib
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import pefile,capstone as cap
f=fat_class()(O/'windows/me-trace-3/disk.img')
try:data=f.read('WINDOWS/SYSTEM/SETUPAPI.DLL');assert data
finally:f.close()
pe=pefile.PE(data=data);md=cap.Cs(cap.CS_ARCH_X86,cap.CS_MODE_32);md.detail=True;at=0x7615dbac-pe.OPTIONAL_HEADER.ImageBase;off=pe.get_offset_from_rva(at);start=at-0x60;raw=data[pe.get_offset_from_rva(start):off+0x40];rows=[]
imports={i.address:d.dll.decode()+'!'+(i.name.decode() if i.name else '#'+str(i.ordinal)) for d in pe.DIRECTORY_ENTRY_IMPORT for i in d.imports};exports={pe.OPTIONAL_HEADER.ImageBase+e.address:e.name.decode() if e.name else '#'+str(e.ordinal) for e in pe.DIRECTORY_ENTRY_EXPORT.symbols}
for i in md.disasm(raw,pe.OPTIONAL_HEADER.ImageBase+start):
 note=''
 if i.mnemonic=='call' and i.operands:
  op=i.operands[0]
  if op.type==cap.x86.X86_OP_IMM:note=exports.get(op.imm,'internal '+hex(op.imm))
  if op.type==cap.x86.X86_OP_MEM and not op.mem.base and not op.mem.index:note=imports.get(op.mem.disp,'IAT '+hex(op.mem.disp))
 rows.append({'address':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'call_target':note})
write('Me-installer-error-exit.json',{'installed_SetupAPI_sha256':hashlib.sha256(data).hexdigest(),'image_base':hex(pe.OPTIONAL_HEADER.ImageBase),'GetLastError_return':hex(0x7615dbac),'scope':'Exact closed private Me image, static bytes; start boundary requires confirmation from reachable call site.','instructions':rows,'imports':[{'address':hex(k),'name':v} for k,v in imports.items()]})
root=O/'content';root.mkdir(exist_ok=True);h=hashlib.sha256(data).hexdigest();dest=root/(h+'.zlib')
if not dest.exists():dest.write_bytes(zlib.compress(data,9));assert zlib.decompress(dest.read_bytes())==data
print('\n'.join(r['address']+' '+r['instruction']+' '+r['call_target'] for r in rows),flush=True)
