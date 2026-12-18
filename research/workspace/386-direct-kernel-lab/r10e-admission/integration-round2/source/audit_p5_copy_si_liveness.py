"""The shorter REP changes SI: prove bounded normal-flow death or report the first reader."""
from pathlib import Path
import sys, collections
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'))
from ne_fastload import parse
from graphics_template_inventory import C as cap, decode_graph
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();sg=parse(raw)['segments'][4]
b=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
roots={int(x,16)for x in read('integration-round2/P5-format-dispatch-frame-writers.json')['conditional_roots']}
roots|={int(x,16)for x in read('integration-round2/P5-segment5-selector-aware-entry-provenance.json')['certified_header_mode_transfer_entry_roots']}
roots|={0xff3,0x3900,0x3b98}
g,scope=decode_graph(b,cap.CS_MODE_32,0,roots)
SI={cap.x86.X86_REG_SI,cap.x86.X86_REG_ESI}
returns=sorted(i.address+i.size for i in g.values()if i.mnemonic=='call'and i.operands[0].type==cap.x86.X86_OP_IMM and i.operands[0].imm==0xf74)
starts=[(0xff6,(ret,),f'FF3 return to{ret:04X}')for ret in returns]+[(0x3903,(),'3900 inline'),(0x3b9b,(),'3B98 inline')]

def audit(start,stack):
 todo=[(start,stack,())];seen=set();kills=[];blocked=[]
 while todo:
  pc,frames,path=todo.pop();key=(pc,frames)
  if key in seen:continue
  seen.add(key)
  if len(seen)>10000:blocked.append({'PC':hex(pc),'reason':'State budget'});break
  i=g.get(pc)
  if i is None:blocked.append({'PC':hex(pc),'reason':'Outside rooted decode'});continue
  readregs,writeregs=map(set,i.regs_access())
  zero=i.mnemonic in ['xor','sub']and len(i.operands)==2 and all(o.type==cap.x86.X86_OP_REG for o in i.operands)and i.operands[0].reg==i.operands[1].reg and i.operands[0].reg in SI
  row={'PC':hex(pc),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}
  if not zero and readregs&SI:
   blocked.append({**row,'reason':'Reads changed low16 SI before overwrite','return_stack':list(map(hex,frames)),'path_tail':list(path[-16:])});continue
  if writeregs&SI:
   kills.append(row);continue
  nxt=pc+i.size;path=path+(hex(pc),)
  if i.mnemonic in ['ret','retf']:
   if not frames:blocked.append({**row,'reason':'Escapes current call context before SI overwrite'})
   elif i.mnemonic=='retf':blocked.append({**row,'reason':'Far return requires context composition'})
   else:todo.append((frames[-1],frames[:-1],path))
  elif i.group(cap.CS_GRP_CALL):
   if i.mnemonic!='call'or not i.operands or i.operands[0].type!=cap.x86.X86_OP_IMM or len(frames)>=8:
    blocked.append({**row,'reason':'Unresolved/over-depth call contract'})
   else:todo.append((i.operands[0].imm,frames+(nxt,),path))
  elif i.group(cap.CS_GRP_JUMP):
   if not i.operands or i.operands[0].type!=cap.x86.X86_OP_IMM:blocked.append({**row,'reason':'Unresolved branch'})
   else:
    todo.append((i.operands[0].imm,frames,path))
    if i.mnemonic!='jmp':todo.append((nxt,frames,path))
  else:todo.append((nxt,frames,path))
 return {'visited_states':len(seen),'first_overwrites':kills,'unclosed_paths':blocked,'all_explored_paths_kill_before_use':not blocked}

rows=[{'start':hex(pc),'initial_return_stack':list(map(hex,stack)),'context':label,**audit(pc,stack)}for pc,stack,label in starts]
write('integration-round2/P5-generator-SI-liveness.json',{'UTC':now(),'source_SHA256':hashlib.sha256(raw).hexdigest(),'rooted_scope':scope,'REP_FF3_caller_returns':list(map(hex,returns)),'contexts':rows,
 'changed_state':'REP address16 source SI advances by2 instead of7; high ESI unchanged. New source address may also differ.',
 'scope':'Conservative bounded normal-flow low16 SI analysis. Known direct calls followed; unresolved calls/returns remain open. No assumption that volatile registers are automatically dead.',
 'not_proved':['Every indirect caller or root','EDI/layout/publication observers','Memory faults and asynchronous observers','Full generator cost or Windows admission'], 'Windows_integration':False,'catalogue_growth':0})
print([(row['context'],row['all_explored_paths_kill_before_use'],len(row['unclosed_paths']))for row in rows])
