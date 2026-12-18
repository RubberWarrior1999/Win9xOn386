"""Compose original PageCommit/PageLock with the actual selected provider body."""
from pathlib import Path
import json,hashlib,sys
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210';sys.path.insert(0,str(S/'source'))
from vcache_composition_fixture import Provider
assert json.loads((S/'VMM-pressure-through-VCACHE-controls.json').read_text())['pairs']==14
derivation=json.loads((S/'VMM-PageCommit-deeper-derivation.json').read_text());parent=N/'source/qualify_pagecommit_actual_pagelock.py'
assert hashlib.sha256(parent.read_bytes()).hexdigest()==derivation['parent_SHA256'];program=parent.read_text()
for change in derivation['changes']:
 assert program.count(change['original'])==1;program=program.replace(change['original'],change['replacement'])
assert hashlib.sha256(program.encode()).hexdigest()==derivation['effective_source_SHA256']
changes=[]
def replace(a,b):
 global program
 assert program.count(a)==1,(a,program.count(a));program=program.replace(a,b);changes.append(dict(original=a,replacement=b))
replace('     deep_events=[]',"     deep_events=[];cache=Provider(u,'success' if pressure=='reclaim-success' else 'provider_zero')")
replace("""       value=0x5a1000 if pressure=='reclaim-success' else 0
       deep_events.append(dict(cut='VCache048B:0012',synthetic_return=hex(value)))
       uc.reg_write(UC_X86_REG_EAX,value);uc.reg_write(UC_X86_REG_EIP,at+6)""",
"""       cache.dispatch(uc,at+6)
       deep_events.append(dict(cut='abstract VxD dispatcher',actual_provider='VCACHE048B:0012'))""")
replace('rows.append(dict(deep_events=deep_events','rows.append(dict(cache_state=cache.summary(),deep_events=deep_events')
replace("q=S/'VMM-PageCommit-through-cache-worker-controls.json'","""out.update(
 removed_cut='Original VCache provider1267,15BB fast path and14A8 accounting now execute as well.',
 remaining_cuts=['Actual INT20 dispatcher represented by a synthetic near-call ABI.',
 'Cache selector1577 result synthetic; fallback12D4 fails closed, not executed in this composition.',
 'BF13 bookkeeping remains an ABI stub; initial/frame-in/aperture data explicitly supplied.',
 'Only C22D simple PTE branch; not actual Windows residency, COW, IRQ/NMI or nested recovery.'])
q=S/'VMM-PageCommit-through-VCACHE-controls.json'""")
ns=dict(__file__=__file__,__name__='PageCommit_actual_VCache_composition',S=S,Provider=Provider)
exec(compile(program,'PageCommit-PageLock-through-actual-VCACHE','exec'),ns)
(S/'VMM-PageCommit-VCACHE-derivation.json').open('x').write(json.dumps(dict(parent_derivation=str(S/'VMM-PageCommit-deeper-derivation.json'),
 changes=changes,effective_source_SHA256=hashlib.sha256(program.encode()).hexdigest(),Windows_or_ISO_modified=False),indent=2))
