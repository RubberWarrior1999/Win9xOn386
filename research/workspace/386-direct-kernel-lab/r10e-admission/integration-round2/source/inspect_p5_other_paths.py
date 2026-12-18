from pathlib import Path
import sys,json,gzip
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import C as CAP
from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();s=parse(raw)['segments'][4];b=raw[s['file_start']:s['file_start']+s['file_body_size']];md=CAP.Cs(CAP.CS_ARCH_X86,CAP.CS_MODE_32);md.detail=True;out=[]
for start,end in [(0x38c0,0x3920),(0x3b60,0x3bc0)]:
 rows=[{'PC':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for i in md.disasm(b[start:end],start)]
 out.append({'start':hex(start),'kind':'Bounded linear predecessor context ending at a separately observed REP; not a rooted reachability proof','rows':rows})
events=[]
for line in gzip.open(D/'windows/fe-A3/code-copy-references.jsonl.gz','rt'):
 c=json.loads(line)
 if c['source_segment']==5 and c['source']==0x3376 and c['context'][5]!=0xff3:events.append(c)
write('integration-round2/P5-other-copy-paths.json',{'UTC':now(),'disassembly':out,'events':events,'all_contracts_closed':False})
for block in out:
 for r in block['rows']:print(r['PC'],r['instruction'])
