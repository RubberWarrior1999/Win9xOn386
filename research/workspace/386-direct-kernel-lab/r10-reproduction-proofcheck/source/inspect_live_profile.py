from vm_support import O,vm_module,memory
import json,struct,sys
v=vm_module()
for s in sys.argv[1:] or ['98fe','me']:
 try:
  c=v.Client(O/'windows-profiles'/(s+'-386-baseline'))
  r=c.command('regs');print(s,{k:x for k,x in r.items()if 'dt' in k or k in ['cs','cr3','eip','cs_base']},flush=True)
  print('stats',c.command('w9p stats'),flush=True)
  for n in ['gdtr','ldtr']:
   try:
    raw=memory(c,r[n+'_base'],min(65536,r[n+'_limit']+1));codes=[]
    for a in range(8,len(raw)-7,8):
     b=raw[a:a+8];ac=b[5];fl=b[6];base=int.from_bytes(b[2:4],'little')|(b[4]<<16)|(b[7]<<24)
     if ac&0x98==0x98 and not fl&0x40:codes.append((hex(a|7),hex(base),hex(int.from_bytes(b[:2],'little')|((fl&15)<<16))))
    print(n,len(raw),'USE16 codes',codes[:20], 'total',len(codes),flush=True)
   except Exception as e:print(n,type(e).__name__,str(e)[:160],flush=True)
  c.command('screenshot '+str(O/'windows-profiles'/(s+'-386-baseline')/'live.png'));c.close()
 except Exception as e:print(s,type(e).__name__,str(e),flush=True)
