"""Append the newly qualified local pressure bank AFTER all original priorities."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];sys.path.insert(0,str(S/'source'))
from component_banks import NOW
def load_pressure():
 p=S/'source/generated_pressure_loop_pit_r2.py';r=json.loads((S/'pressure-loop-PIT-preparation-r2.json').read_text())
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r['SHA256']
 qual=json.loads((S/'pressure-loop-PIT-r2-AF-qualification.json').read_text())
 assert qual['functional_workload_passed'] and qual['generated_source_sha256']==r['SHA256'] and qual['slots_completed']==576
 text=p.read_text();needle='  for tick in range(240):';assert text.count(needle)==1
 text=text.replace(needle,needle+'\n   if SESSION_NOW()>=SESSION_CLOSING:break')
 closing=datetime.datetime.fromisoformat(json.loads((S/'SESSION.json').read_text())['closing_window_UTC'])
 ns=dict(__file__=str(p),__name__='prepared_pressure_loop_cost',SESSION_NOW=NOW,SESSION_CLOSING=closing-datetime.timedelta(seconds=120))
 exec(compile(text,'same-pressure-bytes-current-output-and-deadline','exec'),ns);ns['O']=S
 identity=dict(label='pressure_loop',source=str(p),source_SHA256=r['SHA256'],effective_source_SHA256=hashlib.sha256(text.encode()).hexdigest(),
   folder='timing-pressure-loop-r2',profiles_pending=list(ns['PROFILES']),output_root=str(S),
   qualification=str(S/'pressure-loop-PIT-r2-AF-qualification.json'),new_candidate=True,
   scope='Only local same-size loop encoding; not full-worker or Windows timing')
 return ns,identity
parent=S/'source/run_remaining_pit.py';text=parent.read_text()
needle=' banks=[(spec,*load(spec)) for spec in SPECS]';assert text.count(needle)==1
text=text.replace(needle,needle+"\n pressure_ns,pressure_identity=LOAD_PRESSURE_LAST()\n banks.append((('pressure_loop',),pressure_ns,pressure_identity))")
ns=dict(__file__=str(parent),__name__='remaining_PIT_then_new_pressure',LOAD_PRESSURE_LAST=load_pressure)
exec(compile(text,'same-qualified-coordinator-with-one-last-bank','exec'),ns)
from host_vm_observer import Observer
def observe_bank(bank,identity):
 for name in ['run_common','run_native']:
  if name not in bank:continue
  original=bank[name]
  def observed(cpu,*args,_original=original,_folder=identity['folder'],**kwargs):
   with Observer(S/_folder/cpu):return _original(cpu,*args,**kwargs)
  bank[name]=observed
 identity['read_only_host_observer_SHA256']=hashlib.sha256((S/'source/host_vm_observer.py').read_bytes()).hexdigest()
 return bank,identity
original_load=ns['load']
def observed_load(spec):return observe_bank(*original_load(spec))
ns['load']=observed_load
ns['LOAD_PRESSURE_LAST']=lambda:observe_bank(*load_pressure())
if __name__=='__main__':ns['main']()
