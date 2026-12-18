"""Sole replacement coordinator after FLAGS exits; wait without touching foreign VMs."""
from pathlib import Path
import sys,json,datetime,time,hashlib,os,msvcrt,ctypes,traceback
from ctypes import wintypes
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from effective_session import get_session
source=N/'source/run_component_pit_campaign_r3_pareto.py'
ns={'__file__':str(source),'__name__':'sole_finite_component_campaign'}
exec(compile(source.read_text(),'same-preflighted-finite-component-campaign','exec'),ns)
if '--run' not in sys.argv:
 ns['main'](False);raise SystemExit(0)
state=json.loads((N/'FLAGS-PIT-queue-state.json').read_text())
assert state['kind']=='queue_finished' and not ns['is_alive'](state['controller_pid'])
k=ctypes.WinDLL('kernel32');k.GetCurrentProcess.restype=wintypes.HANDLE;k.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
closing=datetime.datetime.fromisoformat(get_session()['closing_window_UTC'])
lock=(N/'.component-PIT-coordinator.lock').open('a+b');lock.seek(0,2)
if not lock.tell():lock.write(b' ');lock.flush()
lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
guard=ns['guard'];OriginalGuard=guard.VMGuard

def event(kind,**fields):
 r=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),controller_pid=os.getpid(),kind=kind,**fields)
 (N/'component-PIT-wait-state.json').write_text(json.dumps(r,indent=2))
 with (N/'component-PIT-wait.jsonl').open('a') as f:f.write(json.dumps(r)+'\n')
 print(json.dumps(r),flush=True)

class NoStartBudget(RuntimeError):pass
class QueuedOriginalGuard:
 def __enter__(self):
  while datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(seconds=900)<closing:
   self.owned=OriginalGuard();acquired=False
   try:
    self.owned.__enter__();acquired=True;guard.assert_host_vm_available()
    event('original_guard_acquired');return self.owned
   except RuntimeError as e:
    if acquired:self.owned.__exit__(None,None,None)
    event('shared_slot_pending',reason=str(e))
   time.sleep(45)
  raise NoStartBudget('No new campaign start within the conservative closing budget')
 def __exit__(self,*args):return self.owned.__exit__(*args)

try:
 event('sole_component_queue_started',previous_FLAGS_owner_proven_exited=state['controller_pid'],
  campaign_source_SHA256=hashlib.sha256(source.read_bytes()).hexdigest(),no_Windows_disks_or_ISO=True)
 guard.VMGuard=QueuedOriginalGuard
 try:ns['main'](True)
 except NoStartBudget as e:event('queue_closed_no_start_budget',reason=str(e))
 except Exception as e:
  event('campaign_error_preserved',error=repr(e))
  p=N/('component-PIT-controller-error-'+str(os.getpid())+'.json');p.open('x').write(json.dumps(dict(error=repr(e),traceback=traceback.format_exc(),classification='instrument_or_component_experiment_error_not_Windows_failure'),indent=2));raise
 else:event('queue_finished')
finally:
 lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
