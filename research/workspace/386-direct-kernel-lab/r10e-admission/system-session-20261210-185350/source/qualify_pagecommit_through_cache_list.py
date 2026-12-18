"""PageCommit/PageLock through original cache-list selector, not a result stub."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parents[1]
assert json.loads((S/'VMM-pressure-through-cache-list-controls.json').read_text())['pairs']==14
parent=S/'source/qualify_pagecommit_through_vcache.py';text=parent.read_text();changes=[]
for a,b in [
 ('from vcache_composition_fixture import Provider','from vcache_list_fixture import ListProvider as Provider'),
 ("'Cache selector1577 result synthetic; fallback12D4 fails closed, not executed in this composition.'","'Selector1577 executes actual list updates; list initialization synthetic. Fallback12D4 not executed here.'"),
 ("'VMM-PageCommit-through-VCACHE-controls.json'","'VMM-PageCommit-through-cache-list-controls.json'"),
 ("'VMM-PageCommit-VCACHE-derivation.json'","'VMM-PageCommit-cache-list-derivation.json'")]:
 assert text.count(a)==1,(a,text.count(a));text=text.replace(a,b);changes.append(dict(original=a,replacement=b))
exec(compile(text,'PageCommit-through-original-cache-list','exec'),dict(__file__=__file__,__name__='PageCommit_actual_cache_list'))
(S/'VMM-PageCommit-cache-list-wrapper.json').open('x').write(json.dumps(dict(parent=str(parent),parent_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),
 changes=changes,effective_source_SHA256=hashlib.sha256(text.encode()).hexdigest(),Windows_or_ISO_modified=False),indent=2))
