"""Recompute source references; absence of known references is not closure."""
from pathlib import Path
import sys,json,pickle,hashlib,struct
from vm_support import P,O
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
from capstone import Cs,CS_ARCH_X86,CS_MODE_16,CS_OP_IMM
CS=Cs(CS_ARCH_X86,CS_MODE_16);CS.detail=True
hashes=['b7c0b676cd8c9960da4c53deae8de846d1251e9534ef4e4b2f05c988306dd2bd','ae52625fe0b381aa41d5f9f2bee7e11faef2320c9362183366a3e81923cf725c']
results=[]
for sha in hashes:
 d=pickle.loads((P/'r6/arithmetic/NE'/(sha+'.pickle')).read_bytes());start=0x2194;end=0x21a5;incoming=[];indirect=[];immediates=[]
 for(seg,off),(size,mn,op)in d['seen'].items():
  ins=next(CS.disasm(d['segments'][seg]['buffer'][off:off+size],off),None)
  if not ins:continue
  transfer=mn.startswith('j')or mn in ['call','lcall','ljmp','loop','loope','loopne']
  if transfer and seg==3 and ins.operands and ins.operands[-1].type!=CS_OP_IMM:indirect.append({'offset':hex(off),'instruction':mn+' '+op})
  for operand in ins.operands:
   if operand.type==CS_OP_IMM and start<=operand.imm<end:
    rec={'segment':seg,'offset':hex(off),'instruction':mn+' '+op,'value':hex(operand.imm)}
    (incoming if transfer and seg==3 else immediates).append(rec)
 fixes_in=[v for(seg,off),v in d['fix'].items()if seg==3 and start<=off<end]
 fixes_to=[v for v in d['fix'].values()if isinstance(v.get('target'),tuple)and v['target'][0]==3 and start<=v['target'][1]<end]
 entries=[{'ordinal':n,'offset':hex(a)}for n,(seg,a)in d['entries'].items()if seg==3 and start<=a<end]
 literals=[]
 for seg,rec in d['segments'].items():
  raw=rec['buffer']
  for value in [start,start+3,start+10,end]:
   needle=struct.pack('<H',value);at=raw.find(needle)
   while at>=0:
    owner=next(({'offset':hex(a),'instruction':str(i)}for(s,a),i in d['seen'].items()if s==seg and a<=at<a+i[0]),None)
    literals.append({'segment':seg,'offset':hex(at),'value':hex(value),'decoded_instruction_owner':owner});at=raw.find(needle,at+1)
 row={'source_sha256':sha,'systems':['98fe','98se']if sha==hashes[0]else['me'],'segment':3,'offset':'0x2194','function_export_ordinal':1,'function_entry':'0x20e7','source_segment_length':len(d['segments'][3]['buffer']),'original_hex':d['segments'][3]['buffer'][start:end].hex(),'original_instruction_offsets':['0x2194','0x2197','0x219e'],'compact_instruction_offsets':['0x2194','0x219a','0x219d'],'compact_fallthrough':'0x21a4','original_fallthrough':'0x21a5','relocation_sources_in_window':fixes_in,'relocation_targets_in_window':fixes_to,'declared_entries_in_window':entries,'direct_transfer_targets_in_window':incoming,'other_immediate_matches':immediates,'numeric_16bit_matches':literals,'indirect_transfers_in_segment':indirect,'source_reachability_warnings':d['warnings'],'jump_table_closure_inherited':False,'all_indirect_entries_closed':False,'compact_byte_usable_without_relayout':False,'compact_integration_approved':False,'required_for_compact':['Repack a closed region and rewrite every affected control-flow/code-pointer/relocation reference; do not execute old final 0xC0 byte.','Certify actual ownership/contiguity of the recovered byte; no cross-module pooling.','Preserve correct instruction-fetch fault recovery across changed boundaries.','Use independently selected CPU files or an initializer/load-time selector; retain native files.','Compare a patched Windows clone with identical original baseline, including graphics correctness.'],'exact17_variant':{'hex':'66c7c6000000e06621c66681fe000000c0','CMP_preserved_at':'0x219e','fallthrough_preserved_at':'0x21a5','bytes_recovered':0,'possible_fetch_argument':'For paragraph-aligned CS and valid segment extent, no page boundary can split either of the first two instructions; CMP retains its original start/end and complete input state. Actual loader alignment and the relevant exception paths still need certification.','not_a_global_exception_proof':True}}
 assert not fixes_in and not fixes_to and not entries and not incoming
 results.append(row)
(O/'DIBENG-2194-integration-audit.json').write_text(json.dumps({'modules':results,'policy':'Performance: final functional equivalence does not excuse extra faults, bad control-flow targets or incorrect recovery. Debugger trace equivalence is not mandatory.','new_vendor_binary_written':False,'ISOs_modified':False},indent=2))
print([(x['systems'],len(x['indirect_transfers_in_segment']),len(x['numeric_16bit_matches']))for x in results])
