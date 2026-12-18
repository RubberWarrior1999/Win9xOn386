"""Compose two actual lock-field increments, with successful helper condition."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
previous=json.loads((N/'VMM-PageLock-frame-projection-proof.json').read_text())
native=json.loads((N/'VMM-PageCommit-actual-PageLock-controls.json').read_text())
assert previous['stock_SHA256']==native['stock_VMM_SHA256']
base=Z.BitVec('metadata_base',32);a=Z.BitVec('data_PFN',20);b=Z.BitVec('table_PFN',20)
data=base+(Z.ZeroExt(12,a)<<4)+8;table=base+(Z.ZeroExt(12,b)<<4)+8
M=Z.Array('initial_lock_DWORD_fields',Z.BitVecSort(32),Z.BitVecSort(32))
assume=Z.And(Z.Select(M,data)==0,Z.Select(M,table)==0)
# For zero initial lock and successful helper, D2D6/D2D7 increment/store
# its resolved table frame; 15FE increments caller ESI+8 after return success.
after_helper=Z.Store(M,table,Z.Select(M,table)+1)
after_caller=Z.Store(after_helper,data,Z.Select(after_helper,data)+1)
queries=[]
for name,formula,want in [
 ('PageLock-composed-distinct-fields',Z.And(assume,a!=b,Z.Or(Z.Select(after_caller,data)!=1,Z.Select(after_caller,table)!=1)),'unsat'),
 ('PageLock-composed-aliased-field',Z.And(assume,a==b,Z.Select(after_caller,data)!=2),'unsat'),
 ('PageLock-success-stub-counterexample',Z.And(assume,Z.Select(after_caller,data)!=1),'sat')]:
 s=Z.Solver();s.add(formula);got=str(s.check());assert got==want
 p=N/(name+'.smt2');assert not p.exists();p.write_text(s.to_smt2(),newline='\n')
 queries.append(dict(query=p.name,result=got,SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),counterexample=str(s.model()) if got=='sat' else None))
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),stock_SHA256=previous['stock_SHA256'],queries=queries,
 preconditions=['Ordinary valid frame-metadata DWORD fields, initially both zero; successful D288h helper.',
                'Frame addresses are metadata_base+(20bitPFN<<4)+8; disjoint-byte projection proved separately.',
                'No asynchronous modifications, faults or memory reclamation interleaving in this local projection.'],
 closed='Distinct frames end1/1; aliased frame ends2. A pure success return without helper memory effects is not a universal composed PageCommit model.',
 clarification='The prior address-only SAT was an alias satisfiability witness. This new SAT explicitly compares composed memory updates with a no-side-effect success stub; it is still not evidence that Windows actually reaches an aliased mapping.',
 actual_machine_evidence='VMM-PageCommit-actual-PageLock-controls.json',
 not_a_Windows_allocator_or_residency_certificate=True,admitted=False)
p=N/'VMM-PageLock-composed-lock-fields-proof.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(UNSAT=2,SAT_composed_memory_counterexample=1,admitted=False)))
