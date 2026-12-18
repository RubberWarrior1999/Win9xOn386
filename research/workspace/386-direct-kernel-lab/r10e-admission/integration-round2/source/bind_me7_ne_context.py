"""Validate the next live USE16 context; quarantine the old full-ESP stack read."""
from pathlib import Path
import sys,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from checkpoint_view import fat_view
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import capstone as C
d=read('windows/me-apps-7/control-response-f4f3085640cb5de3.json');r=d['responses'][0];assert r==d['responses'][-1] and not r['cs_ar']&0x4000
live=bytes.fromhex(d['responses'][1]['data']);f=fat_view(E/'windows/me-apps-6')
try:raw=f.read('WINDOWS/SYSTEM/NETOS.DLL')
finally:f.close()
ne=parse(raw);sg=ne['segments'][0];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']];mask=set();relocs=[]
fix=raw[sg['file_start']+sg['file_body_size']:sg['file_end_including_fixups']]
for k in range(sg['fixup_count']):
 kind,flags,source,target,to=struct.unpack_from('<BBHHH',fix,2+8*k);width={0:1,2:2,3:4,5:2,11:6,13:4}[kind&15];seen=set()
 while source!=65535:
  assert source not in seen and source+width<=len(body);seen.add(source);overlap=set(range(source,source+width))&set(range(r['eip'],r['eip']+len(live)))
  if overlap:mask.update(i-r['eip']for i in overlap);relocs.append({'source':hex(source),'kind':kind,'flags':flags,'target':target,'target_offset':to})
  if flags&4:break
  source=struct.unpack_from('<H',body,source)[0]
different=[i for i in range(len(live))if i not in mask and live[i]!=body[r['eip']+i]]
bound=not different and len(live)-len(mask)>=32
stack32=bool(r['ss_ar']&0x4000);sp=r['esp']if stack32 else r['esp']&65535;actual=(r['ss_base']+sp)&0xffffffff;captured=int(d['commands'][2].split()[1]);valid=captured==actual
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_16);instructions=[{'offset':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for i in md.disasm(live,r['eip'])]
write('integration-round2/Me7-NE-context-owner-binding.json',{'UTC':now(),'UID':d['UID'],'CPU':'Cx486DLC40 control','PC':hex(r['eip']),'CS':hex(r['cs']),'CS_base':hex(r['cs_base']),'CS_limit':hex(r['cs_limit']),'module_candidate':'WINDOWS/SYSTEM/NETOS.DLL','module_bound':bound,'module_sha256':hashlib.sha256(raw).hexdigest(),'segment':1,'nonfixup_bytes':len(live)-len(mask),'nonfixup_mismatches':different,'live_bytes':live.hex(),'candidate_file_bytes':body[r['eip']:r['eip']+len(live)].hex(),'fixups':relocs,'instructions':instructions,'registers_stable_across_reads':True,'old_SP_capture_valid':valid,'old_SP_capture_address':hex(captured),'actual_SS_SP_address':hex(actual),'old_SP_capture_quarantined':not valid,'reason':'SS.D/B=0 uses SP, not full ESP. The128byte code read and low-BP read remain independently valid; no claim based on incorrect512byte SP read.','first_sample_MSASN1_then_a_distinct_USE16_context':True,'not_a_causal_or_deadlock_proof':True,'guest_changed':False})
print('NETOS candidate fingerprint',bound,'mismatched nonfixup bytes',len(different),'; full-ESP stack read quarantined; actualSS:SP',hex(actual))
