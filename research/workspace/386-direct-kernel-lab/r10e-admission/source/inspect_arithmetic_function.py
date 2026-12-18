"""Rooted NE evidence and cursor-function hypothesis for the existing09C3 site."""
from common import *
import sys,struct,collections
sys.path.insert(0,str(B/'source'));from ne_fastload import parse;from graphics_template_inventory import decode_graph,ne_roots,C as CAP
path=C/'constructor-candidates/98fe/DIBENG.DLL';raw=path.read_bytes();ne=parse(raw);h=ne['NE_offset'];entries={};at=h+struct.unpack_from('<H',raw,h+4)[0];end=at+struct.unpack_from('<H',raw,h+6)[0];ordinal=1
while at<end:
 count,segment=raw[at:at+2];at+=2
 if not count:break
 if not segment:ordinal+=count;continue
 width=6 if segment==255 else 3
 for j in range(count):
  if segment==255:seg=raw[at+3];off=struct.unpack_from('<H',raw,at+4)[0]
  else:seg=segment;off=struct.unpack_from('<H',raw,at+1)[0]
  entries[ordinal]=(seg,off);ordinal+=1;at+=width
names={}
for label,start,limit in [('resident',h+struct.unpack_from('<H',raw,h+0x26)[0],len(raw)),('nonresident',struct.unpack_from('<I',raw,h+0x2c)[0],len(raw))]:
 at=start
 while at<limit and raw[at]:
  n=raw[at];name=raw[at+1:at+1+n].decode('cp1252');o=struct.unpack_from('<H',raw,at+1+n)[0];names.setdefault(o,[]).append(name);at+=n+3
seg=ne['segments'][0];body=raw[seg['file_start']:seg['file_end_including_fixups']-seg['fixup_bytes']];roots=ne_roots(raw,ne)[1];graph,scope=decode_graph(body,CAP.CS_MODE_16,0,roots);assert 0x9c3 in graph and graph[0x9c3].mnemonic=='neg'
near=[];reach=[];rooted_names=[]
for o,(s,off) in entries.items():
 if s==1:
  g,sc=decode_graph(body,CAP.CS_MODE_16,0,[off]);rooted_names.append({'ordinal':o,'names':names.get(o,[]),'entry':hex(off),'reaches09C3_by_direct_graph':0x9c3 in g,'scope':sc})
for at,i in sorted(graph.items()):
 if 0x880<=at<=0xb50:near.append({'offset':hex(at),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str})
 if (i.group(CAP.CS_GRP_JUMP) or i.group(CAP.CS_GRP_CALL)) and i.operands and i.operands[0].type==CAP.x86.X86_OP_IMM and i.operands[0].imm in [0x93d,0x978,0x9a7,0x9c3,0x9c5,0x9c8,0x9ca]:reach.append({'from':hex(at),'to':hex(i.operands[0].imm),'instruction':i.mnemonic+' '+i.op_str})
result={'source':str(path),'sha256':sha(path),'segment':1,'mode':16,'rooted_CFG_scope':scope,'exports':rooted_names,'direct_references':reach,'target_instruction_reachable':True,'near_function':near,'hypothesis':'Likely software cursor clipping:height34,width48,source row stride6,coordinate clips and AND/XOR mask routines. Confirm via exports and legitimate cursor workload, not bare byte pattern.','compact_inplace_cannot_fallthrough_old_ADD':True,'new_variants_generated':0}
write('arithmetic-function09C3.json',result);update('arith09c3','running','arithmetic-function09C3.json');print(json.dumps({k:v for k,v in result.items() if k!='near_function'},indent=2),flush=True)
