"""Bounded, serialized offscreen trials of previously qualified components. No historical run directory writes."""
import datetime as dt, pathlib,sys,os,json,hashlib,msvcrt,time
D=pathlib.Path(__file__).resolve().parent
E=D.parent
S=E/'system-session-20261210-185350'
N=E/'system-night-20261210'
sys.path.insert(0,str(S/'source'))
import run_remaining_pit_with_pressure as driver
from host_vm_observer import Observer
from resources import require
now=driver.NOW
end=dt.datetime.fromisoformat("2026-12-12T23:18:40+00:00")
def event(kind,**kw):
 row=dict(utc=now().isoformat(),event=kind,pid=os.getpid(),**kw)
 with (D/'pit-events.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
 print(kind,kw,flush=True)
def run():
 old=json.loads((S/'system-coordinator-state.json').read_text())
 assert old['kind']=='Me12_protocol_returned' and old['shutdown'] and not driver.ns['alive'](old['controller_pid'])
 case=E/'windows/me-system-12b'
 assert json.loads((case/'results.json').read_text())['native_shutdown_verified']
 driver.ns['own_exit'](case)
 guard=driver.ns['guard']
 specs=driver.ns['SPECS']
 jobs={'pressure':driver.load_pressure()}
 for i in (0,1,2,3,5):
  jobs[specs[i][0]]=driver.ns['original_load'](specs[i]) if 'original_load' in driver.ns else driver.original_load(specs[i])
 for k,(bank,meta) in jobs.items():
  bank['O']=D;bank['SESSION_CLOSING']=end-dt.timedelta(seconds=75)
 if '--run' not in sys.argv:print({k:m['profiles_pending'] for k,(b,m) in jobs.items()});return
 with (D/'pit.lock').open('a+b') as lock:
  lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
  order=[('pressure','386'),('pressure','dx2'),('CompareExchange','am5x86'),('CompareExchange','am5x86_160')]
  order.extend((k,cpu) for cpu in ('386','dx2','dx4','am5x86','am5x86_160') for k in ('IOS','NIC','guard','pressure','decoder') if (k,cpu) not in order)
  for k,cpu in order:
   bank,m=jobs[k]; folder=m['folder'];out=D/folder/cpu
   if cpu not in m['profiles_pending'] or any((root/folder/cpu).exists() for root in (N,S,D)):continue
   if (end-now()).total_seconds()<300:event('time_limit',next_bank=k,cpu=cpu);return
   require('9X-30min-' + k + '-' + cpu,8_000_000,large=True)
   while (end-now()).total_seconds()>=300:
    try:
     slot=guard.VMGuard();slot.__enter__()
     try: guard.assert_host_vm_available()
     except BaseException:slot.__exit__(None,None,None);raise
     break
    except RuntimeError:
     event('shared_slot_waiting',bank=k,cpu=cpu);time.sleep(24)
   else:event('no_budget');return
   try:
    event('start',bank=k,cpu=cpu,folder=folder,source_sha=m['source_SHA256'],effective_sha=m['effective_source_SHA256'])
    try:
     with Observer(out):bank['run_common'](cpu)
    except Exception as exc:
     event('negative',bank=k,cpu=cpu,error=type(exc).__name__)
     if not (out/'process.json').exists():raise
    pid=driver.ns['own_exit'](out)
    event('closed',bank=k,cpu=cpu,vm_pid=pid,valid=(out/'results.json').exists())
   finally:slot.__exit__(None,None,None)
  event('finished')
if __name__=='__main__':run()
