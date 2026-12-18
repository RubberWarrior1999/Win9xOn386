"""VMM startup ordering: local runs with hidden-call effects explicit residuals."""
from core import *
import re
def examine(t):
 r,l=load(t);s=t['system'];me=s=='me';o=l.u(0x18);entry=l.u(0x1c);b=l.buffers[o]
 call_target=0x111fc if me else 0x15b2;callback=0x10428 if me else 0x7b8
 references=[f for f in l.records if f['target'] in ((o,call_target),(o,callback))]
 callers={};links=[]
 for p in range(len(b)-5):
  if b[p] not in [0xe8,0xe9]:continue
  dest=struct.unpack_from('<i',b,p+1)[0]+p+5
  if dest in (call_target,callback) and (o,p+1) not in l.fixups:callers[p]=dest
 q=collections.deque([entry]);nx={};calls=[];gaps=[];stops=[];svcs=[]
 while q:
  p=q.popleft()
  if p in nx:continue
  d=next(md[32].disasm(b[p:p+15],p));m=d.mnemonic;n=d.size
  if b[p:p+2]==b'\xcd\x20':
   n=6;id=struct.unpack_from('<I',b,p+2)[0];svcs.append([p,id])
   tx=[] if id&0x8000 else [p+n]
  elif d.group(c.CS_GRP_RET) or m.startswith(('iret','hlt','ud2','int3')):
   tx=[];stops.append([p,render(d)])
  elif d.group(c.CS_GRP_JUMP) or d.group(c.CS_GRP_CALL):
   iscall=d.group(c.CS_GRP_CALL)
   tx=[p+n] if m not in ('jmp','ljmp') else []
   dest=None
   if d.operands[0].type==x.X86_OP_IMM and m not in ('lcall','ljmp'):
    f=l.fixups.get((o,p+d.imm_offset))
    if not f:dest=(o,d.operands[0].imm)
    elif f['source_type']==8 and f['additive'] is None:dest=f['target']
   if iscall:calls.append([p,dest])
   elif dest and dest[0]==o and 0<=dest[1]<len(b):tx.append(dest[1])
   else:gaps.append([p,dest])
  else:tx=[p+n]
  nx[p]=tx;q.extend(tx)
 def flood(skip):
  todo=[entry];seen=set()
  while todo:
   at=todo.pop()
   if at not in seen and at!=skip:seen.add(at);todo.extend(nx[at])
  return seen
 calls_to=[p for p,dest in calls if dest==(o,call_target)]
 pcs=[p for p,id in svcs if id in [0x101ab,0x101b5]]
 near=[]
 for p in callers:near.append([hex(p),b[p-12:p+21].hex(),p in nx])
 cap=0x10275 if me else 0x607
 srccells=[f['source'] for f in references]
 cells=[(m,hex(v),l.buffers[m][v-14:v+16].hex()) for m,v in srccells]
 literals=[(f['source'],f['target']) for f in l.records if f['target'] in srccells]
 return dict(system=s,root=[o,hex(entry)],scope='Intraprocedural, including fallthrough for assumed-returning calls and VxD services',nodes=len(nx),stores_cpu_flags=cap in nx,callers=callers,recognized_init_calls=calls_to,near=near,init_dominated_by_cpu_store=[p not in flood(cap) for p in calls_to],reachable_without_init=[p in flood(calls_to[0]) for p in pcs] if calls_to else None,callback_references=references,reference_bytes=cells,references_to_cells=literals,unresolved_local_transfers=gaps,termini=stops,svc_specific=pcs,all_calls=calls,services=svcs)
for t in idx:
 if t['name']!='VMM':continue
 out=examine(t)
 save(t['system']+'-order.json',out)
 print(out['system'],out['near'],out['nodes'],out['init_dominated_by_cpu_store'],out['reference_bytes'],out['unresolved_local_transfers'][:5],flush=True)

