"""Bit-vector address projection from real PageLock decode; no page-residency claim."""
from pathlib import Path
import sys,json,datetime,hashlib
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from le_readonly_v3 import LE,modules
import capstone as C,z3 as Z
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();le=LE(raw,dict(modules(raw))['VMM'])
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
ins=list(md.disasm(le.at(1,0xd28d,0x16),0xd28d))
assert [(i.mnemonic,i.op_str) for i in ins]==[('shr','eax, 0xc'),('mov','esi, dword ptr [eax*4 - 0x800000]'),('shr','esi, 0xc'),('shl','esi, 4'),('add','esi, dword ptr [0]')]
assert le.target(1,0xd29f)==(1,0)
B=lambda n:Z.BitVecVal(n&0xffffffff,32)
pointer=Z.BitVec('PageLock_pointer_argument',32);entry=Z.BitVec('recursive_aperture_entry',32);db=Z.BitVec('frame_metadata_base',32)
# Derive address arithmetic from the decoded operand widths/scales/immediates.
shift=ins[0].operands[1].imm;mem=ins[1].operands[1].mem
aperture=Z.LShR(pointer,shift)*mem.scale+B(mem.disp)
metadata=db+(Z.LShR(entry,ins[2].operands[1].imm)<<ins[3].operands[1].imm)
assert shift==12 and mem.scale==4 and mem.disp==-0x800000
queries=[]
def solve(name,formula,expected):
 s=Z.Solver();s.set(timeout=20000);s.add(formula);got=str(s.check());assert got==expected,(name,got)
 p=N/(name+'.smt2');assert not p.exists();p.write_text(s.to_smt2(),newline='\n')
 queries.append(dict(query=p.name,result=got,SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),counterexample=str(s.model()) if got=='sat' else None))
solve('PageLock-aperture-range-alignment',Z.Or(Z.ULT(aperture,B(0xff800000)),Z.UGT(aperture,B(0xffbffffc)),aperture&3!=0),'unsat')
other_pointer=Z.BitVec('other_pointer_same_virtual_page',32)
other_aperture=Z.LShR(other_pointer,12)*4+B(-0x800000)
solve('PageLock-page-offset-invariant',Z.And(Z.LShR(pointer,12)==Z.LShR(other_pointer,12),aperture!=other_aperture),'unsat')
data_pfn=Z.BitVec('data_page_PFN',20);table_pfn=Z.Extract(31,12,entry)
data_metadata=db+(Z.ZeroExt(12,data_pfn)<<4)
i=Z.BitVec('byte_in_data_lock_DWORD',2);j=Z.BitVec('byte_in_table_lock_DWORD',2)
solve('PageLock-distinct-PFN-lock-fields-disjoint',Z.And(data_pfn!=table_pfn,
 data_metadata+B(8)+Z.ZeroExt(30,i)==metadata+B(8)+Z.ZeroExt(30,j)),'unsat')
solve('PageLock-metadata-projection',metadata!=db+Z.ZeroExt(12,table_pfn)*16,'unsat')
solve('PageLock-frame-alias-negative',Z.And(data_pfn==table_pfn,data_metadata==metadata,
 Z.BitVecVal(2,32)!=Z.BitVecVal(1,32)),'sat')
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),stock_SHA256=r['source_sha256'],
 decoded_arithmetic=[dict(offset=hex(i.address),bytes=i.bytes.hex(),asm=i.mnemonic+' '+i.op_str) for i in ins],queries=queries,
 address_only_closure='All32bit pointer/base/entry values; low12 pointer bits do not affect aperture lookup. Distinct20bitPFNs have disjoint DWORD fields even under modular base addition.',
 alias_counterexample='If physical metadata frames alias and both start unlocked, actual helper increment plus PageCommit increment produces2, not a single increment. This is an abstract allowed mapping, not an assertion that this alias occurs in Me.',
 not_proven=['Present/RW/segment permissions, physical database bounds or lifetime','Native recursive mapping initialization and returned frame identity',
             'Atomicity, concurrency, faults/recovery or Windows page residency'],
 paired_machine_evidence='VMM-PageCommit-actual-PageLock-controls.json',admitted=False,no_Windows_or_ISO_writes=True)
p=N/'VMM-PageLock-frame-projection-proof.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps(dict(UNSAT=4,SAT_alias_negative=1,admitted=False)))
