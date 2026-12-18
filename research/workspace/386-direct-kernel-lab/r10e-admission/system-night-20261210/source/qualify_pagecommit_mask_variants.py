"""New post-mask-clear / pre-initialization controls, not a repeat of188h."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
parent=N/'source/qualify_pagecommit_lock_branch.py';s=parent.read_text()
prefix=s[:s.index("out={'UTC'")]
start=prefix.index('for flags in [');head=prefix[:start];body=prefix[start:]
assert body.count('put(bases[1]+0x62d0,0x188)')==1
body=body.replace('put(bases[1]+0x62d0,0x188)','put(bases[1]+0x62d0,lock_mask)')
body=body.replace('needs_lock=bool(flags&0x188)','needs_lock=bool(flags&lock_mask)')
body=body.replace("rows.append({'flags':", "rows.append({'lock_mask':hex(lock_mask),'flags':")
code=head+'for lock_mask in [0x88,0]:\n'+''.join(' '+line if line.strip() else line for line in body.splitlines(keepends=True))
ns={'__file__':str(parent),'__name__':'new_PageCommit_mask_variants'}
exec(compile(code,'actual-PageCommit-branch-with-new-mask-inputs','exec'),ns)
le=ns['le'];assert le.target(21,0x13679)==(1,0x62d0)
assert le.target(21,0x13696)==(1,0x62d4)
assert le.at(21,0x13677,10).hex()=='c7050000000088010000'
assert le.at(21,0x13694,10).hex()=='c7050000000088010080'
assert le.target(21,0x15fc3)==(1,0x62d1) and le.target(21,0x15fca)==(1,0x62d5)
assert le.at(21,0x15fc1,7).hex()=='802501000000fe'
assert le.at(21,0x15fc8,7).hex()=='802501000000fe'
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
queries=[]
def query(name,formula,want):
 z=Z.Solver();z.add(formula);got=str(z.check());assert got==want
 p=N/(name+'.smt2');assert not p.exists();p.write_text(z.to_smt2(),newline='\n')
 queries.append(dict(name=name,result=got,SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),counterexample=str(z.model()) if got=='sat' else None))
mask=Z.BitVec('mask_after_documented_initialization',32)
cleared=mask&Z.BitVecVal(0xfffffeff,32)
query('PageCommit-mask-clear-preserves-bit80',Z.And(mask&0x80!=0,cleared&0x80==0),'unsat')
query('PageCommit-post-clear-heap0-test',Z.And(mask==0x188,Z.BitVecVal(0x20060080,32)&cleared==0),'unsat')
query('PageCommit-uninitialized-mask-negative',Z.And(mask==0,Z.BitVecVal(0x20060080,32)&mask==0),'sat')
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),parent_source_SHA256=hashlib.sha256(parent.read_bytes()).hexdigest(),
 source_SHA256=ns['r']['source_sha256'],controls=ns['rows'],passed=len(ns['rows']),queries=queries,
 fixup_anchored_initialization_windows=[dict(object=21,offset='0x13677',target=[1,'0x62d0'],immediate='0x188'),
                                      dict(object=21,offset='0x13694',target=[1,'0x62d4'],immediate='0x80000188')],
 fixup_anchored_partial_writes=[dict(object=21,offset='0x15fc1',target=[1,'0x62d1'],operation='AND byte,FEh; clears mask bit100h'),
                               dict(object=21,offset='0x15fc8',target=[1,'0x62d5'],operation='AND byte,FEh on neighboring mask')],
 neighboring_cells_are_distinct=True,
 local_result='Actual branch still requests PageLock for exact heap0 flags20060080h when mask is88h and frame lock is zero. Mask0 skips it, preserving a pre-initialization negative.188h and80000188h are written to DIFFERENT DWORD cells, not two configurations of one cell.',
 scope='Fixup-anchored byte windows and explicit branch controls. These do not prove initializer reachability/order, all computed writers, or actual PageLock semantics.',
 remaining=['Establish native initialization-before-use and no intervening computed/aliased writer',
            'Actual allocator/PageLock success and lifetime, later unlock/reallocation and live descriptors'],
 original_188_controls_not_repeated=True,no_VM_or_image_created=True,admitted=False)
p=N/'VMM-PageCommit-mask-variant-controls.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(new_machine_controls=len(ns['rows']),UNSAT=2,SAT=1,distinct_neighboring_mask_cells=True,admitted=False)))
