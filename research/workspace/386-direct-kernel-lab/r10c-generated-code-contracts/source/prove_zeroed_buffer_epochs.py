"""Formal byte-coverage proof for actual USE16-address REP STOSD reset/read witnesses."""
from pathlib import Path
import sys,json,gzip,struct,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';F=O/'proofs';sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3
start=z3.BitVec('DI_start',16);count=z3.BitVec('CX_count',16);x=z3.BitVec('read_byte_offset',32);begin=z3.ZeroExt(16,start);length=4*z3.ZeroExt(16,count);end=begin+length
pre=z3.And(z3.UGE(x,begin),z3.ULT(x,end),z3.ULE(z3.ZeroExt(1,begin)+z3.ZeroExt(1,length),65536))
k=z3.LShR(x-begin,2);j=(x-begin)&3
q=z3.Solver();q.add(pre,z3.Or(z3.UGE(k,z3.ZeroExt(16,count)),begin+4*k+j!=x,z3.UGE(j,4)));assert q.check()==z3.unsat;(F/'USE16-REP-STOSD-byte-coverage.smt2').write_text(q.to_smt2())
a=z3.Array('original_code_memory',z3.BitVecSort(32),z3.BitVecSort(8));b=z3.Array('compacted_code_memory',z3.BitVecSort(32),z3.BitVecSort(8));addr=z3.BitVec('array_address',32)
aa=z3.Lambda(addr,z3.If(z3.And(z3.UGE(addr,begin),z3.ULT(addr,end)),z3.BitVecVal(0,8),z3.Select(a,addr)));bb=z3.Lambda(addr,z3.If(z3.And(z3.UGE(addr,begin),z3.ULT(addr,end)),z3.BitVecVal(0,8),z3.Select(b,addr)))
q=z3.Solver();q.add(pre,z3.Select(aa,x)!=z3.Select(bb,x));assert q.check()==z3.unsat;(F/'zero-fill-kills-old-code-byte-dependence.smt2').write_text(q.to_smt2())
trial=json.loads((O/'runtime-buffer-contract-analysis.json').read_text());stores=json.loads((O/'windows/original-am386/buffer-rep-stores.json').read_text())['stores'];byid={r['index']:r for r in stores};used=sorted({r['covering_completed_store_after_generation'] for r in trial['write_before_read']});proofs=[]
for n in used:
    s=byid[n];assert s['completed'] and not s['DF'] and s['opcode']==0xab and s['unit']==4 and s['address_mask']==65535 and s['before'][22]==0
    assert s['start']+s['length']<=65536 and s['after'][29]&65535==s['start']+s['length'] and not (s['after'][23]&65535)
    assert s['before'][29]&0xffff0000==s['after'][29]&0xffff0000 and s['before'][23]&0xffff0000==s['after'][23]&0xffff0000
    proofs.append({'store':n,'start':s['start'],'end':s['start']+s['length'],'CX':s['before'][23]&65535,'EAX_zero':True,'high_EDI_preserved':True,'high_ECX_preserved':True,'completion_verified':True})
report={'Z3_actual_REP_write_byte_coverage':'unsat','Z3_cleared_byte_independent_of_both_prior_code_images':'unsat','actual_completed_zero_fills':len(proofs),'actual_Cirrus_copy_ranges_covered':len(trial['write_before_read']),'address_mode':'USE16 addressing, operand32 REP STOSD F3 66 AB; DI/CX used and upper EDI/ECX preserved','preconditions':['DF=0','EAX=0','no16bit wrap','full hardware operation completed','clear after code generation and before the observed read'],'proofs':proofs,'scope':'Closes the old-code-content dependence of the observed copied ranges at their reset boundary. Does not certify other callers, intermediate dataflow, arbitrary aliases, all indirect entries, or permanent use of this mutable storage.','global_integration_approved':False,'persistent_helper_storage_in_this_reused_buffer_approved':False}
(O/'zero-fill-code-observer-proof.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print('Z3 reset/coverage proofs UNSAT;',len(proofs),'zero fills cover',len(trial['write_before_read']),'copied ranges',flush=True)
