from pathlib import Path
import json,re,struct
source=Path(__file__).with_name('win9x-zero-cas-audit.py');ns={'__file__':str(source)};exec(source.read_text().split('direct=[];scanned=0')[0],ns);globals().update(ns)
modules=json.loads((P/'r3/kernel32-interlocked-audit.json').read_text())['Interlocked_import_consumers'];result=[]
for module in modules:
 if Path(module['file']).suffix.lower()not in ['.sys','.vxd','.pdr','.mpd']:continue
 if not any('CompareExchange'in i['name']for i in module['imports']):continue
 row=next(r for r in inventory if r['system']==module['system']and r['sha256']==module['sha256']);p=pefile.PE(row['path']);imports={i.address:i.name.decode()for d in p.DIRECTORY_ENTRY_IMPORT for i in d.imports if i.name and b'CompareExchange'in i.name};thunks={}
 for sec in p.sections:
  if not sec.Characteristics&0x20000000:continue
  b=sec.get_data()[:sec.Misc_VirtualSize]
  for m in re.finditer(rb'\xff\x25',b):
   at=m.start()
   if at+6<=len(b)and(ptr:=struct.unpack_from('<I',b,at+2)[0])in imports:thunks[sec.VirtualAddress+at]=imports[ptr]
 for sec in p.sections:
  if not sec.Characteristics&0x20000000:continue
  b=sec.get_data()[:sec.Misc_VirtualSize]
  for m in re.finditer(rb'\xff\x15|\xe8',b):
   pos=m.start();at=sec.VirtualAddress+pos;name=None;length=0
   if b[pos]==0xe8 and pos+5<=len(b):name=thunks.get(at+5+struct.unpack_from('<i',b,pos+1)[0]);length=5
   elif pos+6<=len(b):name=imports.get(struct.unpack_from('<I',b,pos+2)[0]);length=6
   if not name:continue
   ins,kind=prior(p,at);regs,mem,stack,proof=constants(ins);args=list(reversed(stack[-3:]))if len(stack)>=3 else[]
   result.append({'system':row['system'],'file':row['name'],'source_sha256':row['sha256'],'source':row['path'],'call_rva':hex(at),'API':name,'EDX_zero':regs.get('edx')==0,'EAX_zero':regs.get('eax')==0,'known_register_constants':{r:v for r,v in regs.items()if v is not None},'zero_proofs':proof,'last_three_pushes_pointer_desired_expected_if_stdcall':args,'loop':loop_for(p,at,length),'prior_decode_evidence':kind,'prior':[{'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str}for i in ins[-24:]],'note':'Calling convention must be matched to the actual NTKERN export; a register constant alone does not prove the exchange argument. A 64-bit CAS is never replaced by a 32-bit XCHG.'})
(O/'kernel-CompareExchange-calls.json').write_text(json.dumps(result,indent=2));print(json.dumps({'kernel_compareexchange_calls':len(result),'with_EDX_zero':sum(x['EDX_zero']for x in result),'with_retry_backedge':sum(x['loop']is not None for x in result)},indent=2))
