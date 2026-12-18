from init_compact import *
from collections import Counter
def init_model(r,pe,base,profile,inject=None):
 t=Run(r,pe,base,profile,False);u=t.u
 # Synthetic RAM bus only. PE section flags, source and loader never touched.
 patches={s['entry'] for s in r['sites']}
 pages={a&~4095 for a in patches}
 for page in pages:u.mem_protect(base+page,4096,U.UC_PROT_ALL)
 if inject:
  kind,a=inject
  if kind=='ro':u.mem_protect(base+a,4096,U.UC_PROT_READ|U.UC_PROT_EXEC)
  if kind=='spoiled':u.mem_write(base+a+4,b'\x83')
  if kind=='interleave':
   def interfere(uc,what,at,n,v,_):
    if at==base+a and n==4:uc.mem_write(base+a+4,b'\x83')
   u.hook_add(U.UC_HOOK_MEM_WRITE,interfere)
 initial=(0x10234567,0x76543210,0xabcdef,0x12233344,0x12345678,0xabc,BP,SP,0xed7)
 restore(u,initial)
 stop=base+r['old_init']
 try:u.emu_start(base+r['init'],stop,count=2048)
 except U.UcError:
  if not inject or inject[0]!='ro' or len(t.fault)!=1:raise
  pc,op,addr,n,ctx=t.fault[0]
  assert op==U.UC_MEM_WRITE_PROT and n==4 and addr-base in patches
  # Restart a single failed write in artificial RAM, outside the failed hook.
  u.mem_protect(base+inject[1],4096,U.UC_PROT_ALL)
  restore(u,ctx)
  u.emu_start(base+pc,stop,count=2048)
 assert flatten(u)==(*initial,stop)
 v={a:bytes(u.mem_read(base+a,5)) for a in patches}
 return dict(reg=flatten(u),log=t.log,access=t.access,slots=v,stack=bytes(u.mem_read(SP-128,128)),fault=t.fault)
def compare(r,a,b,m):
 row=dict(os=r['os'],style=m['style'],normal=0,cpu={},ro_restart=[],negative=[])
 for base in (0x1000000,0x11230000):
  for profile in cpu:
   u,v=[init_model(r,p,base,profile) for p in [a,b]]
   assert all(u[k]==v[k] for k in ['reg','slots','stack','fault'])
   for s in r['sites']:assert v['slots'][s['entry']]==(bytes.fromhex(s['new_entry']) if profile=='386' else jmp(s['entry'],s['guard']))
   if profile=='386':
    omit={int(z['high']['rva'],16) for z in m['checks'] if z['omitted']}
    expected=[q for q in u['access'] if q[0] not in omit]
    assert [q[1:] for q in expected]==[q[1:] for q in v['access']]
    if m['style']=='stable':assert expected==v['access']
    assert len(u['log'])==m['old_insns'] and len(v['log'])==m['new_insns']
   else:assert u==v
   row['normal']+=1;row['cpu'][profile]=[len(u['log']),len(v['log'])]
  for page in sorted({s['entry']&~4095 for s in r['sites']}):
   u,v=[init_model(r,p,base,'386',('ro',page)) for p in [a,b]]
   assert u['slots']==v['slots'] and u['reg']==v['reg'] and len(u['fault'])==len(v['fault'])==1
   l,h=u['fault'][0],v['fault'][0]
   assert l[1:4]==h[1:4] and l[-1][:-1]==h[-1][:-1]
   if m['style']=='stable':assert l==h
   row['ro_restart'].append(dict(base=hex(base),page=hex(page),original_pc=hex(l[0]),new_pc=hex(h[0]),same=l==h))
  for kind in ['spoiled','interleave']:
   addr=next(int(z['entry'],16) for z in m['checks'] if z['omitted'])
   u,v=[init_model(r,p,base,'386',(kind,addr)) for p in [a,b]]
   assert u['slots'][addr]!=v['slots'][addr]
   row['negative'].append(dict(base=hex(base),kind=kind,address=hex(addr),old=u['slots'][addr].hex(),new=v['slots'][addr].hex()))
 return row
if __name__=='__main__':
 out=[]
 for r,a,b,m in cases():
  q=compare(r,a,b,m);out.append(q)
  print(q['os'],q['style'],q['normal'],q['cpu'],len(q['ro_restart']),sum(not z['same'] for z in q['ro_restart']),len(q['negative']),flush=True)
  (O/'init-controls.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
