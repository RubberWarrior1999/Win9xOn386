"""New region-specific scrutiny; do not confuse code bytes with arbitrary data."""
from pathlib import Path
import sys,json,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import C as CAP,decode_graph,ne_roots
from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);s=ne['segments'][0];b=raw[s['file_start']:s['file_start']+s['file_body_size']];roots=set(ne_roots(raw,ne)[1])|{0xa13,0xa2c,0xa54,0xa70,0xa9e,0xabe,0xaf1,0xb10};g,scope=decode_graph(b,CAP.CS_MODE_16,0,roots)
ranges=[(0,0x130),(0xb50,0xc99),(0xd90,0xe45)]
rows=[{'PC':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for pc,i in sorted(g.items())if any(a<=pc<z for a,z in ranges)]
ref=[]
for pc,i in sorted(g.items()):
 for op in i.operands:
  if op.type==CAP.x86.X86_OP_MEM and op.mem.base==0 and op.mem.index==0 and op.mem.disp in[0x57,0x59,0x5b,0x5d]:ref.append({'PC':hex(pc),'instruction':i.mnemonic+' '+i.op_str,'access':op.access})
write('integration-round2/DIBENG-specific-contract-contexts.json',{'UTC':now(),'rooted_scope':scope,'rows':rows,'slot_and_cursor_index_references':ref,'source_DFA_128bytes':b[0xdfa:0xe7a].hex(),'not_admitted':True})
for r in rows:print(r['PC'],r['instruction'])
print('Slots:',json.dumps(ref),flush=True)
