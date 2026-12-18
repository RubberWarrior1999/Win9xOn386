"""Sole early Me12 waiter; no secondary VM can precede its reserved protocol."""
from pathlib import Path
import sys,json,datetime,time,os,msvcrt,importlib.util,hashlib,traceback
S=Path(__file__).resolve().parents[1];E=S.parent
sys.path.insert(0,str(E/'source'));from resources import require
session=json.loads((S/'SESSION.json').read_text());closing=datetime.datetime.fromisoformat(session['closing_window_UTC'])
now=lambda:datetime.datetime.now(datetime.timezone.utc)
guardfile=Path(r'C:\Users\user\Downloads\Windows31-RealMode\tools\vm_guard.py')
sp=importlib.util.spec_from_file_location('original_shared_guard_Me12_new_session',guardfile)
guard=importlib.util.module_from_spec(sp);sp.loader.exec_module(guard)
program=S/'source/Me12-R3-session-program.py';derivation=json.loads((S/'Me12-R3-controller-derivation.json').read_text())
assert hashlib.sha256(program.read_bytes()).hexdigest()==derivation['new_program_SHA256']
if '--run' not in sys.argv:
 print(json.dumps(dict(inspect_only=True,priority='Me12 first',earliest_launch_budget_seconds=9000,
  latest_start_UTC=(closing-datetime.timedelta(seconds=9000)).isoformat(),no_VM_or_file_mutations=True)));raise SystemExit(0)
lock=(S/'.session-coordinator.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
def event(kind,**values):
 row=dict(UTC=now().isoformat(),controller_pid=os.getpid(),kind=kind,**values)
 (S/'system-coordinator-state.json').write_text(json.dumps(row,indent=2),encoding='utf-8')
 with (S/'system-coordinator.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(row)+'\n')
 print(json.dumps(row),flush=True)
try:
 event('sole_Me12_priority_waiter_started',secondary_PIT_not_started=True)
 require('new-session-Me12-priority-reservation',400_000_000)
 while now()+datetime.timedelta(seconds=9000)<closing:
  owned=guard.VMGuard();entered=False
  try:
   owned.__enter__();entered=True;guard.assert_host_vm_available()
  except RuntimeError as ex:
   if entered:owned.__exit__(None,None,None)
   event('shared_slot_pending_for_Me12',reason=str(ex),remaining_seconds=(closing-now()).total_seconds())
   time.sleep(45);continue
  try:
   event('Me12_slot_acquired',minimum_budget_preserved=9000)
   ns={'__file__':str(program),'__name__':'Me12_new_authorized_session','HELD_GUARD':owned}
   old_args=sys.argv;sys.argv=[str(program),'--run']
   try:exec(compile(program.read_text(),'qualified-Me12-protocol-new-session-boundary','exec'),ns)
   finally:sys.argv=old_args
   event('Me12_protocol_returned',case=str(ns.get('case','')),shutdown=ns.get('shutdown'),failure=ns.get('failure'),
         private_VM_must_be_inspected_if_not_shutdown=not bool(ns.get('shutdown')))
  except Exception as ex:
   event('Me12_stage_error_preserved',error=repr(ex),traceback=traceback.format_exc(),no_automatic_relaunch=True)
   raise
  finally:owned.__exit__(None,None,None)
  break
 else:event('Me12_start_budget_elapsed',Windows_failure_inferred=False,secondary_analysis_must_continue=True)
finally:
 lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
