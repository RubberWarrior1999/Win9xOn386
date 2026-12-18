"""Replay retained local SMT files without rebuilding media or overwriting certificates.

SAT counterexamples are expected evidence too. This inventory does not replace
the feasibility, reachability and scope obligations of each originating proof.
"""
from resources import P,O
from pathlib import Path
import sys,json,time,hashlib,collections
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3
record='--record' in sys.argv;dest=O/'proof-inventory.json'
expected={} if record else {x['path']:x for x in json.loads(dest.read_text())['rows']}
rows=[];start=time.perf_counter()
for p in sorted(O.rglob('*.smt2')):
 name=p.relative_to(O).as_posix();h=hashlib.sha256(p.read_bytes()).hexdigest();q=z3.Solver();q.set(timeout=15000);q.add(*z3.parse_smt2_file(str(p)));t=time.perf_counter();result=str(q.check());row={'path':name,'sha256':h,'solver_result':result,'seconds':time.perf_counter()-t};rows.append(row)
 if not record:assert name in expected and (h,result)==(expected[name]['sha256'],expected[name]['solver_result']),(name,result)
 if len(rows)%80==0:print('SMT replay',len(rows),flush=True)
if not record:assert len(rows)==len(expected)
out={'rows':rows,'counts':dict(collections.Counter(x['solver_result'] for x in rows)),'seconds':time.perf_counter()-start,'scope':'Local R10d solver replay; SAT includes retained negative results. Not a count of installed patches or global certificates.','nonvacuity':'Separate domain checks reside in verifier-audit/model-domain-review and per-proof records. Do not infer feasibility by blindly dropping an assertion from every file.'}
if record:
 assert not dest.exists();dest.write_text(json.dumps(out,indent=2))
else:print('All retained query bytes and results reproduced.',flush=True)
print({k:v for k,v in out.items() if k!='rows'},flush=True)
