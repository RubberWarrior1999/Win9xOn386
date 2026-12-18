"""Strengthen the capacity negative so every caller range check holds."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];P=S.parent.parent;sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
linear,first,count,bitmap=Z.BitVecs('selected_linear first_PFN range_PFNs bitmap_base',32)
pfn=Z.LShR(linear,12);index=pfn-first;off=Z.LShR(index,5)*4
s=Z.Solver();s.add(bitmap==0x3002000,linear==0x5ff000,first==0x500,count==256,Z.UGE(pfn,first),Z.ULT(index,count),bitmap&3==0,Z.UGT(off+4,4))
assert s.check()==Z.sat;model=s.model();assert model.eval(index).as_long()==255 and model.eval(off).as_long()==28
p=S/'BF13-valid-range-small-bitmap-negative.smt2';p.open('x',encoding='utf-8').write(s.to_smt2())
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),result='sat',query=p.name,SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),
 all_caller_PFN_range_guards_satisfied=True,relative_index=255,DWORD_offset=28,required_bitmap_bytes=32,insufficient_capacity_bytes=4,
 prior_negative_scope='The first small-bitmap negative also allowed PFN<base; preserved as underconstrained. This new witness isolates capacity with valid caller bounds.',
 prior_proof=str(S/'VMM-pressure-bitmap-bounds-proof.json'),admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-bitmap-valid-range-capacity-negative.json').open('x').write(json.dumps(out,indent=2));print('Valid-range capacity counterexample preserved.')
