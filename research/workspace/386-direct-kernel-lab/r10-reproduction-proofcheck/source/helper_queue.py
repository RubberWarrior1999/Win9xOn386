"""Prioritize actual pending caller/helper spans without writing vendor files."""
from vm_support import P,O
from pathlib import Path
import json,hashlib
queue=[];already=[]
for r in json.loads((P/'r6/second-pass/xadd/build.json').read_text()):
 already.append({'system':r['system'],'module':'wbemcomn.dll','kind':'XADD','status':'Already reintegrated by R6; not new R10 savings.','source_evidence':str(P/'r6/second-pass/xadd/build.json')})
for r in json.loads((P/'r4/build.json').read_text()):
 if r['file']=='acpi.sys':
  already.append({'system':r['system'],'module':r['file'],'kind':'CMPXCHG','status':'Already reintegrated by R6; not new R10 savings.'});continue
 path=Path(r['output']);sha=hashlib.file_digest(path.open('rb'),'sha256').hexdigest();assert sha==r['output_sha256']
 for s in r['sites']:
  body=bytes.fromhex(s['fallback_hex'])[:-5];cap=s['resume']-s['head'];new=body
  # The helper starts PUSHFD; CLI; MOV old_value,[base]. Retain its one
  # operand read, segment, width, ordering and all remaining bytes.
  if cap==len(body)+1:
   assert body[:2]==bytes.fromhex('9cfa');opcode,modrm=body[2:4];assert opcode==0x8b and modrm>>6==0 and modrm&7 not in[4,5]
   new=body[:3]+bytes([modrm|0x40,0])+body[4:];assert len(new)==cap
  queue.append({'id':r['system']+'_'+r['file'].replace('.','_')+'_'+hex(s['head'])[2:],'system':r['system'],'module':r['file'],'helper_kind':'CMPXCHG','operation':s['operation'],'module_sha256':sha,'module_file':str(path),'source_start':s['head'],'source_end':s['resume'],'capacity':cap,'fallback_body_hex':body.hex(),'body_bytes':len(body),'same_size_candidate':len(new)==cap,'inline_payload_hex':new.hex()if len(new)==cap else None,'inline_payload_bytes':len(new)if len(new)==cap else None,'encoding':'disp8=0 on the existing first MOV memory read'if len(new)==cap else 'Does not fit; additional proved block optimization required.','bytes_reinvested':max(0,len(new)-len(body)),'potential_dispatch_edges_removed_per_call':3,'frequency':None,'measured_cycles_saved':None,'candidate_selector_padding':{'start':s['guard_rva']+97,'end':s['guard_rva']+128,'bytes':31,'certified_for_new_use':False},'remaining_gates':['Revalidate the existing UP/non-faulting ordinary RAM/IF-preservation contract for the actual caller.','Certify all references and permissions of this module\'s proposed initializer arena.','Implement and test shared load-time 386 selection, retaining on-disk native/failure routes.','Measure full old dispatch/helper versus inlined operation and obtain actual Ring0 caller frequencies.','Validate new fault contexts and Windows device/component behavior.'],'binary_modified':False,'integration_approved':False})
assert len(queue)==10 and sum(r['same_size_candidate']for r in queue)==6
out={'priority':['XADD','CMPXCHG','BSWAP'],'already_accounted_R6':already,'pending_CMPXCHG':queue,'pending_exact_fit_count':6,'exact_fit_modules':['me:ks.sys','me:nic1394.sys'],'known_padding_is_not_certified_space':True,'no_new_reintegrations_claimed':True,'BSWAP_after_CMPXCHG':'Prior R6 BSWAP bypasses remain occupied native/failure routes; old memory/fault counterexamples remain rejected. No space is borrowed from another module.'};(O/'helper-reintegration-queue.json').write_text(json.dumps(out,indent=2));print('Queue: 6 exact-fit CMPXCHG caller payloads, 4 over-capacity; XADD already accounted, BSWAP last',flush=True)
