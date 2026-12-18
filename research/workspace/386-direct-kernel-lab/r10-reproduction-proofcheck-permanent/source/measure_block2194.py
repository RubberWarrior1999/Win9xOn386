"""Reinvest the compact mask byte into a disp16 encoding of the same store."""
from pathlib import Path
import sys,json
from vm_support import P,O
sys.path.insert(0,str(P/'r9-maximum-performance/source'))
import full_ssa as S
S.O=O;z=S.z3
oldhead=['668bf0','6681e6000000e0','6681fe000000c0']
newhead=['66be000000e0','6621c6','6681fe000000c0']
proofs=[]
for parts in [[]]:
 proof=S.compare([bytes.fromhex(x)for x in oldhead+parts],[bytes.fromhex(x)for x in newhead+parts],16,timeout_ms=15000)
 if proof['equivalence']!='unsat':
  (O/'block2194-proof-attempt.json').write_text(json.dumps({'parts':parts,'proof':proof},indent=2));raise AssertionError(proof)
 proofs.append(proof)
bp=z.BitVec('BP',16);q=z.Solver();q.add(bp+z.SignExt(8,z.BitVecVal(0xe2,8))!=bp+z.BitVecVal(0xffe2,16));assert q.check()==z.unsat
old=''.join(oldhead)+'7506660d00000040668946e2'
new=''.join(newhead)+'7506660d00000040668986e2ff'
assert len(bytes.fromhex(old))==len(bytes.fromhex(new))==29
proofout={'old_hex':old,'new_hex':new,'original_offsets':['0x2194','0x2197','0x219e','0x21a5','0x21a7','0x21ad'],'alternative_offsets':['0x2194','0x219a','0x219d','0x21a4','0x21a6','0x21ac'],'shared_end':'0x21b1','head_full_state_proofs':proofs,'unchanged_OR_continuation':'Identical OR EAX,0x40000000 reached with equivalent input state on the same CMP condition. AF remains architecturally undefined on both paths; do not claim equality of two independent arbitrary AF choices. Conservative independent-choice SAT attempt retained separately.','store_effective_address_equivalence':'UNSAT: SignExt16(0xE2 disp8) == 0xFFE2 disp16 for every BP. Same SS default, 32-bit store width, registers, flags and operand memory access.','conditional_edge':'JNE +6 remains correct for both layouts, same tested ZF from equivalent CMP.','bytes_recovered_gross':1,'bytes_reinvested':1,'net_bytes_recovered':0,'no_executed_padding':True,'no_new_trampoline':True,'integration_approved':False,'remaining_gates':['All direct and indirect references to the moved interior instructions, including store 0x21ad.','Loader/code-page alignment and fault-recovery contract; no original-EIP keyed fixup may be silently invalidated.','CPU load-route selection and actual patched Windows component/exception comparison.'],'fetch_boundary_case_analysis':{'assumption':'CS base paragraph-aligned, code extent covers through 0x21b0, standard 4KiB pages. Must certify on actual loader.','possible_first_boundaries_from_0x2194':[12,28],'at_12':'Both encodings fault fetching CMP after equivalent AND state; restart EIP differs and must decode the new CMP.','at_28':'Both encodings fault fetching the same logical store before accessing its operand; full input state and effective address agree, restart EIP differs.','not_claimed':'Identical TF/#DB traces or original internal EIPs; this is the Performance contract.'}}
(O/'block2194-proof.json').write_text(json.dumps(proofout,indent=2))
source=(O/'source/priority_timing.py').read_text();source=source.replace("ns['O']=O/'USE16-timing'","ns['O']=O/'block2194-timing-r2'");a=source.index('pairs=[];rows=');b=source.index("ns['PAIRS']=pairs;",a)
source=source[:a]+"rows=[{'id':'DIBENG-2194-block29-skipOR'},{'id':'DIBENG-2194-block29-OR'}];pairs=[(rows[0]['id'],old,new,0x89abcdef),(rows[1]['id'],'66b8efcdabc9'+old,'66b8efcdabc9'+new,0xc9abcdef)]\n"+source[b:]
exec(compile(source,'block2194-USE16-PIT','exec'),dict(__name__='block2194',__file__=__file__,old=old,new=new))
