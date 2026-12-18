"""Derive the corrected setup cohort, retaining the qualified 16-phase protocol."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210'
s=(S/'source/Me12-session-program.py').read_text();changes=[
 ('from session_prepare import prepare','from prepare_me12_r3 import prepare\nfrom process_context_reader import ProcessContextReader as LinearReader,bind_parent_with_context as bind_parent'),
 ("build=json.loads((N/'guest-system-r2/build.json').read_text())","build=json.loads((S/'guest-system-r3/build.json').read_text())"),
 ("  reboot_initializer_first_index=metadata()['records']","  reboot_initializer_first_index=metadata()['records']\n  reader.drop_context(reboot_initializer_first_index)")]
for a,b in changes:
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
p=S/'source/Me12-R3-session-program.py';p.open('x').write(s);compile(s,str(p),'exec')
coordinator=(S/'source/coordinate_me12_first.py').read_text()
coordinator=coordinator.replace("program=S/'source/Me12-session-program.py'","program=S/'source/Me12-R3-session-program.py'")
coordinator=coordinator.replace("derivation=json.loads((S/'Me12-session-controller-derivation.json').read_text())","derivation=json.loads((S/'Me12-R3-controller-derivation.json').read_text())")
cp=S/'source/coordinate_me12_r3.py';cp.open('x').write(coordinator);compile(coordinator,str(cp),'exec')
meta=dict(parent_program=str(S/'source/Me12-session-program.py'),parent_SHA256=hashlib.sha256((S/'source/Me12-session-program.py').read_bytes()).hexdigest(),
 new_program_SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),changes=[dict(original=a,replacement=b) for a,b in changes],
 prior_Me12_native_shutdown=True,prior_results_preserved=True,prior_failures_not_waived=True,
 material_repeat_reason='Optional applications absent and NT-specific RO exit expectation; add retained app payloads and require stronger fresh fault record',
 no_Windows_module_or_ISO_patch=True,minimum_start_budget_seconds=9000)
(S/'Me12-R3-controller-derivation.json').open('x').write(json.dumps(meta,indent=2))
print(json.dumps(dict(derived=True,program=str(p),SHA256=meta['new_program_SHA256'])))
