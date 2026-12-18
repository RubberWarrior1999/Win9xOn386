"""Recover the genuinely interrupted waiting job under the authorized extension."""
from pathlib import Path
import sys,json,datetime,ctypes,hashlib,os
from ctypes import wintypes
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from effective_session import get_session
state=json.loads((N/'FLAGS-PIT-queue-state.json').read_text());assert state['kind']=='shared_slot_pending'
k=ctypes.WinDLL('kernel32',use_last_error=True)
k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
ctypes.set_last_error(0);handle=k.OpenProcess(0x1000,False,state['controller_pid']);error=ctypes.get_last_error()
if handle:
 try:
  code=wintypes.DWORD();assert k.GetExitCodeProcess(handle,ctypes.byref(code));assert code.value!=259,'Old owner still active; do not duplicate'
 finally:k.CloseHandle(handle)
else:assert error==87,('Liveness unavailable rather than certified exit',error)
assert not(N/'timing-FLAGS-r1').exists(),'Partial/accepted cases need separate scoped recovery'
session=get_session();closing=datetime.datetime.fromisoformat(session['closing_window_UTC'])
assert datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(minutes=20)<closing
source=N/'source/run_flags_pit_queue.py';text=source.read_text()
needle="session=json.loads((N/'SESSION.json').read_text());closing=datetime.datetime.fromisoformat(session['closing_window_UTC'])"
assert text.count(needle)==1
text=text.replace(needle,"from effective_session import get_session\nsession=get_session();closing=datetime.datetime.fromisoformat(session['closing_window_UTC'])")
record={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'last_owner_state':state,'old_owner_proven_exited':True,
 'new_controller_PID':os.getpid(),'original_source_SHA256':hashlib.sha256(source.read_bytes()).hexdigest(),
 'effective_in_memory_source_SHA256':hashlib.sha256(text.encode()).hexdigest(),'effective_session':session,
 'runtime_dependencies_manifest_SHA256':hashlib.sha256((N/'host-runtime-dependencies.json').read_bytes()).hexdigest(),
 'same_original_guard_and_private_lock':True,'no_foreign_process_stopped':True,'accepted_profiles_repeated':0,
 'interruption_cause_unknown_not_Windows_failure':True}
(N/'FLAGS-PIT-waiting-recovery-ext1.json').open('x',encoding='utf-8').write(json.dumps(record,indent=2))
exec(compile(text,'same-PIT-controller-authorized-deadline-extension','exec'),{'__file__':str(source),'__name__':'recovered_extended_PIT_queue'})
