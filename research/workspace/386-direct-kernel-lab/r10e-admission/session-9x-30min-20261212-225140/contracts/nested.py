"""Nested worker countermodel over the same memory. No OS writer reachability claim."""
from restart import *
NFRAME=0x541800;NSTACK=0x531800;EXIT=0x8000c0
def oracle(op,x,d,c):
 if op=='CompareExchange':return (d if x==c else x),x
 n={'Increment':1,'Decrement':M,'ExchangeAdd':d}[op]
 y=(x+n)&M;return y,x if op=='ExchangeAdd' else y
def serial(x,A,B):
 y,r1=oracle(A[0],x,*A[1:]);z,r2=oracle(B[0],y,*B[1:])
 y2,r3=oracle(B[0],x,*B[1:]);z2,r4=oracle(A[0],y2,*A[1:])
 return [(z,r1,r2),(z2,r4,r3)]
def nested(u,b,B):
 ctx=u.context_save();snap=snapshot(u)
 assert snap['flags']&0x600==0x200
 value=rd(u,DATA);op,d,c=B
 ordinal={'Increment':89,'CompareExchange':90,'ExchangeAdd':91}[op]
 args=[DATA,1 if op=='Increment' else d]+([c] if ordinal==90 else [])
 W(u,NSTACK,EXIT,NFRAME,VM,*args);u.mem_write(NFRAME,bytes([0xa5])*72)
 u.reg_write(ESP,NSTACK);u.emu_start(b['targets'][ordinal],EXIT,count=32)
 assert u.reg_read(EIP)==EXIT and u.reg_read(ESP)==NSTACK+4*(3+len(args))
 child_result=rd(u,NFRAME+28);child_mem=rd(u,DATA)
 assert (child_mem,child_result)==oracle(op,value,d,c)
 assert bytes(u.mem_read(NFRAME,28))+bytes(u.mem_read(NFRAME+32,40))==bytes([0xa5])*68
 u.context_restore(ctx)
 new=snapshot(u);snap.pop('mem');new.pop('mem');assert snap==new
 return dict(before=value,after=child_mem,returned=child_result,IF=1,DF=0)
def exercise(b,x,A,B,small,variant,cut):
 op,d,c=A;cas=op=='CompareExchange';writes=not cas or x==c
 def stop(u,b,target,trace):
  load,store,client,ret=(16,24,26,29) if cas else (12,16,18,21)
  if cas and variant=='compaction':store-=2;client-=2;ret-=2
  offset=dict(before=load,after_load=load+(4 if variant=='exact32' else 2),before_store=store,after_decision=client,after_client=ret,fault_store=store,fault_client=client)[cut]
  assert writes or cut not in ['before_store','fault_store']
  advance(u,target+offset)
  if cut.startswith('fault'):
   interrupt_access(u,DATA if cut=='fault_store' else F+28,True,cut)
   assert u.reg_read(EIP)==target+offset
  event=nested(u,b,B)
  return [event]
 z,t=run(b,op,x,d,c,variant,small,0xed7,stop)
 result=(z['mem'],z['ret'],z['events'][0]['returned'])
 valid=serial(x,A,B)
 return dict(observed=result,serial_choices=valid,serializable=result in valid,context=z)
def main():
 rows=[];counts=collections.Counter();non=collections.Counter()
 for i in range(3):
  b=bind(i);s=b['system'];x=10
  for A in [('Increment',1,0),('Decrement',M,0),('ExchangeAdd',3,0),('CompareExchange',20,x),('CompareExchange',20,12)]:
   cas=A[0]=='CompareExchange';writes=not cas or A[2]==x
   for B in [('Increment',1,0),('CompareExchange',99,x),('ExchangeAdd',2,0)]:
    for small in [False,True]:
     for cut in ['before','after_load','before_store','fault_store','after_decision','fault_client','after_client']:
      if not writes and cut in ['before_store','fault_store']:continue
      for variant in (['original','compaction','exact32'] if cas else ['original']):
       r=exercise(b,x,A,B,small,variant,cut)
       if variant=='original':baseline=r
       else:assert r==baseline
       must_serial=not writes or cut not in ['after_load','before_store','fault_store']
       assert r['serializable']==must_serial,(A,B,cut,r)
       counts[s,variant]+=1
       if not r['serializable']:non[s,variant]+=1
       rows.append(dict(system=s,outer=A,inner=B,SS_B=not small,variant=variant,cut=cut,**r))
  print(s,len(rows),flush=True)
 out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),executions=len(rows),counts={s+' '+v:n for (s,v),n in counts.items()},non_serializable={s+' '+v:n for (s,v),n in non.items()},scope='Conditional interference. Inject a stock VWIN32 worker or matching local candidate on a disjoint private stack, same target and separate Client_EAX frame; save/restore all parent registers. No claim this nested call, IRQ, NMI, or scheduled writer can occur on actual Win9x.',rows=rows)
 (O/'nested-controls.json').write_text(json.dumps(out,indent=1),encoding='utf8')
 print(len(rows),counts,non)
if __name__=='__main__':main()
