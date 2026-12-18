"""One serial coordinator, allowed only after the corrected Me12 cohort closes."""
from pathlib import Path
import sys,json,datetime,time,ctypes,os,msvcrt,traceback,hashlib
from ctypes import wintypes
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210'
sys.path[:0]=[str(S/'source'),str(N/'source'),str(E/'source'),r'C:\Users\user\Downloads\Windows31-RealMode\tools']
from component_banks import load,SPECS,NOW
from resources import require
import vm_guard as guard
closing=datetime.datetime.fromisoformat(json.loads((S/'SESSION.json').read_text())['closing_window_UTC'])
def alive(pid):
 k=ctypes.WinDLL('kernel32',use_last_error=True);k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
 k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
 h=k.OpenProcess(0x1000,False,pid)
 if not h:
  assert ctypes.get_last_error()==87,'Cannot certify process exit';return False
 try:
  code=wintypes.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(code));return code.value==259
 finally:k.CloseHandle(h)
def event(kind,**kw):
 row=dict(UTC=NOW().isoformat(),controller_pid=os.getpid(),kind=kind,**kw)
 (S/'PIT-coordinator-state.json').write_text(json.dumps(row,indent=2))
 with (S/'PIT-coordinator.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
 print(json.dumps(row),flush=True)
def own_exit(case):
 record=json.loads((case/'process.json').read_text());end=time.monotonic()+30
 while alive(record['pid']) and time.monotonic()<end:time.sleep(1)
 assert not alive(record['pid']),('Own ROM VM still active; preserve, never kill or duplicate',record['pid'])
 return record['pid']
def main():
 banks=[(spec,*load(spec)) for spec in SPECS]
 if '--run' not in sys.argv:
  print(json.dumps(dict(inspect_only=True,banks=[i for s,n,i in banks],corrected_Me12_required=True)));return
 # Both the native guest shutdown and the sole previous owner exit are needed.
 prior=json.loads((S/'system-coordinator-state.json').read_text())
 assert prior['kind']=='Me12_protocol_returned' and prior['shutdown'] is True
 assert not alive(prior['controller_pid'])
 case=E/'windows/me-system-12b';assert json.loads((case/'results.json').read_text())['native_shutdown_verified']
 own_exit(case)
 lock=(S/'.session-coordinator.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
 try:
  event('remaining_PIT_started',corrected_Me12_finished=True)
  for spec,ns,identity in banks:
   for cpu in identity['profiles_pending']:
    out=S/identity['folder']/cpu
    if out.exists():event('existing_current_case_preserved',bank=spec[0],cpu=cpu);continue
    if (closing-NOW()).total_seconds()<300:event('closed_for_budget',next_bank=spec[0],cpu=cpu);return
    require('missing-only-PIT-'+cpu,8_000_000)
    owned=None
    while (closing-NOW()).total_seconds()>=300:
     trial=guard.VMGuard();entered=False
     try:
      trial.__enter__();entered=True;guard.assert_host_vm_available();owned=trial;break
     except RuntimeError as ex:
      if entered:trial.__exit__(None,None,None)
      event('shared_slot_pending',bank=spec[0],cpu=cpu,reason=str(ex));time.sleep(45)
    if owned is None:event('closed_waiting_slot');return
    try:
     event('component_start',bank=spec[0],cpu=cpu,identity=identity)
     try:
      if spec[0]=='RF':ns['run_native'](cpu,owned,guard)
      else:ns['run_common'](cpu)
     except Exception as ex:
      event('component_negative_preserved',bank=spec[0],cpu=cpu,error=repr(ex),traceback=traceback.format_exc())
      # Native runner requests ordinary quit in finally; require exit, not
      # global host vacancy, before allowing any subsequent own trial.
      if not (out/'process.json').exists():raise
     pid=own_exit(out)
     event('component_closed',bank=spec[0],cpu=cpu,own_VM_PID=pid,complete=(out/'results.json').exists())
    finally:owned.__exit__(None,None,None)
  event('remaining_PIT_finished')
 finally:lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
if __name__=='__main__':main()
