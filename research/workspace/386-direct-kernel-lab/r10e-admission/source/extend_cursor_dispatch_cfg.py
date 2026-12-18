"""Resolve the8 constant cursor dispatch destinations before entry auditing.

No claim that arbitrary external callbacks or byte aliases are proved absent.
"""
from common import *
import sys,struct
sys.path.insert(0,str(B/'source'));from ne_fastload import parse;from graphics_template_inventory import decode_graph,ne_roots,C as CAP
source=read('09C3-cursor-dispatch-provenance.json');targets=set()
for r in source['absolute_slot_references_in_rooted_code']:
 if r['segment']==1 and r['operand_access']==2 and r['instruction'].startswith(('mov word ptr [0x57], 0x','mov word ptr [0x59], 0x')):
  targets.add(int.from_bytes(bytes.fromhex(r['bytes'])[-2:],'little'))
assert targets=={0xa13,0xa2c,0xa54,0xa70,0xa9e,0xabe,0xaf1,0xb10}
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);sg=ne['segments'][0];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']];roots=ne_roots(raw,ne)[1]|targets;graph,scope=decode_graph(body,CAP.CS_MODE_16,0,roots);refs=[];indirect=[];readers=[]
for pc,i in sorted(graph.items()):
 transfer=i.group(CAP.CS_GRP_JUMP) or i.group(CAP.CS_GRP_CALL)
 if transfer:
  if i.operands and i.operands[0].type==CAP.x86.X86_OP_IMM and 0x9c1<=i.operands[0].imm<0x9dc:refs.append({'from':hex(pc),'to':hex(i.operands[0].imm),'instruction':i.mnemonic+' '+i.op_str})
  elif i.mnemonic not in ['lcall','ljmp'] and (not i.operands or i.operands[0].type!=CAP.x86.X86_OP_IMM):indirect.append({'offset':hex(pc),'instruction':i.mnemonic+' '+i.op_str})
 for op in i.operands:
  if op.type==CAP.x86.X86_OP_MEM and op.mem.segment==CAP.x86.X86_REG_CS and op.access&CAP.CS_AC_READ:
   if not op.mem.base and not op.mem.index and max(0x9c1,op.mem.disp)<min(0x9dc,op.mem.disp+op.size):readers.append({'offset':hex(pc),'instruction':i.mnemonic+' '+i.op_str})
assert not scope['budget_exhausted'] and not scope['overlapping_decodes'];assert {(x['from'],x['to']) for x in refs}=={('0x9b4','0x9c3'),('0x9c1','0x9ca')}
write('09C3-resolved-dispatch-CFG.json',{'constant_dispatch_destinations':list(map(hex,sorted(targets))),'CFG':scope,'direct_incoming_after_dispatch_extension':refs,'remaining_near_indirect_transfers':indirect,'literal_CS_read_conflicts':readers,'closed':'All8 known dispatch routines included; no new direct entry into relocated interior found.','still_open':['all writable aliases of dispatch slots','external callback contracts','unknown code-byte observers','shifted-PC fault recovery applicability in Windows'],'Windows_integration_approved':False});print('Extended8dispatch roots:',scope,'incoming:',refs,'nearindirect:',indirect,flush=True)
