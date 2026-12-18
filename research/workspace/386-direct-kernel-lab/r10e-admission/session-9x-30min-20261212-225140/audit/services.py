"""Selected service evidence. No code execution, including service targets."""
from core import *
import re
def extract(le,o,pc,n):
 b=le.at(o,pc,n)
 return dict(object=o,pc=pc,hex=b.hex(),fixes=[[a,le.fixups[o,a]['source_type'],le.target(o,a)] for a in range(pc,pc+n) if (o,a) in le.fixups],incoming=[f for f in le.records if f['target'] and f['target'][0]==o and pc<=f['target'][1]<pc+n])
if __name__=='__main__':
 for t in idx:
  if t['name']!='VMM':continue
  r,le=load(t);s=t['system'];d=le.ddb_info()
  o,base=d['service_table']
  entries={i:le.target(o,base+4*i) for i in range(d['service_count'])}
  print(s,hex(base),hex(d['service_count']))
  items={hex(id):extract(le,*entries[id],160) for id in [0xbb,0x1ab]}
  if s=='me':
   items['table']=extract(le,19,0xd27,369)
   items['other']=extract(le,19,0x1600,114)
   items['flush_call']=extract(le,1,0xbe32,80)
  else:
   items['table']=extract(le,1,0x4960,305)
   items['near']=extract(le,13,0x1a70 if s=='98fe' else 0x1a98,148)
  for name,w in items.items():
   w['service_for_entry']=[hex(i) for i,tgt in entries.items() if tgt==(w['object'],w['pc'])]
  items['inline_service_calls']={hex(id):[(o,hex(i.start())) for o,b in le.buffers.items() if le.objects[o-1]['flags']&4 for i in re.finditer(re.escape(b'\xcd\x20'+struct.pack('<I',id+0x10000)),b)] for id in [0xbb,0x1ab,0x1b1]}
  items['special_raw']={signature:[(o,hex(i.start())) for o,b in le.buffers.items() if le.objects[o-1]['flags']&4 for i in re.finditer(re.escape(bytes.fromhex(signature)),b)] for signature in ['0f09','0f0139','0f20e0','0f22e0']}
  items['rel32_possible_to_invlpg']=[]
  for o,b in le.buffers.items():
   for i in re.finditer(b'[\xe8\xe9](?=....)',b,re.S):
    start=i.start();dest=start+5+struct.unpack_from('<i',b,start+1)[0]
    if 0<=dest<len(b) and b[dest:dest+3]==b'\x0f\x01\x39':
     items['rel32_possible_to_invlpg'].append([o,hex(start),hex(dest),le.target(o,start+1)])
  save(s+'-services.json',items)

