"""Re-use the new deeper fixture with one material code change, not old campaigns."""
from pathlib import Path
import json,hashlib,datetime
S=Path(__file__).resolve().parents[1];parent=S/'source/qualify_pressure_worker_deeper.py';s=parent.read_text()
prefix=s[:s.index('scenarios=')];body=s[s.index('scenarios='):s.index('out=dict(')]
needle='rows.append(dict(scenario=scenario,count=count' # do not rely on guessed source spelling
old='rows.append(dict(scenario=scenario,request_count=count';assert body.count(old)==1
new='rows.append(dict(final_GPR_FLAGS={str(k):u.reg_read(k) for k in [UC_X86_REG_EAX,UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EBP,UC_X86_REG_ESP,UC_X86_REG_EFLAGS]},code_hook_events=len(trace),scenario=scenario,request_count=count'
body=body.replace(old,new);variants=[]
for changed in [False,True]:
 ns=dict(__file__=str(parent),__name__='new_pressure_loop_fixture');exec(compile(prefix,'same-deeper-fixture-declarations','exec'),ns)
 at=0xe363;oldbytes=bytes.fromhex('8bc74f85c0742f');newbytes=bytes.fromhex('85ff8d7fff742f');assert bytes(ns['code'][at:at+7])==oldbytes
 if changed:ns['code'][at:at+7]=newbytes
 exec(compile(body,'same-deeper-fixture-with-one-loop-change','exec'),ns);variants.append(ns['rows'])
assert len(variants[0])==len(variants[1])==14
comparisons=[]
for a,b in zip(*variants):
 delta=a['code_hook_events']-b['code_hook_events'];assert delta>=1
 aa={k:v for k,v in a.items() if k!='code_hook_events'};bb={k:v for k,v in b.items() if k!='code_hook_events'};assert aa==bb,(a,b)
 comparisons.append(dict(scenario=a['scenario'],request_count=a['request_count'],all_final_GPR_FLAGS_memory_and_cut_events_equal=True,
                         common_fixture_instruction_entries_removed=delta,not_native_cycle_measurement=True))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),parent_fixture_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),
 executed_pairs=len(comparisons),comparisons=comparisons,controls=variants,admitted=False,
 scope='Concrete states in the14new deeper pressure scenarios; all their synthetic cuts remain explicit',Windows_or_ISO_modified=False)
(S/'VMM-pressure-loop-machine-controls.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(pairs=14,all_equal=True,admitted=False)))
