"""Model interrupted instruction availability at the return jump. No guest VM."""
from pairs import *
def trial(t,e,s,base):
 u=t.u;a=t.begin(s,0x01020304,0xed7,e['kind']=='link')
 pc=base+e['jump'];pg=base+(e['via']&~4095);stop=base+e['target']
 assert pc&~4095!=pg
 u.emu_start(base+a,pc,count=150);assert u.reg_read(UC_X86_REG_EIP)==pc
 st=flatten(u)
 def observe(uc,current,size,_):
  if current==stop:uc.emu_stop()
 handle=u.hook_add(U.UC_HOOK_CODE,observe)
 u.ctl_remove_cache(pg,pg+4096)
 u.mem_protect(pg,4096,U.UC_PROT_READ)
 try:
  # Execute a single branch or the two linked branches and sample fetch
  # availability; until+0 can suppress a fault exactly at the stop in Unicorn.
  u.emu_start(pc,0x6fffffff,count=10)
 except U.UcError:
  assert len(t.fault)==1 and t.fault[0][1]==U.UC_MEM_FETCH_PROT
 finally:
  u.hook_del(handle)
  u.mem_protect(pg,4096,U.UC_PROT_READ|U.UC_PROT_EXEC)
 if t.fault:
  assert st[:-1]==t.fault[0][-1][:-1]
  u.emu_start(base+t.fault[0][0],stop,count=10)
 assert flatten(u)==(*st[:-1],stop)
 return {'old_pc':hex(e['jump']),'via':hex(e['via']),'target':hex(e['target']),'fault':[(hex(z[0]),hex(z[2]-base)) for z in t.fault],'state':st}
if __name__=='__main__':
 out=[]
 for r,p,p2 in models():
  b=0x11230000
  left,right=[Run(r,t,b,'386') for t in (p,p2)]
  for e in r['edits']:
   s=next(w for w in r['sites'] if (w['entry']==e['site'] if e['kind']=='tail' else w['chain'] and w['chain']['start']==e['site']))
   l,h=trial(left,e,s,b),trial(right,e,s,b)
   assert l.pop('state')==h.pop('state')
   assert l['fault'] and l['fault'][0][0]==hex(e['via'])
   assert bool(h['fault']) == e['page_aligned_image_same_via_target_page']
   assert not h['fault'] or h['fault'][0][0]==hex(e['target'])
   out.append(dict(os=r['os'],kind=e['kind'],source=hex(e['site']),original=l,proposed=h,same_page=e['page_aligned_image_same_via_target_page']))
  print(r['os'],[(w['kind'],w['same_page'],w['proposed']['fault']) for w in out if w['os']==r['os']],flush=True)
  (O/'fetch-r2.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
