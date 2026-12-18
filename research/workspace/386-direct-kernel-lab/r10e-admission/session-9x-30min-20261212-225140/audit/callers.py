from services import *
for t in idx:
 if t['name']!='VMM':continue
 r,le=load(t);s=t['system']
 svc=[(o,m.start()) for o,b in le.buffers.items() if le.objects[o-1]['flags']&4 for m in re.finditer(re.escape(bytes.fromhex("cd20b5010100")),b)]
 print(s,svc,flush=True)
 blocks=[extract(le,o,p-36,48) for o,p in svc]
 o,pc=(1,0xbe32) if s=='me' else (1,0x3ef0)
 first=extract(le,o,pc,120)
 other=extract(le,1,{'98fe':0x8d20,'98se':0x8d50,'me':0x10520}[s],180)
 save(s+'-callers.json',{'pre':blocks,'before_call':first,'other':other})

