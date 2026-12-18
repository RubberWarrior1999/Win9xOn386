"""Prove the word+tail transfer count; retain address/operand widths and MMIO order."""
from pathlib import Path
import sys,json,struct,gzip,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';F=O/'proofs';F.mkdir(exist_ok=True)
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3
n=z3.BitVec('input_width',16);odd=z3.Bool('destination_odd');one=z3.If(odd,z3.BitVecVal(1,32),z3.BitVecVal(0,32));remaining=z3.Extract(15,0,z3.ZeroExt(16,n)-one)
words=z3.LShR(remaining,1);carry=z3.Extract(0,0,remaining);tail=z3.ZeroExt(15,carry);total=one+2*z3.ZeroExt(16,words)+z3.ZeroExt(16,tail)
q=z3.Solver();q.add(z3.Implies(odd,n!=0),total!=z3.ZeroExt(16,n));assert q.check()==z3.unsat;(F/'cirrus-word-tail-count.smt2').write_text(q.to_smt2())
q0=z3.Solver();q0.add(odd,n==0,total!=z3.ZeroExt(16,n));assert q0.check()==z3.sat
source=z3.BitVec('source_ESI',32);dest=z3.BitVec('destination_EDI',32);index=z3.BitVec('byte_index',32);count=z3.ZeroExt(16,n)
# With prefix67 USE16 uses ESI/EDI. Without it, each address wraps modulo2^16.
old_source=source+index;new_source=z3.ZeroExt(16,z3.Extract(15,0,source+index));old_dest=dest+index;new_dest=z3.ZeroExt(16,z3.Extract(15,0,dest+index))
pre=z3.And(z3.ULE(source,65535),z3.ULE(dest,65535),z3.ULE(count,65536),z3.ULE(z3.ZeroExt(1,source)+z3.ZeroExt(1,count),65536),z3.ULE(z3.ZeroExt(1,dest)+z3.ZeroExt(1,count),65536),z3.ULT(index,count))
qp=z3.Solver();qp.add(pre,z3.Or(old_source!=new_source,old_dest!=new_dest));assert qp.check()==z3.unsat;(F/'cirrus-address67-conditional.smt2').write_text(qp.to_smt2())
qc=z3.Solver();qc.add(n==2,dest==65535,source==0,index==1,old_dest!=new_dest);assert qc.check()==z3.sat;(F/'cirrus-address67-wrap-counterexample.smt2').write_text(qc.to_smt2())
case=B/'generated-block-retired/original-am386';copies=[json.loads(x) for x in gzip.open(case/'code-copy-references.jsonl.gz','rt') if json.loads(x).get('source_segment')==19]
high=[{'copy':c['index'],'source':c['source'],'destination':c['destination_offset'],'length':c['length'],'destination_base':c['destination_base']} for c in copies if c['source']+c['length']>65536 or c['destination_offset']+c['length']>65536]
result={'original_consumer':'CIRRUS.DRV segment3:3065 REP address32 MOVSW;306A REP address32 MOVSB, both USE16','word_tail_byte_count_equivalence':'unsat','positive_length_required_when_initial_alignment_byte_is_copied':True,'missing_precondition_counterexample':{'input_width':0,'destination_odd':True,'total_bytes':str(q0.model().eval(total))},'CF_dependency':'SHR CX,1 supplies odd-byte remainder; REP MOVSW preserves CF and zeros ECX; ADC CX,CX recovers the tail count. Do not remove this apparently redundant ADC.','ECX_upper_bits':'Caller block MOVZX ECX,word ptr[BP-8] zeros high16 before address32 REP. This is a local producer, not a global entry proof.','address67_elimination_with_nonwrapping_16bit_pointer_preconditions':'unsat','unconditional_address67_elimination':'rejected','wrap_counterexample':{'EDI':65535,'byte_index':1,'original_offset':65536,'alternative_offset':0},'observed_source19_copies_crossing_64K':len(high),'observed_examples':high[:8],'finite_low_pointer_workload_does_not_certify_all_driver_entries':True,'destination_physical_aperture_pages':['0xA1000','0xA2000','0xA3000','0xA4000'],'memory_access_width_changes':'rejected without device/MMIO contract; equality of a RAM byte array is insufficient','native_driver_or_ISO_changed':False}
(O/'cirrus-transfer-contract.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2),flush=True)
