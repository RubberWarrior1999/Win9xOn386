"""Performance-only, same-size loop candidate under explicit EAX liveness."""
from pathlib import Path
import sys,json,datetime,hashlib
S=Path(__file__).resolve().parents[1];P=S.parent.parent
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
d,eax,esi,flags=Z.BitVecs('EDI EAX ESI EFLAGS',32);shared=Z.BitVec('shared_counter',32);loaded=Z.BitVec('original_worker_first_load',32)
def test(v,f):
 mask=0x1|0x4|0x40|0x80|0x800
 parity=Z.Not(Z.Xor(*[Z.Extract(i,i,v)==1 for i in range(8)])) if False else None
 odd=Z.BoolVal(False)
 for i in range(8):odd=Z.Xor(odd,Z.Extract(i,i,v)==1)
 return (f&~mask)|Z.If(Z.Not(odd),Z.BitVecVal(4,32),Z.BitVecVal(0,32))|Z.If(v==0,Z.BitVecVal(0x40,32),Z.BitVecVal(0,32))|(Z.LShR(v,24)&0x80)
old_eax=d;new_eax=eax;old_edi=d-1;new_edi=d-1
old_flags=test(old_eax,flags);new_flags=test(d,flags)
join_old=Z.If(d==0,esi,loaded);join_new=Z.If(d==0,esi,loaded)
claims=[('pressure-loop-defined-flags-and-branch',Z.And(old_edi==new_edi,old_flags==new_flags,(old_eax==0)==(d==0)),'unsat'),
 ('pressure-loop-EAX-reconvergence',join_old==join_new,'unsat'),
 ('pressure-loop-intermediate-EAX-is-not-strict',old_eax==new_eax,'sat')]
rows=[]
for name,claim,answer in claims:
 q=Z.Solver();q.add(Z.Not(claim));result=str(q.check());assert result==answer
 p=S/(name+'.smt2');p.open('x',encoding='utf-8').write(q.to_smt2())
 row=dict(query=p.name,SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),result=result)
 if result=='sat':row['counterexample']={str(x):q.model().eval(x,model_completion=True).as_long() for x in [d,eax]}
 rows.append(row)
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),module='Me stock VMM object1',range=['0xe363','0xe36a'],
 original='8bc74f85c0742f',alternative='85ff8d7fff742f',bytes_original=7,bytes_alternative=7,
 original_instructions=['MOV EAX,EDI','DEC EDI','TEST EAX,EAX','JZ E399'],
 alternative_instructions=['TEST EDI,EDI','LEA EDI,[EDI-1]','JZ E399'],
 common_JZ_PC='1:E368',common_following_memory_INC_PC='1:E36A',queries=rows,
 preconditions=['Entry only atE363, not removed or newly internal boundaries',
 'EAX dead until commonMOV EAX,ESI atE399 or the original worker firstMOV at10228, including intervening INC and CALL',
 'No code-byte observer or external entry requires old internal layout',
 'Recovery may preserve distinct deadEAX values, but must resume identical memory operations and converge before a liveEAX use'],
 defined_FLAGS_equal=True,AF='TEST AF is architecturally undefined in both; no new defined-AF promise',
 strict_profile_eligible=False,Performance_eligible_only_if_remaining_gates_close=True,
 theoretical_80386_saved_cycles=2,
 theoretical_scope='MOVreg2+DECreg2+TESTreg2 versus TESTreg2+LEA2; JZ unchanged. Native encoding cost not yet measured.',
 remaining=['All direct/indirect entries and code observers','Native PIT on five CPU profiles','Actual Windows frequency and recovery','Private regression and CPU-profile selection'],
 admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-loop-candidate.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(UNSAT=2,SAT_strict_negative=1,admitted=False)))
