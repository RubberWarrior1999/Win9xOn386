"""Bounded context for the three remaining local DIBENG copy consumers."""
from pathlib import Path
import sys,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'))
from graphics_template_inventory import C as CAP,decode_graph,ne_roots
from ne_fastload import parse
p=C/'constructor-candidates/98fe/DIBENG.DLL';raw=p.read_bytes();ne=parse(raw);sg=ne['segments'][0];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
roots=set(ne_roots(raw,ne).get(1,[]))|{0xa13,0xa2c,0xa54,0xa70,0xa9e,0xabe,0xaf1,0xb10};g,scope=decode_graph(body,CAP.CS_MODE_16,0,roots)
ranges=[(0x310,0x3f0),(0x640,0x720),(0x880,0x940),(0xc80,0xd60)]
rows=[{'pc':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for pc,i in sorted(g.items())if any(a<=pc<b for a,b in ranges)]
out={'UTC':now(),'source':str(p),'source_sha256':sha(p),'rooted_scope':scope,'rows':rows,'admission':False,'purpose':'Trace selector and offset origins. Syntactic non-CS operands alone are not an alias exclusion.'}
write('integration-round1/DIBENG-local-consumer-contexts.json',out)
for r in rows:print(r['pc'],r['bytes'],r['instruction'])
