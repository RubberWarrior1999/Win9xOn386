"""Bind actual control-context code to an installed PE without assuming owner from address."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
capture=read('windows/me-apps-7/control-response-a5eaaafaa343c609.json');r=capture['responses'][0];assert r==capture['responses'][-1]
live=bytes.fromhex(capture['responses'][1]['data']);pc=r['cs_base']+r['eip'];f=fat_view(E/'windows/me-apps-6');matches=[];scanned=0
try:
 for directory in ['WINDOWS/SYSTEM','WINDOWS']:
  d=f.find(directory)
  for e in f.directory(d['cluster']):
   if e['attr']&16 or not e['name'].upper().endswith(('.DLL','.EXE','.CPL','.DRV'))or e['size']<256:continue
   first=f.read_at(f.cluster_at(e['cluster']),min(f.cb,e['size']));scanned+=1
   if first[:2]!=b'MZ':continue
   h=struct.unpack_from('<I',first,60)[0]
   if h+0x80>len(first)or first[h:h+4]!=b'PE\0\0':continue
   optional=h+24
   if struct.unpack_from('<H',first,optional)[0]!=0x10b:continue
   base=struct.unpack_from('<I',first,optional+0x1c)[0];size=struct.unpack_from('<I',first,optional+0x38)[0]
   if not base<=pc<base+size:continue
   path=directory+'/'+e['name'];raw=f.read(path)
   sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import pefile
   pe=pefile.PE(data=raw);rva=pc-base;disk=pe.get_data(rva,len(live));mask=set();relocs=[]
   for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[]):
    for entry in block.entries:
     if entry.type==0:continue
     width={1:2,2:2,3:4}.get(entry.type)
     if width is None:raise ValueError(('Unsupported relocation',entry.type))
     overlap=set(range(entry.rva,entry.rva+width))&set(range(rva,rva+len(live)))
     if overlap:mask.update(i-rva for i in overlap);relocs.append({'RVA':hex(entry.rva),'type':entry.type})
   different=[i for i in range(len(live))if i not in mask and live[i]!=disk[i]]
   exports=[{'name':s.name.decode(errors='replace')if s.name else'#'+str(s.ordinal),'RVA':hex(s.address)}for s in getattr(getattr(pe,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if s.address<=rva]
   exports=sorted(exports,key=lambda x:int(x['RVA'],16))[-6:]
   matches.append({'path':path,'sha256':hashlib.sha256(raw).hexdigest(),'preferred_base':hex(base),'RVA':hex(rva),'file_offset':hex(pe.get_offset_from_rva(rva)),'nonfixup_bytes':len(live)-len(mask),'mismatches':different,'relocations':relocs,'preceding_exports_not_automatically_function_ownership':exports,'fingerprint_pass':not different and len(live)-len(mask)>=32})
finally:f.close()
assert len([m for m in matches if m['fingerprint_pass']])==1,matches
write('integration-round2/Me7-user-context-owner-binding.json',{'UTC':now(),'native_capture_UID':capture['UID'],'CPU':'Cx486DLC40 control','registers_stable_across_reads':True,'PC':hex(pc),'CR3':hex(r['cr3']),'stack_address':hex(r['ss_base']+r['esp']),'installed_source':'ClosedMe6 verified delta view; compare loaded file identity, do not assume immutability','headers_scanned':scanned,'bindings':matches,'not_a_deadlock_or_function_semantics_proof':True,'actual_game_or_audio_success':False,'guest_modified':False})
print('Actual native context owner:',[(m['path'],m['RVA'],m['nonfixup_bytes'])for m in matches if m['fingerprint_pass']])
