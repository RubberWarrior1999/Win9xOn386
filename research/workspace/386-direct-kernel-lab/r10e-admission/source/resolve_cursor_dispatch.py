"""Trace the cursor dispatch slot; leave arbitrary alias/callback obligations explicit."""
from common import *
import sys,struct,collections
sys.path.insert(0,str(B/'source'));from ne_fastload import parse;from graphics_template_inventory import ne_roots,decode_graph,C as CAP
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);h=ne['NE_offset'];ds=struct.unpack_from('<H',raw,h+0xe)[0];sg=ne['segments'][ds-1];roots=ne_roots(raw,ne);writes=[];refs=[];near=[]
for s in ne['segments']:
 p,n=s['file_start'],s['file_body_size']
 if not p:continue
 if not s['flags']&1:
  graph,sc=decode_graph(raw[p:p+n],CAP.CS_MODE_32 if s['flags']&0x2000 else CAP.CS_MODE_16,0,roots.get(s['index'],[]))
  seq=sorted(graph.items())
  for j,(pc,i) in enumerate(seq):
   for op in i.operands:
    if op.type==CAP.x86.X86_OP_MEM and not op.mem.base and not op.mem.index and op.mem.disp in [0x57,0x59,0x5d]:
     writes.append({'segment':s['index'],'offset':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'operand_access':op.access,'nearby':[{ 'offset':hex(q.address),'instruction':q.mnemonic+' '+q.op_str,'bytes':q.bytes.hex()} for a,q in seq[max(0,j-5):j+2]]})
 for j in range(s['fixup_count']):
  kind,flags,source,target,to=struct.unpack_from('<BBHHH',raw,p+n+2+8*j);seen=set();sites=[]
  while source!=0xffff:
   assert source not in seen;seen.add(source);sites.append(source)
   if flags&4:break
   source=struct.unpack_from('<H',raw,p+source)[0]
  if s['index']==ds and any(0x40<=a<0x70 for a in sites):refs.append({'source_segment':s['index'],'kind':kind,'flags':flags,'sites':sites,'target_segment_or_module':target,'target_offset_or_ordinal':hex(to)})
result={'NE_automatic_data_segment':ds,'initial_data_40_70':raw[sg['file_start']+0x40:sg['file_start']+0x70].hex(),'absolute_slot_references_in_rooted_code':writes,'data_fixups_40_70':refs,'remaining':'Rooted absolute references alone do not exclude writes through aliases, callbacks or all unrooted code. Slot provenance must be closed on all legal paths before certifying its target set.','integration_approved':False}
write('09C3-cursor-dispatch-provenance.json',result);print(json.dumps({'autodata':ds,'references':[{k:v for k,v in r.items() if k!='nearby'} for r in writes],'fixups':refs},indent=2),flush=True)
