"""Bind a retained successful live read using immutable bytes and LE relocation masks."""
from pathlib import Path
import sys,types,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
s=(E/'source/extract_vmm32.py').read_text();s=s[:s.index("v=next(x for x in directory")];s=s.replace("f=fat_class()(D/'windows/fe-A3/disk.img')","f=fat_view(O/'windows/me-apps-6')")
ns={'fat_view':fat_view};exec(compile(s,'same-readonly-Me6-W4-decode','exec'),ns);w3=ns['w3']
sys.path.insert(0,str(P.parent/'386-cpu-identification-audit'));from le_internal_fixups import internal_fixups
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import capstone as CAP
capture=read('windows/me-apps-7/control-response-7ee4567ac41e11c7.json');state=capture['responses'][0];assert state==capture['responses'][-1]
live=bytes.fromhex(capture['responses'][1]['data']);address=(state['cs_base']+state['eip'])&0xffffffff;assert len(live)==128
candidates=[]
for module in ns['directory']:
 le=module['LE_header'];n=struct.unpack_from('<I',w3,le+0x44)[0];ot=le+struct.unpack_from('<I',w3,le+0x40)[0];pt=le+struct.unpack_from('<I',w3,le+0x48)[0];pages=struct.unpack_from('<I',w3,le+0x80)[0]
 payloads=[]
 for j in range(n):
  size,base,flags,index,np,res=struct.unpack_from('<6I',w3,ot+24*j);data=bytearray()
  for k in range(np):
   p=pt+4*(index-1+k);number=int.from_bytes(w3[p:p+3],'big');kind=w3[p+3]
   if kind==0 and number>0:data.extend(w3[pages+(number-1)*4096:pages+number*4096])
   elif kind in [2,3]:data.extend(bytes(4096))
   else:data=bytearray();break
  payloads.append(bytes(data[:size]))
 for j,data in enumerate(payloads,1):
  possible=set()
  for at in range(0,len(live)-15):
   needle=live[at:at+16];p=data.find(needle)
   while p>=0:
    start=p-at
    if 0<=start and start+len(live)<=len(data):possible.add(start)
    p=data.find(needle,p+1)
  if not possible:continue
  try:objs,fixups=internal_fixups(w3,le)
  except Exception as ex:
   candidates.append({'module':module['name'],'object':j,'rejected':'Fixup parser cannot certify this module','error':str(ex)});continue
  widths={0:1,2:2,3:4,5:2,6:6,7:4,8:4}
  for start in sorted(possible):
   mask=set();relocs=[];services=[]
   for r in fixups:
    if r['source_object']!=j:continue
    width=widths.get(r['source_type'])
    if width is None:raise ValueError(('Unknown source width',r))
    overlap=set(range(r['source_offset'],r['source_offset']+width))&set(range(start,start+len(live)))
    if overlap:mask.update(p-start for p in overlap);relocs.append(r)
   # Windows may rewrite six-byte INT20 VxD-service dispatch sites in place.
   # This is an ownership mask, not a semantic equivalence certificate.
   for at in range(max(0,start-5),min(len(data)-5,start+len(live))):
    if data[at:at+2]==bytes.fromhex('cd20'):
     if at>=start and at+6<=start+len(live)and live[at-start:at-start+2]==bytes.fromhex('ff15'):
      mask.update(range(at-start,at-start+6));services.append({'object_offset':hex(at),'file_bytes':data[at:at+6].hex(),'live_bytes':live[at-start:at-start+6].hex()})
   different=[k for k in range(len(live))if k not in mask and live[k]!=data[start+k]]
   candidates.append({'module':module['name'],'object':j,'object_offset':hex(start),'candidate_runtime_object_base':hex((address-start)&0xffffffff),'unmasked_bytes':len(live)-len(mask),'unmasked_mismatches':different,'LE_fixups':relocs,'runtime_service_dispatch_masks':services,'fingerprint_pass':not different and len(live)-len(mask)>=32})
valid=[r for r in candidates if r.get('fingerprint_pass')]
md=CAP.Cs(CAP.CS_ARCH_X86,CAP.CS_MODE_32);ins=[{'PC':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for i in md.disasm(live,address)]
write('integration-round2/Me7-DirectSound-pending-kernel-owner-binding.json',{'UTC':now(),'source':'ActualMe7capture while firstDirectSoundCreatepending; before/afterregistersidentical. Currentkernelthread not automatically the blockedcallerthread.','live_read_address':hex(address),'live_sha256':hashlib.sha256(live).hexdigest(),'installed_VMM32_sha256':hashlib.sha256(ns['raw']).hexdigest(),'bindings':candidates,'unique_valid_binding':valid[0]if len(valid)==1 else None,'instructions':ins,'scope':'Module/object ownership of this actual read, not proof of deadlock, active call stack, or causal defect. Registerandmemoryreads occur at the sameCPUboundary; stack/causalwaitchainstillneedproof.','guest_modified':False,'Windows_admission':False})
print('Kernel owner candidates',[(r['module'],r['object'],r['object_offset'],r['candidate_runtime_object_base'],r['unmasked_bytes'])for r in valid])
