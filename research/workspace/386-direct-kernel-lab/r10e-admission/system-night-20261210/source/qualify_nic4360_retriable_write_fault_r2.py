"""Explicit restart fixture; retain R1 in-hook RMW write-suppression negative."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
r1=N/'source/qualify_nic4360_retriable_write_fault.py';s=r1.read_text()
cut=s.index('rows=[];rng=');ns={'__file__':str(r1),'__name__':'retry_prefix_only'}
exec(compile(s[:cut],'preserved-r1-harness-construction','exec'),ns)
p=ns['prefix']
a='log=[];count=0;attempt=0;post=False;faults=[]'
b=a+';restart_state=None'
assert p.count(a)==1;p=p.replace(a,b)
a='nonlocal count,attempt,post\n  count+=1'
b='nonlocal count,attempt,post,restart_state\n  restart_state=([uc.reg_read(r) for r in REG],uc.reg_read(UC_X86_REG_EFLAGS),pc)\n  count+=1'
assert p.count(a)==1;p=p.replace(a,b)
a="""  if repair_on_fault:
   assert kind==UC_MEM_WRITE_PROT and address==TARGET and size==4
   assert len(faults)==1
   before=bytes(uc.mem_read(TARGET,4))
   uc.mem_protect(0x210000,4096,UC_PROT_ALL)
   assert bytes(uc.mem_read(TARGET,4))==before
   return True
  return False"""
assert p.count(a)==1;p=p.replace(a,'  return False')
a=""" try:u.emu_start(PC,END,count=512)
 except UcError as ex:error=ex.errno"""
b=""" next_pc=PC
 for retry_number in range(2):
  try:
   u.emu_start(next_pc,END,count=512)
   break
  except UcError as ex:
   if not (repair_on_fault and retry_number==0 and ex.errno==UC_ERR_WRITE_PROT):
    error=ex.errno;break
   assert len(faults)==1 and faults[0]['address']==TARGET and faults[0]['size']==4
   assert restart_state[2]==faults[0]['PC']
   before=bytes(u.mem_read(TARGET,4));u.mem_protect(0x210000,4096,UC_PROT_ALL)
   assert bytes(u.mem_read(TARGET,4))==before
   for reg,val in zip(REG,restart_state[0]):u.reg_write(reg,val)
   u.reg_write(UC_X86_REG_EFLAGS,restart_state[1]);next_pc=restart_state[2]
   u.ctl_remove_cache(0,0xffffffff)
 else:raise AssertionError('Explicit retry failed to complete')"""
assert p.count(a)==1;p=p.replace(a,b)
assert p.count("'faults':faults,'error':error}")==1
p=p.replace("'faults':faults,'error':error}","'faults':faults,'error':error,'explicit_restarts':len(faults) if repair_on_fault else 0}")
parent_ns={'__file__':str(ns['parent']),'__name__':'explicit-restart-NIC-harness'}
exec(compile(p,'NIC-external-restart-with-preinstruction-state','exec'),parent_ns)
tail=s[cut:]
tail=tail.replace('NIC4360-retriable-write-fault-controls.json','NIC4360-retriable-write-fault-controls-r2.json')
tail=tail.replace('Faulting instruction retries through Unicorn permission-repair mechanism; no signal is delivered to guest code.',
                  'Fixture stops on write protection, grants RW outside the hook, restores recorded pre-instruction GPR/FLAGS and explicitly restarts; no actual guest handler is executed.')
tail=tail.replace("p=N/'NIC4360-retriable", "out['R1_in_hook_repair_negative_preserved']='NIC4360-retriable-write-fault-r1-negative.json'\nout['does_not_certify_Unicorn_fault_context_or_Windows_restart']=True\np=N/'NIC4360-retriable")
runtime=dict(ns);runtime['ns']=parent_ns;runtime['__file__']=str(__file__)
exec(compile(tail,'new-RO-retry-inputs-r2','exec'),runtime)
