"""Material deeper composition: actual selector1577 and initialized small list."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parents[1]
assert json.loads((S/'VCACHE-list-selector-machine-controls.json').read_text())['passed']==32
parent=S/'source/qualify_pressure_through_vcache.py';text=parent.read_text();changes=[]
for a,b in [
 ('from vcache_composition_fixture import Provider','from vcache_list_fixture import ListProvider as Provider'),
 ("'VCACHE15BB fast route','VCACHE14A8'","'VCACHE15BB fast route','VCACHE14A8','VCACHE1577 actual list pop'"),
 ("'Cache selector1577 response is synthetic'","'Small acyclic cache list, counters and thresholds are fixture-initialized; no real Windows ownership inferred'"),
 ("'source/vcache_composition_fixture.py'","'source/vcache_list_fixture.py'"),
 ("'VMM-pressure-through-VCACHE-controls.json'","'VMM-pressure-through-cache-list-controls.json'")]:
 assert text.count(a)==1,(a,text.count(a));text=text.replace(a,b);changes.append(dict(original=a,replacement=b))
exec(compile(text,'deeper-pressure-with-actual-cache-list','exec'),dict(__file__=__file__,__name__='actual_cache_list_pressure'))
(S/'VMM-pressure-cache-list-derivation.json').open('x').write(json.dumps(dict(parent=str(parent),parent_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),changes=changes,
 effective_source_SHA256=hashlib.sha256(text.encode()).hexdigest(),actual_selector_stub_removed=True,Windows_or_ISO_modified=False),indent=2))
