"""Resume certified preparation only; previous final preflight launched no VM."""
from pathlib import Path
import sys,json,hashlib,os,time,datetime,msvcrt,importlib.util,traceback,types
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210';P=E.parent
sys.path[:0]=[str(S/'source'),str(N/'source'),str(E/'source')]
from session_prepare import exclusive_closed
from resources import require
from vm_support import fat_class
from fat16_integrity import audit
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
now=lambda:datetime.datetime.now(datetime.timezone.utc)
closing=datetime.datetime.fromisoformat(json.loads((S/'SESSION.json').read_text())['closing_window_UTC'])
case=E/'windows/me-system-12b';data=E/'windows/fe-system-data-9b'
assert not (case/'process.json').exists(),'No automatic recovery after a launch or unknown launch state'
def verify_prepared(owned,guard):
 guard.assert_host_vm_available();require('Me12-R3-prepared-only-verification',5_000_000)
 prep=json.loads((case/'preparation.json').read_text());build=json.loads((S/'guest-system-r3/build.json').read_text())
 exclusive_closed(case/'disk.img');exclusive_closed(data/'disk.img')
 assert sha(case/'disk.img')==prep['initial_HDD_SHA256']
 f=fat_class()(case/'disk.img')
 try:
  assert hashlib.sha256(f.read('R10EUX.EXE')).hexdigest()==build['exe_SHA256']
  for name,value in prep['Windows_module_hashes_preserved'].items():assert hashlib.sha256(f.read('WINDOWS/SYSTEM/'+name)).hexdigest()==value
  for name,value in prep['accessory_files'].items():assert hashlib.sha256(f.read(name.upper())).hexdigest()==value['SHA256']
  assert f.read('R10BOOT.ID')!=bytes.fromhex(build['UID'])
 finally:f.close()
 return case,prep
text=(S/'source/Me12-R3-session-program.py').read_text()
old='from prepare_me12_r3 import prepare';assert text.count(old)==1;text=text.replace(old,'prepare=VERIFY_PREPARED_ONLY')
# Avoid marking a VM started before the final no-foreign-VM gate. A genuine
# launch failure still preserves its marker and is never silently retried.
old=" write(case/'run-started.json',started)\n guard.assert_host_vm_available()"
new=" guard.assert_host_vm_available()\n write(case/'run-started.json',started)"
assert text.count(old)==1;text=text.replace(old,new);compile(text,'Me12-prepared-only-boundary','exec')
if '--run' not in sys.argv:print('Prepared-only controller inspected; no disk or VM action.');raise SystemExit(0)
lock=(S/'.session-coordinator.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
spec=importlib.util.spec_from_file_location('original_Me12_prepared_guard',P.parent/'Windows31-RealMode/tools/vm_guard.py');guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
def event(kind,**kw):
 r=dict(UTC=now().isoformat(),controller_pid=os.getpid(),kind=kind,**kw)
 (S/'system-coordinator-state.json').write_text(json.dumps(r,indent=2))
 with (S/'system-coordinator.jsonl').open('a') as f:f.write(json.dumps(r)+'\n')
 print(json.dumps(r),flush=True)
try:
 old=case/'run-started.json';dest=S/'Me12-R3-prelaunch-attempt-not-started.json'
 if old.exists():
  assert not dest.exists() and not (case/'process.json').exists();exclusive_closed(case/'disk.img')
  b=old.read_bytes();old.rename(dest);assert dest.read_bytes()==b
  evidence=dict(UTC=now().isoformat(),prior_controller_exit=1,no_process_record=True,VM_launched=False,
    marker_preserved=str(dest),marker_SHA256=sha(dest),prepared_raw_unchanged=sha(case/'disk.img')==json.loads((case/'preparation.json').read_text())['initial_HDD_SHA256'],
    cause='Foreign86Box10432 appeared between host preflights; launch was blocked before vm.launch',no_native_Windows_failure=True)
  assert evidence['prepared_raw_unchanged'];(S/'Me12-R3-prelaunch-collision.json').open('x').write(json.dumps(evidence,indent=2))
 event('prepared_Me12_R3_waiter_started',no_repeat_preparation=True)
 while now()+datetime.timedelta(seconds=9000)<closing:
  owned=guard.VMGuard();entered=False
  try:
   owned.__enter__();entered=True;guard.assert_host_vm_available()
  except RuntimeError as ex:
   if entered:owned.__exit__(None,None,None)
   event('prepared_shared_slot_pending',reason=str(ex));time.sleep(45);continue
  try:
   event('prepared_Me12_slot_acquired')
   ns=dict(__file__=str(S/'source/Me12-R3-session-program.py'),__name__='Me12_R3_prepared_only',HELD_GUARD=owned,VERIFY_PREPARED_ONLY=verify_prepared)
   args=sys.argv;sys.argv=[__file__,'--run']
   try:exec(compile(text,'Me12-R3-qualified-protocol-prepared-only','exec'),ns)
   finally:sys.argv=args
   event('Me12_protocol_returned',case=str(case),shutdown=ns.get('shutdown'),failure=ns.get('failure'));break
  except RuntimeError as ex:
   if not (case/'process.json').exists() and not (case/'run-started.json').exists() and ('VM host occupied' in str(ex) or 'Foreign VM coordinator' in str(ex)):
    event('prelaunch_slot_changed_no_VM',reason=str(ex));continue
   event('prepared_protocol_error_preserved',error=repr(ex),traceback=traceback.format_exc());raise
  finally:owned.__exit__(None,None,None)
 else:event('prepared_start_budget_elapsed',Windows_failure=False)
finally:lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
