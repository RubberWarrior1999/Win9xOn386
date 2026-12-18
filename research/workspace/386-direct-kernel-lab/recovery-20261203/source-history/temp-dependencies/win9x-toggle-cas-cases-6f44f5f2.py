from pathlib import Path
import json,sys,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'toggle-cas-review'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
inv=json.loads((P/'full-audit/instruction-candidates.json').read_text());records=[]
for system,name,start,call,end,decision in [
 ('98fe','acpi.sys',0x55d,0x59f,0x5b4,'NOT constructs masks / observes old cleared bits. Desired CAS value is old OR mask (mask also includes bit 31), not the complement of old.'),
 ('98se','acpi.sys',0x5d7,0x619,0x62e,'Same OR update as FE; nearby NOT is not the CAS transform.'),
 ('me','acpi.sys',0x5b5,0x5f7,0x60c,'Same OR update as FE; nearby NOT is not the CAS transform.'),
 ('me','nic1394.sys',0x6594,0x65aa,0x65ba,'NOT inverts the caller-supplied clear mask. Desired value is old AND NOT mask; the function returns the full old value. It does not invert the old memory word.'),
]:
 row=next(x for x in inv if x['system']==system and x['name']==name);p=pefile.PE(row['path']);digest=hashlib.sha256(Path(row['path']).read_bytes()).hexdigest();assert digest==row['sha256']
 ins=[{'rva':hex(i.address),'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str}for i in MD.disasm(p.get_data(start,end-start),start)]
 if name=='nic1394.sys':counter={'old':hex(0x12345678),'caller_mask':'0','original_desired':hex(0x12345678),'NOT_desired':hex(0xedcba987),'basis':'static operand-value counterexample, not a guest execution'}
 else:counter={'old':'0','effective_mask':'0x80000001','original_desired':'0x80000001','NOT_desired':'0xffffffff','BTC_bit31_desired':'0x80000000','basis':'static operand-value counterexample, not a guest execution'}
 records.append({'system':system,'file':name,'call_rva':hex(call),'source':row['path'],'sha256':digest,'instructions':ins,'decision':decision,'counterexample':counter,'Windows_changed':False})
(O/'nearby-NOT-decisions.json').write_text(json.dumps(records,indent=2))
# This is explicitly a shallow hint check of previously unresolved USE16
# contexts, not a new claim of instruction reachability or semantic proof.
ne=[];count=0
for row in inv:
 if row['format']!='NE':continue
 for site in row.get('sites',[]):
  if 'cmpxchg'not in site['instruction']:continue
  count+=1
  context=site.get('prior',[])+site.get('following',[])
  hints=[x for x in context if x['instruction'].split()[0]in ['not','btc']or x['instruction'].startswith('xor ')and any(s in x['instruction']for s in ['0xffff','-1'])]
  if hints:ne.append({'system':row['system'],'file':row['name'],'sha256':row['sha256'],'block':site['block'],'site':site['address'],'hints':hints,'decision':'unconfirmed raw neighborhood only; no replacement accepted'})
(O/'USE16-neighborhood-hints.json').write_text(json.dumps({'raw_CAS_contexts_examined':count,'hints':ne,'scope':'Existing short decoded neighborhoods only; unresolved instruction boundaries remain unresolved.'},indent=2))
print(json.dumps({'nearby_NOT_cases':len(records),'USE16_raw_contexts':count,'USE16_hints':len(ne)}))
