"""Existing P5 only: resolve all observed emitter paths and inspect following code."""
from pathlib import Path
import sys,json,gzip,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
from graphics_template_inventory import C as CAP
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();s=parse(raw)['segments'][4];b=raw[s['file_start']:s['file_start']+s['file_body_size']];objects=json.loads((D/'windows/fe-A3/generated-objects.json').read_text())['objects'];reader=DContent();md=CAP.Cs(CAP.CS_ARCH_X86,CAP.CS_MODE_32);rows=[]
try:
 for line in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt'):
  c=json.loads(line)
  if not(c['source_segment']==5 and c['source']==0x3376 and c['completed']and c['bytes_match']):continue
  w=c['context'];pc=w[5];assert w[4]&0x40
  if pc==0xff3:at=(w[24]+4*w[25]-4)&0xffffffff;na=at+2
  elif pc==0x3900:at=(w[24]+4*w[25]+0x24)&0xffffffff;na=at+2
  elif pc==0x3b98:at=(2*w[25]+0x3bf6)&0xffffffff;na=(2*w[25]+0x3bec)&0xffffffff
  else:raise AssertionError(('Unexpected P5 emitter',pc))
  assert struct.unpack_from('<H',b,at)[0]==0x3376 and struct.unpack_from('<H',b,na)[0]==7
  owners=[]
  for o in objects:
   if o['base']==c['destination_base']and o['first_copy']<=c['index']<=o['last_copy']:
    data=reader.get(o['index']);dst=c['destination_offset'];same=data[dst:dst+7]==bytes.fromhex('6626890783c702');suffix=data[dst+7:dst+32];decoded=[i.mnemonic+' '+i.op_str for i in md.disasm(suffix,dst+7)][:4]
    owners.append({'object':o['index'],'entry':o['entry'],'copy_bytes_still_present':same,'offset':hex(dst),'following':decoded,'suffix':suffix.hex()})
  rows.append({'copy':c['index'],'emitter_PC':hex(pc),'source_entry':hex(at),'length_entry':hex(na),'owners':owners})
finally:reader.close()
patterns=collections.Counter(tuple(o['following'])for r in rows for o in r['owners']if o['copy_bytes_still_present'])
out={'UTC':now(),'observed_P5_source_copies':len(rows),'source_length_pairs':sorted(set((r['source_entry'],r['length_entry'])for r in rows)),'all_three_observed_REP_paths_bound':True,'uses':rows,'following_patterns':[{'instructions':list(k),'count':v}for k,v in patterns.items()],'scope':'Existing retained FE-A3 source3376 only; no claim about all possible future generated bodies.','integration':False}
write('integration-round2/P5-all-observed-emitter-uses.json',out)
print(json.dumps({k:v for k,v in out.items()if k!='uses'},indent=2),flush=True)
