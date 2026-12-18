"""Resolve actual NE import fixups and backing-pointer stores, without guessing ordinals."""
from pathlib import Path
import sys,struct,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
from graphics_template_inventory import C as CAP,decode_graph,ne_roots
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);h=ne['NE_offset'];sg=ne['segments'][0];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
f=fat_view(E/'windows/fe-r10e-dx1')
try:krnl=f.read('WINDOWS/SYSTEM/KRNL386.EXE')
finally:f.close()
kh=struct.unpack_from('<I',krnl,60)[0];names={}
for start in [kh+struct.unpack_from('<H',krnl,kh+0x26)[0],struct.unpack_from('<I',krnl,kh+0x2c)[0]]:
 at=start
 while krnl[at]:
  n=krnl[at];name=krnl[at+1:at+1+n].decode('cp1252');ordinal=struct.unpack_from('<H',krnl,at+1+n)[0];names.setdefault(ordinal,[]).append(name);at+=n+3
mods=[];mt=struct.unpack_from('<H',raw,h+0x28)[0]+h;it=struct.unpack_from('<H',raw,h+0x2a)[0]+h
for j in range(struct.unpack_from('<H',raw,h+0x1e)[0]):
 at=it+struct.unpack_from('<H',raw,mt+2*j)[0];mods.append(raw[at+1:at+1+raw[at]].decode('cp1252'))
calls=[]
for j in range(sg['fixup_count']):
 kind,flags,src,target,ordinal=struct.unpack_from('<BBHHH',raw,sg['file_start']+sg['file_body_size']+2+8*j);sites=[];seen=set()
 while src!=65535:
  assert src not in seen;seen.add(src);sites.append(src)
  if flags&4:break
  src=struct.unpack_from('<H',body,src)[0]
 if flags&3==1:
  selected=[v for v in sites if 0x4c1<=v<0x5d0 or 0xc39<=v<0xc99]
  if selected:calls.append({'module':mods[target-1],'ordinal':ordinal,'actual_kernel_names':names.get(ordinal,[])if mods[target-1].upper()=='KERNEL'else[],'source_operand_offsets':list(map(hex,selected))})
g,scope=decode_graph(body,CAP.CS_MODE_16,0,set(ne_roots(raw,ne)[1])|{0xa13,0xa2c,0xa54,0xa70,0xa9e,0xabe,0xaf1,0xb10})
rows=[{'PC':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for pc,i in sorted(g.items())if 0x4c1<=pc<0x5d0]
write('integration-round2/DIBENG-allocation-provenance.json',{'UTC':now(),'kernel_source_sha256':hashlib.sha256(krnl).hexdigest(),'resolved_fixups':calls,'backing_initialization_context':rows,'does_not_certify_all_pointer_aliases':True})
print(json.dumps(calls,indent=2));
for r in rows:print(r['PC'],r['instruction'])
