"""Use NE internal relocations at rooted far calls to identify constructor entry roots."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
from graphics_template_inventory import C as CAP,decode_graph,ne_roots
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);roots=ne_roots(raw,ne);refs=[];unrooted=[];entry=set()
for sg in ne['segments']:
 if not sg['file_start']or sg['flags']&1:continue
 body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']];fix=raw[sg['file_start']+sg['file_body_size']:sg['file_end_including_fixups']]
 mode=CAP.CS_MODE_32 if sg['flags']&0x2000 else CAP.CS_MODE_16;g,scope=decode_graph(body,mode,0,roots.get(sg['index'],[]));by_selector={pc+len(i.bytes)-2:i for pc,i in g.items()if i.mnemonic in ['lcall','ljmp']}
 for k in range(sg['fixup_count']):
  kind,flags,source,target,to=struct.unpack_from('<BBHHH',fix,2+8*k)
  if flags&3 or target!=5:continue
  seen=set();width={0:1,2:2,3:4,5:2,11:6,13:4}[kind&15]
  while source!=65535:
   assert source not in seen and source+width<=len(body);seen.add(source);i=by_selector.get(source) if kind&15==2 else g.get(source-1)
   iscall=i is not None and i.mnemonic in ['lcall','ljmp']and((kind&15==2 and i.address+len(i.bytes)-2==source)or(i.bytes[0]in [0x9a,0xea]and len(i.bytes)==width+1))
   destination=i.operands[-1].imm if iscall and kind&15==2 else to
   row={'source_segment':sg['index'],'source_operand':hex(source),'kind':kind,'flags':flags,'target_segment':5,'target_offset':hex(destination),'selector_only_relocation_offset_kept_from_far_instruction':bool(iscall and kind&15==2),'source_header_mode':32 if mode==CAP.CS_MODE_32 else 16,'rooted_far_transfer':iscall,'preceding_bytes':body[max(0,source-4):source+width].hex(),'instruction':i.mnemonic+' '+i.op_str if i else None}
   (refs if iscall else unrooted).append(row)
   if iscall:entry.add(destination)
   if flags&4:break
   source=struct.unpack_from('<H',body,source)[0]
write('integration-round2/P5-segment5-selector-aware-entry-provenance.json',{'UTC':now(),'source_sha256':hashlib.sha256(raw).hexdigest(),'rooted_far_transfers':refs,'other_internal_segment5_references_not_automatically_code_roots':unrooted,'certified_header_mode_transfer_entry_roots':list(map(hex,sorted(entry))),'scope':'NE header-mode rooted callers and exact internal relocation operands. Selector-only fixups preserve offset immediates in rooted far transfers. Segment5 header32bit and actualUSE32contexts agree; data-only references are not promoted.','no_new_optimization_sites':True,'Windows_integration':False})
print('Certified far-transfer entry roots',list(map(hex,sorted(entry))),'rootedrefs',len(refs),'otherrefs',len(unrooted))
