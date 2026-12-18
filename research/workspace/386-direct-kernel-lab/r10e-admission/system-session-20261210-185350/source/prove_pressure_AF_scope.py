"""Undefined-AF set equivalence and known-caller liveness, not strict AF identity."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210';P=N.parent.parent
sys.path[:0]=[str(P/'r10-performance-integration/tools/python'),str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
import z3 as Z,capstone as C
from le_readonly_v3 import LE,modules
f=Z.BitVec('common_defined_and_preserved_FLAGS',32)&Z.BitVecVal(0xffffffef,32);a,b=Z.Bools('old_undefined_AF new_undefined_AF')
old=f|Z.If(a,Z.BitVecVal(0x10,32),Z.BitVecVal(0,32));new=f|Z.If(b,Z.BitVecVal(0x10,32),Z.BitVecVal(0,32))
queries=[]
for name,claim,want in [
 ('pressure-AF-defined-projection',(old&0xffffffef)==(new&0xffffffef),'unsat'),
 ('pressure-AF-possible-set-inclusion',Z.ForAll([a],Z.Exists([b],old==new)),'unsat'),
 ('pressure-AF-possible-set-reverse',Z.ForAll([b],Z.Exists([a],old==new)),'unsat'),
 ('pressure-AF-independent-choice-not-bit-identity',old==new,'sat')]:
 s=Z.Solver();s.add(Z.Not(claim));answer=str(s.check());assert answer==want
 p=S/(name+'.smt2');p.open('x',encoding='utf-8').write(s.to_smt2());row=dict(name=name,result=answer,SHA256=hashlib.sha256(p.read_bytes()).hexdigest())
 if answer=='sat':row['witness']=dict(old_AF=Z.is_true(s.model().eval(a,model_completion=True)),new_AF=Z.is_true(s.model().eval(b,model_completion=True)))
 queries.append(row)
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==r['source_sha256']
le=LE(raw,dict(modules(raw))['VMM']);md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;callers=[]
for t in r['indirect_and_direct_transfers']:
 if [1,0xe35b] not in t['targets']:continue
 o=t['object'];pc=int(t['offset'],16);call=next(md.disasm(le.at(o,pc,16),pc));pc+=call.size;trail=[];seen=set()
 for _ in range(20):
  assert pc not in seen;seen.add(pc);i=next(md.disasm(le.at(o,pc,16),pc));trail.append(dict(object=o,offset=hex(pc),bytes=i.bytes.hex(),asm=i.mnemonic+' '+i.op_str))
  if i.mnemonic in ['test','and','or','xor','add','sub','cmp','inc','dec','neg']:break
  if i.mnemonic=='jmp':
   target=le.target(o,pc+1)
   if target:o,pc=target
   else:assert i.operands[0].type==C.x86.X86_OP_IMM;pc=i.operands[0].imm
  else:assert i.mnemonic in ['mov','lea'];pc+=i.size
 else:raise AssertionError('No AF-defining/undefined kill within bounded known path')
 callers.append(dict(call_object=t['object'],call_offset=t['offset'],trail=trail,
   AF_input_killed_before_known_AF_observer=True,may_include_memory_faults_before_kill=True))
assert len(callers)==8
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),queries=queries,known_callers=callers,
 ordinary_defined_FLAGS_equal=True,AF='Both TEST instructions leave AF undefined; equivalence is of possible output sets, not independent-choice equality',
 native_validation_rule='Compare all GPR and defined/preserved FLAGS, record both observed AF values. Do not require AF0 merely because Unicorn chooses0.',
 global_indirect_callers_and_exception_observers_still_open=True,admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-loop-AF-and-known-callers.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(UNSAT=3,SAT_undefined_negative=1,known_callers=8)))
