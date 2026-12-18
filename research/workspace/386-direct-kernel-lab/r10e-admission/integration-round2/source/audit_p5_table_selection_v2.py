"""Resolve selector/table obligations for P5 only; no new candidates or repeated DF proofs."""
from pathlib import Path
import sys,struct,gzip
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import C as CAP,decode_graph,ne_roots
from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);sg=ne['segments'][4];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
copies=[json.loads(l)for l in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt')];roots={0xe5,0xff3,0x3900,0x3b98}|{c['context'][5]for c in copies if c['source_segment']==5 and c['context'][4]&0x40}
incoming=read('integration-round2/P5-segment5-selector-aware-entry-provenance.json');roots|={int(x,16)for x in incoming['certified_header_mode_transfer_entry_roots']}
g,scope=decode_graph(body,CAP.CS_MODE_32,0,roots);references=[];immediates=[]
for pc,i in sorted(g.items()):
 for o in i.operands:
  if o.type==CAP.x86.X86_OP_MEM and o.mem.base==CAP.x86.X86_REG_EBP and o.mem.disp in [-0x1a,-0x6c,-0x68]:references.append({'PC':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'access':o.access})
  elif o.type==CAP.x86.X86_OP_IMM and 0x3000<=o.imm<=0x3280:immediates.append({'PC':hex(pc),'instruction':i.mnemonic+' '+i.op_str,'immediate':hex(o.imm)})
tables=[]
for at in [0x318b,0x31cb,0x31fb,0x323b]:
 source,length=struct.unpack_from('<HH',body,at);assert(source,length)==(0x3376,7)
 tables.append({'entry':hex(at),'source':hex(source),'length':length,'observed_FE_A3':at in [0x318b,0x31cb],'surrounding_pairs':[{'offset':hex(p),'source':hex(struct.unpack_from('<H',body,p)[0]),'length':struct.unpack_from('<H',body,p+2)[0]}for p in range(at-12,at+17,4)]})
contexts=[]
for ref in references:
 if not ref['access']&CAP.CS_AC_WRITE:continue
 p=int(ref['PC'],16);contexts.append({'writer':ref,'context':[{'PC':hex(pc),'instruction':i.mnemonic+' '+i.op_str}for pc,i in sorted(g.items())if p-24<=pc<=p+32]})
write('integration-round2/P5-table-selection-entry-closed-audit.json',{'UTC':now(),'source_sha256':hashlib.sha256(raw).hexdigest(),'live_mode_evidence':'PreservedCS.D/B=1copycontexts, not NEdefault mode','rooted_scope':scope,'incoming_NE_call_evidence':'P5-segment5-selector-aware-entry-provenance.json','rooted_entry_offsets':list(map(hex,sorted(roots))),'builder_table_local_references':references,'writer_contexts':contexts,'table_range_immediate_references':immediates,'four_adjacent_source_length_entries':tables,'question':'Can the two unobserved3376/7descriptor entries be excluded from the386route by actualCPU/format guards?','answer':'Pending contextual dataflow; literal table membership alone does not establish the guard. Do not globally shorten source3376 or claim unused entries unreachable.','catalogue_growth':0,'Windows_admission':False})
print('P5 table-local references',len(references),'writercontexts',len(contexts),'nearbytableimmediates',len(immediates));print('writers',[x['writer']for x in contexts]);print('immediates',immediates)
