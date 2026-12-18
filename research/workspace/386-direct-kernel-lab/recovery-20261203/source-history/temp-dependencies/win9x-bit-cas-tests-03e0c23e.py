from pathlib import Path
import json,random
source=Path(__file__).with_name('win9x-user-cpl3-tests.py');ns={'__file__':str(source)};exec(source.read_text().split('controls=[]')[0],ns);globals().update(ns)
O=P/'bit-cas-review';profile=('386',False,False,0);results=[]
for operation in ['bts','btr','btc']:
 for bit in range(32):
  mask=1<<bit;values=[0,mask,0xffffffff^mask,0xffffffff]+[random.Random(386+bit*16+i).getrandbits(32)for i in range(12)]
  src=lab.asm('mov eax,[ecx];retry:mov edx,eax;'+operation+' edx,'+str(bit)+';lock cmpxchg [ecx],edx;jne retry;bt eax,'+str(bit)+';setc al;movzx eax,al;xor edx,edx;ret',BASE)
  dst=lab.asm('lock '+operation+' dword ptr [ecx],'+str(bit)+';setc al;movzx eax,al;xor edx,edx;ret',BASE);a=CPU(src);b=CPU(dst);count=0
  for old in values:
   for flags in [0x202,0xcd7]:
    for align in range(4):
     for interference in [False,True]:
      x=a.run(BASE,END,old,0,flags,profile,False,align=align,inject=interference);y=b.run(BASE,END,old,0,flags,profile,False,align=align,inject=interference)
      assert x==y,(operation,bit,old,flags,align,interference,x,y);count+=1
  results.append({'operation':'LOCK '+operation.upper(),'bit':bit,'comparisons':count,'return':'old bit in EAX via CF; other full-value results dead'})
 print(operation,'bits 0..31 passed',flush=True)
record={'CPL':3,'IOPL':0,'synthetic_comparisons':sum(r['comparisons']for r in results),'templates':results,'new_Windows_patch_sites':0,'scope':'Pure retry, single-bit transform, stable target, old bit is the only returned information. Incoming IF/DF/arithmetic flags, alignments and pre-atomic memory interference covered. Other live flags/values, guards, multiple changed bits, MMIO or variable indices need separate proof; no full Windows guest is emulated.'}
(O/'single-bit-tests.json').write_text(json.dumps(record,indent=2));print('comparisons',record['synthetic_comparisons'],flush=True)
