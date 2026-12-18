"""Observed VFLATD bank restart relation; no unconditional COW inference."""
from pathlib import Path
import sys,json,gzip,struct,hashlib,collections
from model_review import z3,P,B,O
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));from capstone import *
def main():
 F=O/'bank-contract';F.mkdir(exist_ok=True);S=z3.BitVec('current_segment_high',16);A=z3.BitVec('aperture_high',16);p=z3.BitVec('operand_offset',32)
 base=z3.ZeroExt(16,S)<<16;linear=base+p;bank=z3.LShR(linear,16)-z3.ZeroExt(16,S);newbase=(z3.ZeroExt(16,A)-bank)<<16;retry=newbase+p
 pre=[z3.ULE(p,0x3fffff),z3.ULE(z3.ZeroExt(1,base)+z3.ZeroExt(1,p),z3.BitVecVal(0xffffffff,33))]
 feasible=z3.Solver();feasible.add(*pre);assert feasible.check()==z3.sat
 results={}
 for name,bad in [('bank_is_offset_high',bank!=z3.LShR(p,16)),('retry_lands_in_same64K_aperture',retry!=z3.Concat(A,z3.Extract(15,0,p)))]:
  q=z3.Solver();q.add(*pre,bad);assert q.check()==z3.unsat;(F/(name+'.smt2')).write_text(q.to_smt2());results[name]='unsat'
 # Preserve a concrete cross-bank counterexample instead of widening accesses.
 lo=z3.Extract(15,0,p);q=z3.Solver();q.add(p==65535,z3.ZeroExt(16,lo)+3>=65536);assert q.check()==z3.sat;(F/'DWORD_crosses_bank_counterexample.smt2').write_text(q.to_smt2())
 b=(P/'full-audit/stock/98fe/WIN98_48/vflatd.vxd').read_bytes();start=b.index(bytes.fromhex('500f20d0c1e8102d'));md=Cs(CS_ARCH_X86,CS_MODE_32);ii=[]
 for i in md.disasm(b[start:start+256],start-0x600):
  ii.append({'offset':i.address,'bytes':bytes(i.bytes).hex(),'instruction':i.mnemonic+' '+i.op_str})
  if i.mnemonic in ['iret','iretd']:break
 end=start+sum(len(bytes.fromhex(i['bytes'])) for i in ii)
 template={'file':str(P/'full-audit/stock/98fe/WIN98_48/vflatd.vxd'),'file_sha256':hashlib.sha256(b).hexdigest(),'LE_object':1,'object_file_start':0x600,'template_file_start':start,'template_file_end':end,'template_object_start':start-0x600,'template_object_end':end-0x600,'source_bytes':b[start:end].hex(),'instructions':ii,'protect_as_code_generation_template':True,'runtime_stub_is_specialized_and_contains_driver_IO_code':True,'exact_constructor_copy_and_specialization_map_still_pending':True,'installed_driver_contained_in_packed_VMM32_not_extracted':True}
 (F/'VFLATD-template-candidate.json').write_text(json.dumps(template,indent=2))
 case=O/'windows/fe-A2';counts=collections.Counter();examples=[]
 for line in gzip.open(case/'full-generated-PF.jsonl.gz','rt'):
  r=json.loads(line);a=r['pre'];c=r['first_return'];changed=a[13]!=c[13] or a[16]!=c[16]
  if not changed:continue
  counts['segment_remapped_events']+=1;counts['unchanged_old_fault_PTE']+=r['fault'][37]==r['fault_page_at_return'][3]
  # Match original fault page to source or destination snapshot before decode.
  target=r['fault'][10];oldsource=a[32];olddest=a[33];source=(target&~4095)==(oldsource&~4095)
  offsets=[a[28],(a[28]-1)&0xffffffff,a[29],(a[29]-3)&0xffffffff]
  # Record actual trace values, not a global claim that every opcode uses these.
  if len(examples)<8:examples.append({'event':r['index'],'error':r['error'],'fault_linear':hex(target),'before_DS_ES':[hex(a[13]),hex(a[16])],'after_DS_ES':[hex(c[13]),hex(c[16])],'source_retry_linear':hex(c[32]),'destination_retry_linear':hex(c[33]),'old_fault_PTE':hex(r['fault'][37]),'source_retry_PTE':hex(c[45]),'destination_retry_PTE':hex(c[49])})
 result={'formal_preconditions':['segment base aligned64KB','offset below4MB','no32bit linear addition overflow'],'preconditions_feasible':'sat','proofs':results,'observed':dict(counts),'examples':examples,'DWORD_64KB_straddle_counterexample':{'offset':65535,'width':4,'spans_banks':True},'do_not_infer_COW_from_PF_error5_or7':True,'handler_may_change_segment_bases_while_preserving_GPR_flags_DF':True,'conditional_composition':'Equal faulting EA/width/order and equal live handler inputs permit applying the same segment-remapping callback to both paths. Actual callback ownership, all aliases, concurrency and generated-code observers still need independent closure.','Windows_or_ISO_changes':False}
 (O/'banked-restart-contract.json').write_text(json.dumps(result,indent=2));print({k:v for k,v in result.items() if k not in ['examples']},flush=True)
if __name__=='__main__':main()
