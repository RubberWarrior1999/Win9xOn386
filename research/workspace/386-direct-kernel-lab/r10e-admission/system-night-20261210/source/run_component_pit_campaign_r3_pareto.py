"""Finite serial bare-ROM campaign; no Windows media and no waiting coordinator."""
from pathlib import Path
import sys,json,hashlib,datetime,time,ctypes,os
from ctypes import wintypes
N=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(N/'source'))
sys.path.insert(0,r'C:\Users\user\Downloads\Windows31-RealMode\tools')
from effective_session import get_session
import vm_guard as guard
BANKS=[
 ('Win32Pareto','generated_win32_pareto_pit_r2.py','Win32-Pareto-PIT-preparation-r2.json','SHA256','timing-Win32-Pareto-r2'),
 ('guard','generated_cpu_guard_cost_pit.py','CPU-guard-cost-PIT-preparation.json','generated_source_SHA256','timing-CPU-guard-r1'),
 ('IOS','generated_ios_flags_pit.py','IOS-FLAGS-PIT-preparation.json','source_file_SHA256','timing-IOS-FLAGS-r1'),
 ('NIC','generated_nic4360_pit.py','NIC4360-PIT-preparation.json','generated_source_SHA256','timing-NIC4360-R4-r1')]
NOW=lambda:datetime.datetime.now(datetime.timezone.utc)

def is_alive(pid):
 k=ctypes.WinDLL('kernel32',use_last_error=True)
 k.OpenProcess.argtypes=[wintypes.DWORD,wintypes.BOOL,wintypes.DWORD];k.OpenProcess.restype=wintypes.HANDLE
 k.GetExitCodeProcess.argtypes=[wintypes.HANDLE,ctypes.POINTER(wintypes.DWORD)];k.CloseHandle.argtypes=[wintypes.HANDLE]
 ctypes.set_last_error(0);h=k.OpenProcess(0x1000,False,pid)
 if not h:
  assert ctypes.get_last_error()==87,'Cannot certify previous owner exit'
  return False
 try:
  c=wintypes.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(c));return c.value==259
 finally:k.CloseHandle(h)

def event(kind,**fields):
 row=dict(UTC=NOW().isoformat(),controller_pid=os.getpid(),kind=kind,**fields)
 (N/'component-PIT-campaign-state.json').write_text(json.dumps(row,indent=2))
 with (N/'component-PIT-campaign.jsonl').open('a') as f:f.write(json.dumps(row)+'\n')
 print(json.dumps(row),flush=True)

def prepared_bank(bank,closing):
 label,source,manifest,key,folder=bank;p=N/'source'/source
 cert=json.loads((N/manifest).read_text());raw=p.read_bytes()
 assert hashlib.sha256(raw).hexdigest()==cert[key]
 text=p.read_text();assert f"case=O/'{folder}'/cpu" in text,(label,'wrong output folder')
 needle='  for tick in range(240):'
 assert text.count(needle)==1
 text=text.replace(needle,needle+'\n   if COMPONENT_NOW()>=COMPONENT_CLOSING:break')
 ns={'__file__':str(p),'__name__':'guarded_component_'+label,
     'COMPONENT_NOW':NOW,'COMPONENT_CLOSING':closing-datetime.timedelta(seconds=120)}
 exec(compile(text,'deadline-bounded-'+source,'exec'),ns)
 return ns,dict(label=label,source_SHA256=hashlib.sha256(raw).hexdigest(),folder=folder,
                effective_source_SHA256=hashlib.sha256(text.encode()).hexdigest())

def settle():
 end=time.monotonic()+30
 while True:
  try:guard.assert_host_vm_available();return
  except Exception:
   if time.monotonic()>=end:raise
   time.sleep(1)

def main(run=False):
 closing=datetime.datetime.fromisoformat(get_session()['closing_window_UTC'])
 banks=[(bank,*prepared_bank(bank,closing)) for bank in BANKS]
 if not run:
  print(json.dumps({'inspect_only':True,'banks':[x[2] for x in banks],
   'closing_UTC':closing.isoformat(),'no_VM_or_images_created':True},indent=2));return
 state=json.loads((N/'FLAGS-PIT-queue-state.json').read_text())
 assert state['kind']=='queue_finished','Sole FLAGS coordinator must finish first'
 assert not is_alive(state['controller_pid']),'Previous controller still active'
 assert (closing-NOW()).total_seconds()>=900,'Insufficient finite campaign budget'
 with guard.VMGuard() as owned:
  guard.assert_host_vm_available()
  event('campaign_started',banks=[x[2] for x in banks])
  from run_use32_counter_control import run_control
  control=run_control(owned,guard);event('counter_control_passed',certificate=control)
  for bank,ns,identity in banks:
   for cpu in ns['PROFILES']:
    case=N/identity['folder']/cpu
    if (case/'results.json').exists():
     event('existing_result_preserved',bank=bank[0],cpu=cpu);continue
    if case.exists():
     event('unfinished_case_preserved',bank=bank[0],cpu=cpu);continue
    if (closing-NOW()).total_seconds()<300:
     event('campaign_closed_budget',next_bank=bank[0],next_cpu=cpu);return
    guard.assert_host_vm_available()
    event('component_start',bank=bank[0],cpu=cpu,identity=identity)
    try:
     ns['run_common'](cpu);settle()
    except Exception as e:
     event('component_negative',bank=bank[0],cpu=cpu,error=repr(e))
     # No reset, kill or retry of partial cases. Host must be free to continue.
     settle();continue
    event('component_closed',bank=bank[0],cpu=cpu,complete=(case/'results.json').exists())
  event('campaign_finished')

if __name__=='__main__':main('--run' in sys.argv)
