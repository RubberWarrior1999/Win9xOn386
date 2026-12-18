"""Conditional address/width proof for the actual BF13 BTR memory footprint."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];P=S.parent.parent
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'));import z3 as Z
linear,first,count,bitmap=Z.BitVecs('selected_linear first_PFN range_PFNs bitmap_base',32)
pfn=Z.LShR(linear,12);index=pfn-first;arg=index+1;off=Z.LShR(index,5)*4
ext=lambda v:Z.ZeroExt(32,v)
size=Z.LShR(ext(count)+31,5)*4;address=ext(bitmap)+ext(off)
conditions=[Z.UGE(pfn,first),Z.UGT(count,0),Z.ULE(count,0x100000),Z.ULT(index,count),bitmap&3==0,ext(bitmap)+size<=0x100000000]
queries=[]
def prove(name,assumptions,claim,want):
 s=Z.Solver();s.set(timeout=10000);s.add(*assumptions,Z.Not(claim));answer=str(s.check());assert answer==want
 p=S/(name+'.smt2');p.open('x',encoding='utf-8').write(s.to_smt2());r=dict(name=name,result=answer,SHA256=hashlib.sha256(p.read_bytes()).hexdigest())
 if answer=='sat':r['counterexample']={str(v):s.model().eval(v,model_completion=True).as_long() for v in [linear,first,count,bitmap]}
 queries.append(r)
prove('BF13-one-based-index-roundtrip',[],arg-1==index,'unsat')
prove('BF13-word-footprint-inside-bitmap',conditions,Z.And(address>=ext(bitmap),address+4<=ext(bitmap)+size,address+4<=0x100000000),'unsat')
prove('BF13-aligned-DWORD-no-page-cross',conditions,Z.ULE((bitmap+off)&4095,4092),'unsat')
prove('BF13-unaligned-page-cross-negative',[bitmap==4093,linear==0,first==0,count==1],Z.ULE((bitmap+off)&4095,4092),'sat')
prove('BF13-only-one-DWORD-not-enough-negative',[bitmap==0x3002000,linear==0x5aff000,first==0x5af00,count==256],ext(off)+4<=4,'sat')
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),queries=queries,
 original_byte_regions=['VMM1025B..1027A normalizesPFN and passesindex+1','VMM BF13..BF21 decrementsargument and BTR memory'],
 closed_under_preconditions=['Exact selectedbit maps toPFN-relative index','Full DWORD lies in a sufficiently sized bitmap','DWORD-aligned bitmap avoids a split page access'],
 required_real_obligations=['Correct nonwrapping base and range published before use','Allocation contains4*ceil(range/32) writable bytes',
 'Bitmap residency,lifetime,ownership and alias constraints','BTR register-index form may access four bytes, not only the selected byte'],
 scope='Conditional mathematical bounds, not a live Windows bitmap allocation or permission certificate',
 manual='https://www.scs.stanford.edu/05au-cs240c/lab/i386/BTR.htm',admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-bitmap-bounds-proof.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(UNSAT=3,SAT_negative=2)))
