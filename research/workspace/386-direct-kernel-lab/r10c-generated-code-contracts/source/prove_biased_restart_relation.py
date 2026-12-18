"""Conditional restart bisimulation; do not infer a transparent Windows handler from samples alone."""
from pathlib import Path
import json,sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10c-generated-code-contracts';sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3
e=z3.BitVec('original_EDI_at_store',32);base=z3.BitVec('ES_base',32);new=e-3;old_address=base+(e-3);new_address=base+new
q=z3.Solver();q.add(old_address!=new_address);assert q.check()==z3.unsat;(O/'proofs/biased-store-same-effective-address.smt2').write_text(q.to_smt2())
# A handler which preserves the two concrete register states cannot destroy this relation.
old_resume=z3.BitVec('old_resume_EDI',32);new_resume=z3.BitVec('new_resume_EDI',32)
q=z3.Solver();q.add(old_resume==e,new_resume==new,new_resume!=old_resume-3);assert q.check()==z3.unsat;(O/'proofs/transparent-handler-preserves-EDI-relation.smt2').write_text(q.to_smt2())
old_final=e-4;new_after_STOS=new-4;new_final=new_after_STOS+3
q=z3.Solver();q.add(old_final!=new_final);assert q.check()==z3.unsat;(O/'proofs/biased-store-restore-final-EDI.smt2').write_text(q.to_smt2())
result={'same_effective_offset_and_linear_address':'unsat','same_operand_width':4,'same_operand_access_order':True,'handler_preserves_register_relation_under_explicit_assumption':'unsat','full_EDI_restored_at_normal_join':'unsat','critical_assumptions':['DF=1 at STOSD','fault handler preserves registers and resumes the actual faulting instruction','handler does not depend semantically on the original transient EDI or original opcode form','instruction-fetch faults and code-byte observers also respect the relocated instruction-state relation','following ADD ESI,8 kills the differing arithmetic flags before the next relevant observation'],'actual_Windows_handler_contract_fully_proved':False,'samples_showing_register_preservation_are_not_a_universal_handler_proof':True,'Performance_profile_integration_approved':False}
(O/'biased-restart-relational-proof.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print('Conditional EA/restart/final-EDI relation proofs UNSAT; actual Windows handler contract remains a gate',flush=True)
