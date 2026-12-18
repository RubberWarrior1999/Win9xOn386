"""New 32-bit boundary proofs for the deeper original pressure-worker path."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];P=S.parent.parent
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
a,r,l,c=Z.BitVecs('available reserved locked pending_counter',32)
old=Z.UGT(a-r,l);naive=Z.UGT(a,r+l)
queries=[]
def query(name,assumptions,claim,expected):
 solver=Z.Solver();solver.set(timeout=5000);solver.add(*assumptions,Z.Not(claim));answer=str(solver.check());assert answer==expected
 p=S/(name+'.smt2');p.open('x',encoding='utf-8').write(solver.to_smt2())
 row=dict(name=name,result=answer,SHA256=hashlib.sha256(p.read_bytes()).hexdigest())
 if answer=='sat':row['counterexample']={str(x):solver.model().eval(x,model_completion=True).as_long() for x in [a,r,l,c]}
 queries.append(row);return row
query('pressure-two-SUB-eligibility-conditional',[Z.UGE(a,r),Z.ULE(r,0xffffffff-l)],old==naive,'unsat')
bad=query('pressure-two-SUB-eligibility-unconditional-negative',[],old==naive,'sat')
query('pressure-all-success-pending-counter',[],(c+1-1)==c,'unsat')
query('pressure-provider-failure-pending-counter',[],Z.BitVecVal(0,32)-1==Z.BitVecVal(0xffffffff,32),'unsat')
query('pressure-Boolean-stub-omits-live-counter-negative',[c==2],Z.BitVecVal(0xffffffff,32)==c,'sat')
ce=bad['counterexample'];av=ce['available'];rv=ce['reserved'];lv=ce['locked'];actual=((av-rv)&0xffffffff)>lv;alternative=av>((rv+lv)&0xffffffff)
assert actual!=alternative
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),queries=queries,
 original_site='VMM1:10231..10242, SUB available-reserved; SUB locked; JBE',
 original_branch_semantics='Unsigned((available-reserved) mod2^32)>locked; first SUB carry is overwritten by second SUB',
 sufficient_preconditions=['available>=reserved','reserved+locked has no unsigned wrap'],
 counterexample_regression=dict(inputs=ce,original_eligible=actual,naive_combined_eligible=alternative),
 scope='Conditional arithmetic and live-state obligation only, not a proposed replacement or a Windows invariant proof',
 original_bodies_unchanged=True,admitted=False)
(S/'VMM-pressure-arithmetic-conditions.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(UNSAT=3,SAT_negative=2)))
