"""Regression: precise, aligned instruction-restart tests. No page-table modification.
From an invalid-access callback we only observe and stop. Restore the exact
pre-instruction context outside, then replay that instruction with access restored.
"""
from matrix import *
import inspect
s=inspect.getsource(run)
assert s.count('  go(gate,target)')==1
s=s.replace("  if arm:arm(u,b,target,trace)\n  go(gate,target)","  start=arm(u,b,target,trace) if arm else gate\n  go(start,target)")
exec(compile(s,'same composition with temporary REP stop callback','exec'),globals())
def snapshot(u):
 return dict(ip=u.reg_read(EIP),reg=R(u),flags=u.reg_read(EFLAGS),seg=[u.reg_read(r) for r in [UC_X86_REG_CS,UC_X86_REG_SS,UC_X86_REG_DS,UC_X86_REG_ES,UC_X86_REG_FS,UC_X86_REG_GS]],mem=h(b''.join(bytes(u.mem_read(a,b)) for a,b in [(USP-64,96),(KSP-64,96),(F,72),(DATA,4),(THREAD,128)])))
def advance(u,until):
 if u.reg_read(EIP)!=until:
  u.emu_start(u.reg_read(EIP),until,count=160)
 assert u.reg_read(EIP)==until
def interrupt_access(u,addr,write,kind):
 before=snapshot(u);ctx=u.context_save();events=[]
 def invalid(uc,access,ad,size,val,user):
  events.append(dict(access=access,addr=ad,size=size,write_value=val&M if write else None,context=snapshot(uc)))
  return False
 hdl=u.hook_add(U.UC_HOOK_MEM_INVALID,invalid)
 u.mem_protect(addr&~4095,4096,U.UC_PROT_READ if write else U.UC_PROT_NONE)
 try:
  u.emu_start(before['ip'],0,count=1)
 except U.UcError as exc:
  assert exc.errno==(U.UC_ERR_WRITE_PROT if write else U.UC_ERR_READ_PROT),(exc,events)
 else:raise AssertionError(('missed protected access',kind,hex(addr),before,snapshot(u)))
 u.hook_del(hdl);u.mem_protect(addr&~4095,4096,U.UC_PROT_ALL)
 assert len(events)==1 and events[0]['addr']==addr and events[0]['size']==4,(events,addr)
 fault=events[0]['context']
 assert fault==before and snapshot(u)==before,(before,fault,snapshot(u))
 u.context_restore(ctx)
 return dict(kind=kind,attempt=events[0],rolled_back_context_matches=True)
def scenario(b,op,v,d,c,flags,small,variant,kind,index=0):
 outer=[]
 def arm(u,b,target,trace):
  start,dispatcher,*_=b['regs'];rep=dispatcher+0x61
  assert bytes(u.mem_read(rep,2))==bytes.fromhex('f3a5')
  u.emu_start(start,rep,count=120);assert u.reg_read(EIP)==rep
  n=3 if op=='CompareExchange' else 2
  for j in range(index):
   u.emu_start(rep,0,count=1)
  assert u.reg_read(EIP)==rep and u.reg_read(REG[1])==n-index
  dst=KSP-4*n+4*index;src=USP-4*n+4*index
  assert u.reg_read(REG[7])==dst and u.reg_read(REG[6])+(BASE16 if small else 0)==src
  assert list(u.mem_read(dst-index*4,index*4))==list(u.mem_read(src-index*4,index*4))
  outer.append(interrupt_access(u,dst if kind=='arg_dst' else src,kind=='arg_dst',kind))
  return rep
 def stop(u,b,target,trace):
  if kind.startswith('arg'):return outer
  cas=op=='CompareExchange'
  off=(dict(target_read=16,target_write=24,client_write=26,ret_read=29) if cas else dict(target_read=12,target_write=16,client_write=18,ret_read=21))[kind]
  if variant=='compaction' and off>=24:off-=2
  advance(u,target+off)
  addr=dict(target_read=DATA,target_write=DATA,client_write=F+28,ret_read=u.reg_read(ESP))[kind]
  outer.append(interrupt_access(u,addr,kind.endswith('write'),kind));return outer
 z,t=run(b,op,v,d,c,variant,small,flags,stop,arm if kind.startswith('arg') else None)
 assert len(z['events'])==1
 return z
def main():
 rows=[];cases=collections.Counter();moved=0;exact=0;compact=0
 for i in range(3):
  b=bind(i);s=b['system']
  for op in ['Increment','Decrement','ExchangeAdd','CompareExchange']:
   cas=op=='CompareExchange'
   for small,eq in itertools.product([False,True],[True,False] if cas else [True]):
    v,d,f=0x7fffffff,0x86753090,0xed7;c=v if eq else M
    ref,_=run(b,op,v,d,c,'original',small,f);expected(op,v,d,c,f,ref)
    for kind in ['arg_src','arg_dst','target_read','target_write','client_write','ret_read']:
     if kind=='target_write' and cas and not eq:continue
     for j in range((3 if cas else 2) if kind.startswith('arg') else 1):
      for variant in (['original','exact32','compaction'] if cas else ['original']):
       z=scenario(b,op,v,d,c,f,small,variant,kind,j)
       fault=z.pop('events')[0];z['events']=[]
       assert z==ref,(z,ref);ip=fault['attempt']['context']['ip']
       delta=0
       if variant=='original':base=fault
       else:
        delta=ip-base['attempt']['context']['ip']
        if variant=='exact32':assert delta==0;exact+=1
        else:assert delta==(-2 if kind in ['target_write','client_write','ret_read'] else 0);compact+=1
        if delta:moved+=1
        fault['attempt']['context']['ip']-=delta
        assert fault==base
        fault['attempt']['context']['ip']+=delta
       rows.append(dict(system=s,op=op,small=small,equality=eq if cas else None,variant=variant,index=j,pc_delta=delta,fault=fault))
       cases[s,variant]+=1
  print(s,len(rows),flush=True)
 out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),totals={s+' '+v:n for (s,v),n in cases.items()},count=len(rows),exact_equal_pc=exact,compact_pc_moved=moved,compact=compact,scope='Unicorn 32-bit protected-mode aligned RAM. Permission denial for one access, checked unmodified register, flags, segments and memory snapshot, then permission repair in fixture after stopping. No Windows #PF/handler, COW, aliasing or split-access qualification.',rows=rows)
 (O/'restart-controls.json').write_text(json.dumps(out,indent=1),encoding='utf8')
 print(len(rows),exact,moved,compact)
if __name__=='__main__':main()
