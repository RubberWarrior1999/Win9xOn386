"""Conservative fixed-point liveness of the six arithmetic flags."""
from collections import defaultdict,deque
BITS={'cf':1,'pf':2,'af':4,'zf':8,'sf':16,'of':32};ALL=63
CONDS={'o':32,'no':32,'b':1,'c':1,'nae':1,'ae':1,'nb':1,'nc':1,'e':8,'z':8,'ne':8,'nz':8,'be':9,'na':9,'a':9,'nbe':9,'s':16,'ns':16,'p':2,'pe':2,'np':2,'po':2,'l':48,'nge':48,'ge':48,'nl':48,'le':56,'ng':56,'g':56,'nle':56}
def model(mn,op):
 mn=mn.removeprefix('lock ');read=kill=0;known=True
 if mn in ['add','sub','cmp','neg']:kill=ALL
 elif mn in ['adc','sbb']:read=1;kill=ALL
 elif mn in ['inc','dec']:kill=ALL^1
 elif mn in ['and','or','xor','test']:kill=ALL^4
 elif mn in ['imul','mul']:kill=33
 elif mn=='sahf':kill=31
 elif mn in ['popf','popfd']:kill=ALL
 elif mn in ['clc','stc']:kill=1
 elif mn=='cmc':read=1;kill=1
 elif mn.startswith('set')or mn.startswith('cmov'):
  c=mn[3:]if mn.startswith('set')else mn[4:];read=CONDS.get(c,ALL)
 elif mn.startswith('j')and mn not in ['jmp','ljmp','jcxz','jecxz']:read=CONDS.get(mn[1:],ALL)
 elif mn in ['loope','loopz','loopne','loopnz']:read=8
 elif mn in ['shl','sal','shr','sar','rol','ror']:
  try:n=int(op.rsplit(', ',1)[1],0)&31
  except Exception:n=None
  if n:
   kill=(ALL^4)if mn in ['shl','sal','shr','sar']else 1
   if n!=1:kill&=~32
 elif mn in ['mov','lea','movzx','movsx','xchg','bswap','push','pop','nop','not','cdq','cwd','cwde','cbw','cld','std','cli','sti','jmp','ljmp','jcxz','jecxz','loop','lds','les','lfs','lgs','lss']:
  pass
 else:known=False;read=ALL
 # A faulting access can expose the incoming EFLAGS before a nominal overwrite.
 # LEA computes an address without accessing memory.
 if '['in op and mn!='lea':read|=ALL
 if mn in ['push','pop','pusha','pushad','pushal','popa','popad','popal','popf','popfd','enter','leave','cli','sti']:read|=ALL
 if mn=='mov'and any(token in op.replace(',',' ').split()for token in ['cs','ds','es','ss','fs','gs','cr0','cr1','cr2','cr3','cr4','dr0','dr1','dr2','dr3','dr4','dr5','dr6','dr7']):read|=ALL
 return read,kill,known
def liveness(seen):
 reverse=defaultdict(list);reads={};kills={};live={};unresolved=set()
 for a,(size,mn,op)in seen.items():
  read,kill,known=model(mn,op);reads[a]=read;kills[a]=kill
  stop=mn in ['call','lcall','ret','retf','iret','iretd','int','int3','hlt','ud2']
  successors=[]if stop else[a+size]
  if mn in ['jmp','ljmp']or mn.startswith(('j','loop')):
   try:dest=int(op,0)
   except ValueError:dest=None
   if dest is None:read|=ALL;successors=[];unresolved.add(a)
   else:successors=[dest]+([]if mn in ['jmp','ljmp']else successors)
  if stop:read|=ALL
  for dest in successors:
   if dest in seen:reverse[dest].append(a)
   else:read|=ALL;unresolved.add(a)
  reads[a]=read;live[a]=read
 queue=deque(a for a,v in live.items()if v);queued=set(queue)
 while queue:
  a=queue.popleft();queued.discard(a)
  for prev in reverse[a]:
   value=reads[prev]|(live[a]&~kills[prev]);new=live[prev]|value
   if new!=live[prev]:
    live[prev]=new
    if prev not in queued:queue.append(prev);queued.add(prev)
 return live,unresolved
