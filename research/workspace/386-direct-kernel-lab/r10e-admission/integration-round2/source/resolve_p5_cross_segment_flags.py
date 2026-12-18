"""Follow actual NE far-immediate fixups to a fixed point, then inspect P5 flag writers."""
from pathlib import Path
import sys, struct, collections
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'))
from ne_fastload import parse
from graphics_template_inventory import C as cap, decode_graph, ne_roots
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes()
ne=parse(raw);roots=ne_roots(raw,ne);initial={k:sorted(v)for k,v in roots.items()}
bodies={s['index']:raw[s['file_start']:s['file_start']+s['file_body_size']]for s in ne['segments']if s['file_start']and not s['flags']&1}
fixups=collections.defaultdict(list)
for s in ne['segments']:
 if s['index']not in bodies:continue
 body=bodies[s['index']];fix=raw[s['file_start']+s['file_body_size']:s['file_end_including_fixups']]
 for index in range(s['fixup_count']):
  kind,flags,source,target,to=struct.unpack_from('<BBHHH',fix,2+8*index)
  if flags&3 or kind&15 not in [2,3,11]:continue
  width={2:2,3:4,11:6}[kind&15];seen=set()
  while source!=65535:
   assert source not in seen and source+width<=len(body);seen.add(source)
   fixups[s['index']].append((kind&15,source,target,to,width))
   if flags&4:break
   source=struct.unpack_from('<H',body,source)[0]
transfers={};rounds=[];graphs={};scopes={}
for iteration in range(32):
 additions=[]
 for s in ne['segments']:
  n=s['index']
  if n not in bodies:continue
  mode=cap.CS_MODE_32 if s['flags']&0x2000 else cap.CS_MODE_16
  graph,scope=decode_graph(bodies[n],mode,0,roots.get(n,[]));graphs[n]=graph;scopes[n]=scope
  direct=[i for i in graph.values()if i.mnemonic in ['lcall','ljmp']and len(i.operands)==2 and all(o.type==cap.x86.X86_OP_IMM for o in i.operands)]
  for kind,source,target,to,width in fixups[n]:
   instruction=next((i for i in direct if i.address+i.size-(2 if kind==2 else width)==source),None)
   if instruction is None:continue
   destination=instruction.operands[-1].imm if kind==2 else to
   key=(n,instruction.address,source,target,destination)
   transfers[key]={'source_segment':n,'PC':hex(instruction.address),'bytes':instruction.bytes.hex(),'instruction':instruction.mnemonic+' '+instruction.op_str,'fixup_kind':kind,'fixup_source':hex(source),'target_segment':target,'target_PC':hex(destination),'first_iteration':transfers.get(key,{}).get('first_iteration',iteration)}
   if target in bodies and 0<=destination<len(bodies[target])and destination not in roots[target]:
    roots[target].add(destination);additions.append({'segment':target,'PC':hex(destination),'via_segment':n,'via_PC':hex(instruction.address)})
 rounds.append({'iteration':iteration,'new_roots':additions})
 if not additions:break
else:raise AssertionError('Cross-segment fixed point did not converge')
writers=[]
for n,graph in graphs.items():
 for pc,i in sorted(graph.items()):
  matches=[o for o in i.operands if o.type==cap.x86.X86_OP_MEM and o.mem.base in [cap.x86.X86_REG_BP,cap.x86.X86_REG_EBP]and o.mem.disp in [-0xde,-0x12a]and o.access&cap.CS_AC_WRITE]
  if not matches:continue
  writers.append({'segment':n,'PC':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'fields':[hex(o.mem.disp)for o in matches],
                  'context':[{'PC':hex(at),'bytes':j.bytes.hex(),'instruction':j.mnemonic+' '+j.op_str}for at,j in sorted(graph.items())if pc-32<=at<=pc+16]})
write('integration-round2/P5-cross-segment-format-flag-provenance.json',{'UTC':now(),'source_SHA256':hashlib.sha256(raw).hexdigest(),'initial_NE_entry_roots':initial,'rounds':rounds,'rooted_internal_far_transfers':list(transfers.values()),'final_roots':{k:list(map(hex,sorted(v)))for k,v in roots.items()},'scopes':scopes,'flag_writers':writers,
 'decision':'These are certified direct NE-entry/far-transfer chains. Indirect calls, arbitrary frame aliases and conditional format-dispatch roots are not closed by this fixed point. No absent writer is labeled nonexistent.',
 'conditional_format_dispatch_evidence_separate':'P5-format-dispatch-frame-writers.json','Windows_integration':False,'catalogue_growth':0})
print('NE direct-far closure rounds:',len(rounds),'transfers:',len(transfers),'flag writes:',len(writers))
print([{k:v for k,v in row.items()if k!='context'}for row in writers])
