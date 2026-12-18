from pathlib import Path
ns={'__file__':str(Path(__file__).with_name('win9x-user-cpl3-tests.py'))};exec(Path(ns['__file__']).read_text().split('controls=[]')[0],ns);globals().update(ns)
profiles=[('386',False,False,0)];edges=[0,1,0x1f,0x20,0x3f,0x7fffffff,0x80000000,0xffffffff]
values=edges+[random.Random(i+386).getrandbits(32)for i in range(64)];result=[]
for op in ['bts','btr','btc']:
 src=lab.asm('mov eax,[ecx];retry:mov edx,eax;'+op+' edx,5;lock cmpxchg [ecx],edx;jne retry;bt eax,5;setc al;movzx eax,al;xor edx,edx;ret',BASE)
 dst=lab.asm('lock '+op+' dword ptr [ecx],5;setc al;movzx eax,al;xor edx,edx;ret',BASE)
 a=CPU(src);b=CPU(dst);count=0
 for old in values:
  for flags in [0x202,0xcd7]:
   for inject in [False,True]:
    x=a.run(BASE,END,old,0,flags,profiles[0],False,inject=inject);y=b.run(BASE,END,old,0,flags,profiles[0],False,inject=inject)
    assert x==y,(op,old,flags,inject,x,y);count+=1
 result.append({'operator':'LOCK '+op.upper(),'returned_value':'old bit 5 transferred from CF into EAX','comparisons':count})
record={'CPL':3,'IOPL':0,'comparisons':sum(r['comparisons']for r in result),'templates':result,'scope':'Synthetic dead-full-result CAS loops with the old bit explicitly returned. Not additional patched Windows sites; other live flags/locals and variable bit indices need separate proofs.'}
(O/'bit-result-tests.json').write_text(json.dumps(record,indent=2));print(json.dumps(record,indent=2))
