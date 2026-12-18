"""Refine PUSH-immediate/POP; explicitly overapproximate escaped status output."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
w=(N/'source/prove_registry_output_dominance_r3.py').read_text();prefix=w[:w.index("exec(compile(s,'registry-output-sparse-bounded-proof-r3'")]
ns={'__file__':str(__file__),'__name__':'prepare_sparse_proof_only'};exec(compile(prefix,'prepare-bounded-proof-rules','exec'),ns);s=ns['s']
changes={
"SZ=Z.BitVecSort(11);state=Z.BitVec('state',11);fresh=Z.BitVec('fresh',11)":"SZ=Z.BitVecSort(12);state=Z.BitVec('state',12);fresh=Z.BitVec('fresh',12)",
"mask=lambda x:Z.BitVecVal(x,11)":"mask=lambda x:Z.BitVecVal(x,12)",
"calls=[];status_writes=[];unsupported=[]":"""calls=[];status_writes=[];unsupported=[]
predecessors={a:set() for a in ins}
for a,i in ins.items():
 if i.mnemonic=='ret':continue
 if i.group(C.CS_GRP_JUMP):
  predecessors[i.operands[0].imm].add(a)
  if i.mnemonic=='jmp':continue
 if a+i.size in predecessors:predecessors[a+i.size].add(a)
previous={i.address+i.size:i for i in decoded}""",
"  for k in [0,1,2,9]:s=unknown(s,k)":"  for k in [0,1,2,9]:s=unknown(s,k)\n  s=Z.If(bit(state,11),unknown(s,8),s)",
"  # A valid private EBP-relative local address is nonzero in this contract.":"  if slot(v):s=setbit(s,11,Z.BoolVal(True))\n  # A valid private EBP-relative local address is nonzero in this contract.",
"  dr=reg(ops[0]);assert dr is not None;s=unknown(s,dr)":"""  dr=reg(ops[0]);assert dr is not None
  prev=previous.get(a)
  if prev and prev.mnemonic=='push' and prev.operands[0].type==X.X86_OP_IMM and predecessors[a]=={prev.address}:s=setbit(s,dr,Z.BoolVal(prev.operands[0].imm==0))
  else:s=unknown(s,dr)""",
"fp.rule(ps[start](state),Z.Not(bit(state,10)))":"fp.rule(ps[start](state),Z.And(Z.Not(bit(state,10)),Z.Not(bit(state,11))))",
"'abstract_state_bits':11":"'abstract_state_bits':12",
"'VMM-RegOpenKey-output-dominance-r3.smt2'":"'VMM-RegOpenKey-output-dominance-r4.smt2'",
"'VMM-RegOpenKey-output-dominance-r3.json'":"'VMM-RegOpenKey-output-dominance-r4.json'",
"'C callees preserve nonvolatile registers and do not mutate unpassed private status slot'":"'C callees preserve nonvolatile registers; after LEA of private status its value is unconstrained across calls'",
"if answer=='sat':out['answer_excerpt']=str(fp.get_answer())[:8000]":"if answer=='sat':out['answer_excerpt']=str(fp.get_answer())[:16000]\nout['refinements']=['Sole-predecessor PUSH immediate followed by POP retains its concrete zero predicate','LEA of status marks it escaped; subsequent callees may mutate it arbitrarily']"
}
for a,b in changes.items():assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
exec(compile(s,'registry-output-escaped-status-r4','exec'),{'__file__':str(__file__),'__name__':'registry_dominance_r4'})
