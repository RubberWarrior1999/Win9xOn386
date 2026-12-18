"""One bounded private queue, always under the original shared VM guard.

Never interrupts a foreign VM, never reruns accepted/pending cases, never
launches after the session closeout time. No Windows or ISO disk is attached.
"""
from pathlib import Path
import sys,json,datetime,time,importlib.util,os,hashlib,traceback,ctypes,msvcrt
N=Path(__file__).resolve().parents[1];D=N.parents[2]
session=json.loads((N/'SESSION.json').read_text());closing=datetime.datetime.fromisoformat(session['closing_window_UTC'])
manifest=json.loads((N/'FLAGS-PIT-preparation.json').read_text())
def now():return datetime.datetime.now(datetime.timezone.utc)
def event(kind,**fields):
 r={'UTC':now().isoformat(),'controller_pid':os.getpid(),'kind':kind,**fields}
 with (N/'FLAGS-PIT-queue.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(r)+'\n')
 (N/'FLAGS-PIT-queue-state.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
 print(json.dumps(r),flush=True)
ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)
lock=(N/'.FLAGS-PIT-coordinator.lock').open('a+b');lock.seek(0,2)
if lock.tell()==0:lock.write(b' ');lock.flush()
lock.seek(0)
try:msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
except OSError:raise SystemExit('Existing private FLAGS-PIT coordinator; do not duplicate.')
guard_path=Path(r'C:\Users\user\Downloads\Windows31-RealMode\tools\vm_guard.py')
spec=importlib.util.spec_from_file_location('original_shared_guard',guard_path);guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
source=Path(manifest['generated_source']);assert hashlib.sha256(source.read_bytes()).hexdigest()==manifest['generated_sha256']
spec=importlib.util.spec_from_file_location('private_flags_pit',source);bench=importlib.util.module_from_spec(spec);spec.loader.exec_module(bench)
event('queue_started',profiles=list(bench.PROFILES),no_Windows_disks=True,shared_guard=str(guard_path))
try:
 for cpu in bench.PROFILES:
  case=N/'timing-FLAGS-r1'/cpu
  if case.exists():event('existing_case_not_replayed',cpu=cpu,path=str(case));continue
  while now()<closing-datetime.timedelta(minutes=15):
   acquired=False
   try:
    with guard.VMGuard():
     guard.assert_host_vm_available();acquired=True
     event('profile_starting',cpu=cpu)
     try:bench.run_common(cpu)
     except Exception as exc:
      detail={'UTC':now().isoformat(),'cpu':cpu,'classification':'experiment_or_instrument_error_not_Windows_failure',
              'error':repr(exc),'traceback':traceback.format_exc()}
      (N/f'FLAGS-PIT-{cpu}-ordinary-error.json').write_text(json.dumps(detail,indent=2),encoding='utf-8')
      event('profile_error_preserved',cpu=cpu,error=repr(exc))
     else:event('profile_closed',cpu=cpu,results_present=(case/'results.json').exists())
    break
   except RuntimeError as exc:
    if acquired:raise
    event('shared_slot_pending',cpu=cpu,reason=str(exc))
   time.sleep(45)
  else:
   event('closeout_no_more_launches',next_profile=cpu);break
 event('queue_finished',accepted_profiles=[cpu for cpu in bench.PROFILES if (N/'timing-FLAGS-r1'/cpu/'results.json').exists()])
finally:
 lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
