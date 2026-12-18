"""Recover an interrupted waiting queue only after proving its owner is gone.
Never touches a foreign process, resets a VM or replays an accepted profile.
"""
from pathlib import Path
import json,ctypes,datetime,sys,hashlib,os
from ctypes import wintypes
N=Path(__file__).resolve().parents[1]
state=json.loads((N/'FLAGS-PIT-queue-state.json').read_text())
assert state['kind']=='shared_slot_pending','Only the interrupted waiting state is recoverable here.'
k=ctypes.windll.kernel32;k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
ctypes.set_last_error(0);h=k.OpenProcess(0x1000,False,state['controller_pid'])
if h:
 try:
  code=wintypes.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(code));assert code.value!=259,'Original coordinator is still alive; do not duplicate.'
 finally:k.CloseHandle(h)
else:
 # GetLastError via kernel32 is required; ctypes.get_last_error needs a DLL
 # opened with use_last_error=True and is not used as false proof of absence.
 error=k.GetLastError();assert error==87,('Owner liveness not certified; do not relaunch',error)
assert not (N/'timing-FLAGS-r1').exists(),'Preserve partial/accepted cases for separate scoped recovery.'
now=datetime.datetime.now(datetime.timezone.utc)
session=json.loads((N/'SESSION.json').read_text());close=datetime.datetime.fromisoformat(session['closing_window_UTC'])
assert now+datetime.timedelta(minutes=20)<close,'Insufficient bounded PIT window.'
source=N/'source/run_flags_pit_queue.py'
record={'UTC':now.isoformat(),'last_owner_state':state,'old_owner_proven_exited':True,
 'new_controller_PID':os.getpid(),'original_controller_source_SHA256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'cause_of_interruption':'unknown; tool session disappeared and heartbeat stopped, not a Windows failure',
 'existing_profile_cases':0,'new_reference_or_ISO_or_Windows_image':False,'native_Windows_run_not_started_because_start_budget_expired':True,
 'same_original_shared_guard_and_private_lock':True,'no_foreign_process_stopped':True}
(N/'FLAGS-PIT-waiting-recovery.json').open('x',encoding='utf-8').write(json.dumps(record,indent=2))
exec(compile(source.read_text(),str(source),'exec'),{'__file__':str(source),'__name__':'recovered_original_pending_queue'})
