from pathlib import Path
import sys,json,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'user-cas-review';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);records=[];bad=[];kernels=[]
for release,path in [('v2',R/'386-cpuid-dispatch-v2/PE-build.json'),('R2',P/'r2/PE/build.json'),('R3',P/'r3/PE/build.json')]:
 for row in json.loads(path.read_text()):
  kernel=Path(row['file']).suffix.lower()in ['.sys','.vxd','.pdr','.mpd'];blocks=[]
  for site in row['sites']:
   for field in ['guard_hex','fallback_copy_hex']:
    if site.get(field):blocks.append((field,site.get('guard_rva',0)if field=='guard_hex'else site['fallback_rva'],site[field]))
  for change in row.get('new_changes',[]):
   if change.get('fallback_hex'):blocks.append(('fallback_hex',change.get('fallback',0),change['fallback_hex']))
  n=0;priv=[]
  for kind,at,data in blocks:
   b=bytes.fromhex(data);ins=list(md.disasm(b,at));assert sum(i.size for i in ins)==len(b),(row['file'],kind)
   n+=len(ins)
   for i in ins:
    if i.mnemonic in ['cli','sti','hlt']:priv.append({'block':kind,'instruction':i.mnemonic,'at':hex(i.address)})
  rec={'release':release,'system':row['system'],'file':row['file'],'explicit_code_blocks':len(blocks),'decoded_instructions':n,'privileged':priv}
  if kernel:kernels.append(rec)
  else:
   records.append(rec)
   if priv:bad.append(rec)
assert not bad,bad
result={'status':'passed','user_explicit_code_blocks':sum(r['explicit_code_blocks']for r in records),'user_decoded_instructions':sum(r['decoded_instructions']for r in records),'user_records':records,'kernel_privileged_blocks':[r for r in kernels if r['privileged']],
 'scope':'Disassembled explicit generated PE guards, fallback-copy bytes and R2/R3 fallback byte manifests. No raw FA/FB byte search. Empty v2 fallback-copy fields refer to older runtime helpers and are not counted as audited helper bodies here. MTXDM.DLL is treated as user code despite Subsystem=NATIVE. NE and LE code bodies are outside this particular manifest check.'}
(O/'privilege-audit.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:result[k]for k in ['status','user_explicit_code_blocks','user_decoded_instructions']}))
