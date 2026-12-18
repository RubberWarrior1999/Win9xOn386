"""Recover only remaining/provisional components, with own-exit and host-idleness separated."""
from pathlib import Path
import sys,json,datetime,time,hashlib,os,msvcrt,traceback
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from effective_session import get_session
parent=N/'source/run_component_pit_campaign_r3_pareto.py';ns={'__file__':str(parent),'__name__':'finite_component_definitions'}
exec(compile(parent.read_text(),'qualified-component-bank-definitions','exec'),ns)
guard=ns['guard'];alive=ns['is_alive'];NOW=ns['NOW'];closing=datetime.datetime.fromisoformat(get_session()['closing_window_UTC'])
assert json.loads((N/'FLAGS-PIT-queue-state.json').read_text())['kind']=='queue_finished'
for pid in [22392,28408,23900]:assert not alive(pid),('Prior own process must have exited',pid)
banks=list(ns['BANKS']);banks[0]=('Win32Pareto','generated_win32_pareto_pit_r3.py','Win32-Pareto-PIT-preparation-r3.json','SHA256','timing-Win32-Pareto-r3')
prepared=[(bank,*ns['prepared_bank'](bank,closing)) for bank in banks]
if '--run' not in sys.argv:
 print(json.dumps({'inspect_only':True,'banks':[x[2] for x in prepared],'own_previous_processes_proven_exited':True}));raise SystemExit(0)
lock=(N/'.component-PIT-coordinator.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
def event(kind,**fields):
 row=dict(UTC=NOW().isoformat(),controller_pid=os.getpid(),kind=kind,**fields)
 (N/'component-PIT-recovery-state.json').write_text(json.dumps(row,indent=2))
 with (N/'component-PIT-recovery.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
 print(json.dumps(row),flush=True)
class NoBudget(RuntimeError):pass
def acquire():
 while (closing-NOW()).total_seconds()>=300:
  owned=guard.VMGuard();entered=False
  try:
   owned.__enter__();entered=True;guard.assert_host_vm_available();return owned
  except RuntimeError as e:
   if entered:owned.__exit__(None,None,None)
   event('shared_slot_pending',reason=str(e));time.sleep(45)
 raise NoBudget('Conservative component launch budget elapsed')
def own_exit(case):
 record=json.loads((case/'process.json').read_text());pid=record['pid']
 assert str(case) in ' '.join(record['args']) and record['exe'].endswith('86Box-win9x-profiler.exe')
 end=time.monotonic()+30
 while alive(pid) and time.monotonic()<end:time.sleep(1)
 assert not alive(pid),('Own VM still alive; preserve, do not launch another',pid)
 return pid
try:
 event('sole_recovery_started',previous_controller_proven_exited=28408,
  counter_control_reuse_only=True,provisional_case_preserved='timing-Win32-Pareto-r2/386')
 for bank,module,identity in prepared:
  for cpu in module['PROFILES']:
   case=N/identity['folder']/cpu
   if (case/'results.json').exists():event('closed_result_preserved',bank=bank[0],cpu=cpu);continue
   if case.exists():event('partial_case_preserved',bank=bank[0],cpu=cpu);continue
   owned=acquire()
   try:
    from run_use32_counter_control import run_control
    control=run_control(owned,guard);assert control['passed']
    event('case_start',bank=bank[0],cpu=cpu,identity=identity)
    try:module['run_common'](cpu)
    except Exception as e:
     event('component_error_preserved',bank=bank[0],cpu=cpu,error=repr(e))
     if (case/'process.json').exists():own_exit(case)
     continue
    pid=own_exit(case);overlap=None
    try:guard.assert_host_vm_available()
    except RuntimeError as e:overlap=str(e)
    qualifier=dict(UTC=NOW().isoformat(),own_PID=pid,own_exit_proven=True,host_inventory_after_own_exit=overlap or 'free',
     no_foreign_VM_touched=True,host_exclusive_run_not_proven_by_end_checks=True,
     interpretation='Functional/model results only; an observed overlap is qualified, not a Windows failure. End checks alone do not prove an exclusive interval.')
    (case/'host-exit-qualification.json').write_text(json.dumps(qualifier,indent=2))
    event('case_closed',bank=bank[0],cpu=cpu,complete=(case/'results.json').exists(),observed_foreign_overlap=overlap)
   finally:owned.__exit__(None,None,None)
 event('queue_finished')
except NoBudget as e:event('queue_closed_budget',reason=str(e))
except Exception as e:
 event('coordinator_error_preserved',error=repr(e))
 p=N/('component-PIT-recovery-error-'+str(os.getpid())+'.json');p.open('x').write(json.dumps(dict(error=repr(e),traceback=traceback.format_exc()),indent=2));raise
finally:
 lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
