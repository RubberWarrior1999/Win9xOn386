"""Read-only historical bank derivations; output only into this live session."""
from pathlib import Path
import json,hashlib,datetime
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210'
SPECS=[
 ('CompareExchange','generated_win32_pareto_pit_r3.py','Win32-Pareto-PIT-preparation-r3.json','SHA256','timing-Win32-Pareto-r3',['am5x86','am5x86_160']),
 ('guard','generated_cpu_guard_cost_pit.py','CPU-guard-cost-PIT-preparation.json','generated_source_SHA256','timing-CPU-guard-r1',None),
 ('IOS','generated_ios_flags_pit.py','IOS-FLAGS-PIT-preparation.json','source_file_SHA256','timing-IOS-FLAGS-r1',None),
 ('NIC','generated_nic4360_pit.py','NIC4360-PIT-preparation.json','generated_source_SHA256','timing-NIC4360-R4-r1',None),
 ('RF','rf_retirement_rom_r3.py','RF-retirement-ROM-preparation-r3.json','source_SHA256','RF-retirement-ROM-r1',None),
 ('decoder','generated_decoder_cost_pit.py','decoder-cost-PIT-preparation.json','SHA256','timing-decoder-cost-r1',None)]
NOW=lambda:datetime.datetime.now(datetime.timezone.utc)
def load(spec):
 label,filename,manifest,key,folder,profiles=spec;p=N/'source'/filename
 raw=p.read_bytes();source=p.read_text();meta=json.loads((N/manifest).read_text())
 assert hashlib.sha256(raw).hexdigest()==meta[key]
 closing=datetime.datetime.fromisoformat(json.loads((S/'SESSION.json').read_text())['closing_window_UTC'])
 needle='  for tick in range(80):' if label=='RF' else '  for tick in range(240):';assert source.count(needle)==1
 source=source.replace(needle,needle+'\n   if SESSION_NOW()>=SESSION_CLOSING:break')
 ns=dict(__name__='current_session_prepared_'+label,__file__=str(p),SESSION_NOW=NOW,SESSION_CLOSING=closing-datetime.timedelta(seconds=120))
 exec(compile(source,'same-bytes-current-output-'+filename,'exec'),ns)
 # Function globals resolve O at call time. P/R, ROM loader, code bytes,
 # ISA models and all statistical samples remain unchanged.
 ns['O']=S
 if label=='RF':ns['N']=S
 wanted=list(profiles or ns['PROFILES'])
 missing=[];preserved=[]
 for cpu in wanted:
  prior=N/folder/cpu
  if (prior/'results.json').exists():preserved.append(cpu)
  elif prior.exists():
   # Any partial historical trial remains immutable. A new run would need
   # a material diagnosis, not silent replay of the failed one.
   preserved.append(cpu+' (partial historical case: not automatically retried)')
  else:missing.append(cpu)
 identity=dict(label=label,source=str(p),source_SHA256=hashlib.sha256(raw).hexdigest(),
   effective_source_SHA256=hashlib.sha256(source.encode()).hexdigest(),folder=folder,
   profiles_pending=missing,profiles_preserved=preserved,output_root=str(S),
   deadline_UTC=ns['SESSION_CLOSING'].isoformat(),only_changes='Output global O and outer host deadline; timed and control bytes unchanged')
 return ns,identity
if __name__=='__main__':
 identities=[load(s)[1] for s in SPECS]
 p=S/'PIT-new-session-readonly-preparation.json';p.open('x').write(json.dumps(dict(banks=identities,no_VM_or_images_created=True),indent=2))
 print(json.dumps(identities))
