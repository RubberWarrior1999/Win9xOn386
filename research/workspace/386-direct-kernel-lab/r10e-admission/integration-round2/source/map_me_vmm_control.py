"""Prepare ownership fingerprints for actual live wait-state reads, no relocation guess."""
from pathlib import Path
import sys,types,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
source=(E/'source/extract_vmm32.py').read_text();source=source[:source.index("v=next(x for x in directory")]
needle="f=fat_class()(D/'windows/fe-A3/disk.img')";assert needle in source
source=source.replace(needle,"f=fat_view(O/'windows/me-apps-6')")
ns={'__name__':'me6_checkpoint_vmm_map','fat_view':fat_view};exec(compile(source,'same-bounded-W4-reader-Me6-checkpoint','exec'),ns)
w3=ns['w3'];rows=[];objects=[]
for m in ns['directory']:
 le=m['LE_header'];n=struct.unpack_from('<I',w3,le+0x44)[0];ot=le+struct.unpack_from('<I',w3,le+0x40)[0];pt=le+struct.unpack_from('<I',w3,le+0x48)[0];pages=struct.unpack_from('<I',w3,le+0x80)[0]
 for j in range(n):
  size,base,flags,index,np,reserved=struct.unpack_from('<6I',w3,ot+24*j)
  rows.append({'module':m['name'],'object':j+1,'file_relative_base':hex(base),'size':size,'flags':hex(flags),'page_index':index,'pages':np})
  if m['name'].upper()=='VMM':
   data=bytearray()
   for k in range(np):
    p=pt+4*(index-1+k);number=int.from_bytes(w3[p:p+3],'big');kind=w3[p+3]
    if kind==0 and number>0:data.extend(w3[pages+(number-1)*4096:pages+number*4096])
    elif kind in [2,3]:data.extend(bytes(4096))
    else:raise ValueError(('Unsupported page kind',m['name'],j,k,kind))
   payload=bytes(data[:size]);assert len(payload)==size
   # No full decompressed monolithic VMM32 copy; only VMM object CAS when needed.
   objects.append({'object':j+1,'size':size,'file_relative_base':hex(base),'sha256':hashlib.sha256(payload).hexdigest(),'first32':payload[:32].hex()})
write('integration-round2/Me6-packed-VMM-module-map.json',{'UTC':now(),'source':'Closed Me6 verified delta view','installed_VMM32_sha256':hashlib.sha256(ns['raw']).hexdigest(),'W3_sha256':hashlib.sha256(w3).hexdigest(),'modules':ns['directory'],'objects':rows,'VMM_object_fingerprints':objects,'actual_runtime_bases_not_inferred':True,'must_bind_live_instruction_bytes_and_relocations_before_owner_claim':True,'guest_or_ISO_written':False,'full_W3_saved':False})
print('Mapped',len(ns['directory']),'packed modules;',len(rows),'objects. VMM:',objects)
