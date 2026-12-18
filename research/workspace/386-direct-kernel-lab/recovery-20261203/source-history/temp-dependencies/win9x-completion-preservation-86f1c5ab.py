from pathlib import Path
import json,sys,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r4'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
proof=[];counts=[];total={'relocated_original_instructions':0,'original_loop_instructions':0,'selector_instructions':0,'fallback_instructions_including_exit_jump':0}
for r in json.loads((O/'build.json').read_text()):
 base=Path(r['baseline']).read_bytes();out=Path(r['output']).read_bytes();p=pefile.PE(data=base);q=pefile.PE(data=out);allowed=set();last=max(p.sections,key=lambda s:s.VirtualAddress)
 spans=[(last.get_file_offset()+8,4),(last.get_file_offset()+16,4),(last.get_file_offset()+36,4),(p.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),4),(p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),4),(p.OPTIONAL_HEADER.DATA_DIRECTORY[5].get_file_offset(),8)]
 for s in r['sites']:
  n=len(bytes.fromhex(s['original_span']));spans.append((p.get_offset_from_rva(s['head']),n))
  c={'system':r['system'],'file':r['file'],'head':hex(s['head']),'CAS_call':hex(s['call']),'operation':s['operation'],'relocated_original_instructions':len(list(md.disasm(bytes.fromhex(s['original_span']),s['head']))),'original_loop_instructions':len(list(md.disasm(bytes.fromhex(s['original_loop']),s['head']))),'selector_instructions':len(list(md.disasm(bytes.fromhex(s['guard_hex']),s['guard_rva']))),'fallback_instructions_including_exit_jump':len(list(md.disasm(bytes.fromhex(s['fallback_hex']),s['fallback_rva'])))}
  for k in total:total[k]+=c[k]
  counts.append(c)
 for a,n in spans:allowed.update(range(a,a+n))
 differences=[i for i in range(len(base))if base[i]!=out[i]];assert all(i in allowed for i in differences);assert len(out)>=len(base)and q.verify_checksum()
 for s in r['sites']:
  assert q.get_data(s['guard_rva'],len(bytes.fromhex(s['guard_hex'])))==bytes.fromhex(s['guard_hex'])
  assert q.get_data(s['fallback_rva'],len(bytes.fromhex(s['fallback_hex'])))==bytes.fromhex(s['fallback_hex'])
 proof.append({'system':r['system'],'file':r['file'],'baseline_sha256':hashlib.sha256(base).hexdigest(),'output_sha256':hashlib.sha256(out).hexdigest(),'earlier_bytes_changed':len(differences),'allowed_ranges':spans,'all_other_earlier_bytes_exact':True,'PE_checksum_valid':True})
(O/'binary-preservation.json').write_text(json.dumps(proof,indent=2));(O/'instruction-counts.json').write_text(json.dumps({'loops':len(counts),'files':len(proof),'native_LOCK_operations':{'SUB':6,'ADD':2,'OR':4,'AND':1},'totals':total,'sites':counts,'note':'Static counts. Thirteen caller loops bypass a shared NTKERN CAS helper on the 386. No claim that thirteen CMPXCHG opcode instances were removed; the original helper/opcodes and native loops remain for compatible CPUs.'},indent=2));print(json.dumps(total))

