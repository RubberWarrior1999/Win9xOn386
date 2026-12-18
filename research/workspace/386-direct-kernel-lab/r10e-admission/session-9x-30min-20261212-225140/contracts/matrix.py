"""No VM required. Verify VMM protected-mode gateway compositions and local VWIN32 experiments."""
from compose_return import *
import itertools,collections,platform
M=(1<<32)-1
def arithmetic(a,b,sub=False):
 x=(a-b if sub else a+b)&M
 cf=a<b if sub else x<a
 of=((a^b) if sub else ~(a^b))&(a^x)&(1<<31)
 return (int(cf)|((not ((x&255).bit_count()&1))<<2)|((a^b^x)&16)|((x==0)<<6)|((x>>31)<<7)|(int(bool(of))<<11))
def expected(op,v,d,c,f,z):
 if op=='Exchange':assert z['mem']==d and z['ret']==v and z['flags']==f and z['worker'] is None;return
 n={'Increment':1,'Decrement':M,'ExchangeAdd':d,'CompareExchange':c}[op]
 cas=op=='CompareExchange';out=(d if v==c else v) if cas else (v+n)&M
 assert z['ret']==(out if op in ('Increment','Decrement') else v) and z['mem']==out
 assert z['worker_flags']==(0x202|arithmetic(v,n,cas)),(op,z,hex(arithmetic(v,n,cas)))
 assert z['flags']==((f&~0x8d5)|0x3000|arithmetic(v,0)),(op,z,hex(arithmetic(v,0)))
def main():
 rows=[];alts=0
 for i in range(3):
  b=bind(i);s=b['system'];count=collections.Counter();samples=[]
  vset=[0,1,0x7fffffff,0x80000000,M,0x1234ff]
  for op in ['Increment','Decrement','ExchangeAdd','CompareExchange','Exchange']:
   for small,f,v,eq in itertools.product([False] if op=='Exchange' else [False,True],[0x202,0xed7],vset,[True,False] if op=='CompareExchange' else [True]):
    d=v^0x8f012345;c=v if eq else v^0x80000001
    z,t=run(b,op,v,d,c,small=small,flags=f)
    expected(op,v,d,c,f,z)
    assert z['GPR'][1:3]==[DATA,reg0[2]]
    count[op]+=1
    if op=='CompareExchange':
     for alt in ['exact32','compaction']:
      q,u=run(b,op,v,d,c,variant=alt,small=small,flags=f)
      assert q==z and len(t)-len(u)==int(eq),(q,z)
      count[alt]+=1;alts+=1
    if f==0xed7 and v==0x7fffffff:
     samples.append(dict(op=op,ss_B=(not small),eq=eq if op=='CompareExchange' else None,observed=z,trace=[hex(a) for a in t]))
  rows.append(dict(system=s,SHA256_K32_VMM_VWIN32=b['sha'],addresses=[hex(a) for a in b['regs']],workers={hex(k):hex(v-W32) for k,v in b['targets'].items()},counts=count,samples=samples))
  print(s,count,flush=True)
 out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),versions=[platform.python_version(),U.__version__,pefile.__version__],systems=rows,executions=sum(sum(r['counts'].values()) for r in rows),paired_approvals_local=alts,scope='Software fixture, USE32 code with B0/B1 stack. Actual instruction stream incl. STI, LAR, copies, dispatcher, worker, fast epilogue, IRETD and client RET. PM callback transition and environment modeled. No real Windows, release, timing or atomicity claim.')
 (O/'composition-controls.json').write_text(json.dumps(out,indent=1),encoding='utf8')
 print(out['executions'],alts)
if __name__=='__main__':main()
