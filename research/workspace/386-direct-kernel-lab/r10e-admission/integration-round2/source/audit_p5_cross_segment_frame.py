"""Trace the shared Win16 frame feeding USE32 emitters, without guessing root entries."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
from graphics_template_inventory import C as CAP,decode_graph,ne_roots
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);allroots=ne_roots(raw,ne);rows=[];contexts=[];scopes=[]
fields=[(-0x1a,4),(-0x6c,4),(-0x68,4)]
for number in [2,3]:
 sg=ne['segments'][number-1];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']];mode=CAP.CS_MODE_32 if sg['flags']&0x2000 else CAP.CS_MODE_16;g,scope=decode_graph(body,mode,0,allroots.get(number,[]));scopes.append({'segment':number,'scope':scope,'mode':32 if mode==CAP.CS_MODE_32 else 16})
 for pc,i in sorted(g.items()):
  for op in i.operands:
   if op.type!=CAP.x86.X86_OP_MEM or op.mem.base not in [CAP.x86.X86_REG_BP,CAP.x86.X86_REG_EBP]:continue
   overlaps=[hex(a)for a,n in fields if max(a,op.mem.disp)<min(a+n,op.mem.disp+op.size)]
   if not overlaps:continue
   row={'segment':number,'PC':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'operand_access':op.access,'operand_width':op.size,'overlapping_frame_fields':overlaps};rows.append(row)
   if op.access&CAP.CS_AC_WRITE:contexts.append({'writer':row,'context':[{'PC':hex(a),'instruction':v.mnemonic+' '+v.op_str}for a,v in sorted(g.items())if pc-32<=a<=pc+40]})
write('integration-round2/P5-cross-segment-frame-writers.json',{'UTC':now(),'source_sha256':hashlib.sha256(raw).hexdigest(),'scopes':scopes,'field_references':rows,'writer_contexts':contexts,'reason':'USE32 segment5 starts with MOVZX EBP,BP and consumes a frame supplied by Win16 callers. Lack of a segment5 EBP writer does not imply the fields have no initializer.','source_call_entry_evidence':'P5-segment5-selector-aware-entry-provenance.json','must_still_prove_shared_frame_and_all_paths':True,'Windows_integration':False,'catalogue_growth':0})
print('Cross-segment frame writers',len(contexts));print([c['writer']for c in contexts])
