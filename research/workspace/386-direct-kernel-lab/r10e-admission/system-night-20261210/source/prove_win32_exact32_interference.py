"""Exact32 event-cut bisimulation with arbitrary common data-memory writers.
No register/flag/code mutation by the environment; no atomicity upgrade.
"""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
w=(N/'source/prove_win32_compare_exact32.py').read_text();prefix=w[:w.index("exec(compile(s,'exact32-load-encoding-and-redundant-MOV-removal'")]
ns={'__file__':str(__file__),'__name__':'prepare_exact32_proof_only'};exec(compile(prefix,'prepare-exact32-SSA-source','exec'),ns);s=ns['s']
needle=" s['events'].append({'pc':i.address"
assert s.count(needle)==1
s=s.replace(needle," s['m']=Z.Array('environment_before_access_'+str(len(s['events'])),Z.BitVecSort(32),Z.BitVecSort(8))\n"+needle)
s=s.replace('Win32-exact32-','Win32-exact32-interference-').replace('Win32-compare-exact32-local-proof.json','Win32-compare-exact32-interference-proof.json')
s=s.replace("'actual decoded instructions; arbitrary byte-array memory and symbolic stack/frame/target addresses, no disjointness assumption'","'actual decoded instructions; common arbitrary data-memory havoc before every ordered access; symbolic stack/frame/target addresses and aliases; no register/flag/code mutation by environment'")
s=s.replace("'no access removed or strengthened; original ordinary load/compare/store concurrency contract is not upgraded'","'data-access event-cut stuttering bisimulation with arbitrary external data writers; no original atomicity upgrade and no physical split-access or asynchronous recovery certificate'")
exec(compile(s,'exact32-event-cut-interference-SSA','exec'),{'__file__':str(__file__),'__name__':'exact32_interference'})
