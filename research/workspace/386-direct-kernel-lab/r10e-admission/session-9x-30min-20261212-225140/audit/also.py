from services import *
for t in idx:
 if t['name']!='VMM':continue
 r,le=load(t);s=t['system']
 o,begin,end=(21,0x10203,0x1027a) if s=='me' else (5,0x595,0x60c)
 window=extract(le,o,begin,end-begin)
 print(s,window['hex'],window['fixes'],flush=True)
 cpu=(19,0x50) if s=='me' else (7,0x148)
 table=r['DDB']['service_table']
 cfg=[]
 for f in le.records:
  if f['target'] in [cpu,(19,0xd23)]:
   ob,pc=f['source'];cfg.append([ob,pc,le.buffers[ob][max(0,pc-8):pc+8].hex(),f['target']])
 evidence={'startup':window,'cpu_literals':cfg,'1b5':le.fixups[table[0],table[1]+0x1b5*4]}
 if s=='me':evidence['jump']=extract(le,19,0xe58,16*4)
 elif s=='98fe':evidence['jump']=extract(le,1,0x4a32,7*4)
 save(s+'-also.json',evidence)

