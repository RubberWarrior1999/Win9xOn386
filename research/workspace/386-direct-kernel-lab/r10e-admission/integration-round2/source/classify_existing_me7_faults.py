"""Classify existing qualified fault opcodes without treating native examples as admission."""
from pathlib import Path
import sys,gzip,struct,collections
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import capstone as C
meta=read('windows/me-apps-7/generated-objects.json');good=set()
for o in meta['objects']:
 r=read(f"windows/me-apps-7/objects/retirement-{o['index']:04}.json");f=read(f"windows/me-apps-7/objects/frequency-{o['index']:04}.json")
 if not(r['overflow']or f['overflow']or o['fetch_windows_mismatched']or o['fetches_outside_snapshot'])and sum(n for p,n in f['sites'])==r['retired']and r['pre_instruction_fetches']==r['retired']+r['aborted']+r['partial_REP']:good.add(o['index'])
counts=collections.Counter();examples=[];undecoded=[];excluded=0
for line in gzip.open(E/'windows/me-apps-7/full-generated-PF.jsonl.gz','rt'):
 r=json.loads(line)
 if r['object']not in good:excluded+=1;continue
 w=r['pre'];raw=struct.pack('<8I',*w[51:59]);md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32 if w[4]&0x40 else C.CS_MODE_16);ins=next(md.disasm(raw,w[5],count=1),None)
 if ins is None:undecoded.append(r['index']);continue
 key=(ins.mnemonic,ins.op_str,r['return_kind'],bool(r['retry_seen']and r['retry_ok']));counts[key]+=1
 if 'stos'in ins.mnemonic:examples.append({'PF':r['index'],'object':r['object'],'PC':hex(w[5]),'bytes':ins.bytes.hex(),'instruction':ins.mnemonic+' '+ins.op_str,'error':r['error'],'retry_seen':r['retry_seen'],'retry_ok':r['retry_ok']})
write('integration-round2/Me7-existing-qualified-fault-opcodes.json',{'UTC':now(),'workload':'Existing Me7 Cx486DLC control, native PnP/diagnostics; not a game trial','classified_faults':sum(counts.values()),'startup_unqualified_excluded':excluded,'undecoded':undecoded,'counts':[{'mnemonic':k[0],'operand':k[1],'return_kind':k[2],'retry_ok':k[3],'count':v}for k,v in counts.items()],'native_STOS_examples':examples,'no_new_candidates':True,'does_not_prove':['Applicability of these Me fault handlers to FE','Semantic equivalence for banked memory or MMIO','Admission of shifted generated code or template rewrites'],'Windows_admission':False})
print('Qualified faults:',sum(counts.values()),'nativeSTOS:',len(examples),'unqualified excluded:',excluded)
