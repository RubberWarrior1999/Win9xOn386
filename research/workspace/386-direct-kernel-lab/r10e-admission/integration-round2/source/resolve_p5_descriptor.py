"""Resolve the actual length/source table behind the retained P5 copy event."""
from pathlib import Path
import sys,json,gzip,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);s=ne['segments'][4];b=raw[s['file_start']:s['file_start']+s['file_body_size']];rows=[];other=[]
for line in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt'):
 c=json.loads(line)
 if c['completed']and c['bytes_match']and c['source_segment']==5 and c['source']==0x3376:
  w=c['context']
  if not(w[5]==0xff3 and w[4]&0x40 and w[12]==w[0]and w[13]==w[1]):
   other.append({'copy':c['index'],'PC':hex(w[5]),'CS':hex(w[0]),'DS':hex(w[12]),'length':c['length']});continue
  at=(w[24]+4*w[25]-4)&0xffffffff;assert at+4<=len(b)
  source,n=struct.unpack_from('<HH',b,at);assert(source,n)==(0x3376,7)
  rows.append({'copy':c['index'],'table_entry':hex(at),'table':b[at:at+4].hex(),'table_EDX':hex(w[24]),'index_EBX':w[25],'length':n,'source':hex(source),'generation_phase':c['phase'],'destination_base':hex(c['destination_base']),'destination_offset':hex(c['destination_offset'])})
assert rows
literal=[];needle=struct.pack('<HH',0x3376,7)
for at in range(len(b)-3):
 if b[at:at+4]==needle:literal.append(hex(at))
out={'UTC':now(),'source_sha256':hashlib.sha256(raw).hexdigest(),'verified_events':rows,'other_copy_paths_not_bound':other,'bound_descriptor_entries':sorted(set(r['table_entry']for r in rows)),'literal_table_candidates_not_automatically_reachable':literal,'specific_obligation_closed':'For the verified P5 source-copy events at DIB5:0FF3, DIB5:0FE9/0FEE reads this source/length pair before REP. This seven-byte copy is table-controlled, not an unexplained immediate. Other paths are listed separately.','remaining':['All combinations and selector policy using this table entry','Generated-body internal offsets/fixups and publication/lifetime','Tail ADD flag contract and DF0 at all legal entries','Whole-body fault/retry composition and measured generation/execution cost'],'integration':False}
write('integration-round2/P5-resolved-length-descriptor.json',out)
print(json.dumps({k:v for k,v in out.items()if k!='verified_events'},indent=2));print('events',len(rows),flush=True)
