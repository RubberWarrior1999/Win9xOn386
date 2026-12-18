from core import *
for t in idx:
 if t['name']!='VMM':continue
 r,le=load(t)
 s=t['system'];out=[]
 for o,pc,size in ([(19,0xce0,128),(21,0x101e0,196),(21,0x103f0,320),(21,0x111f0,166),(21,0x15790,170),(18,0x1d40,350),(1,0xb6d0,88),(6,0x1a08,80)] if s=='me' else [(1,0x38a0,96),(13,0x1ac0 if s=='98fe' else 0x1ae8,80),(5,0x580,120),(5,0x78c,240),(5,0x15b0,120),(5,0x6180,164),(1,0x4910,275)]):
  out.append({'o':o,'pc':pc,'hex':le.at(o,pc,size).hex(),'fixes':[[a,le.fixups[o,a]['source_type'],le.target(o,a)] for a in range(pc,pc+size) if (o,a) in le.fixups],'incoming':[f for f in le.records if f['target'] and f['target'][0]==o and pc<=f['target'][1]<pc+size]})
 save(s+'-VMM-windows.json',out)
 print(s,len(out),flush=True)

