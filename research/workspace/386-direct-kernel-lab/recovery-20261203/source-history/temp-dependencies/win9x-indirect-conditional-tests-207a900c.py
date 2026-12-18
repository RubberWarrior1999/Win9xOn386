from pathlib import Path
import json,struct,sys
source=Path(__file__).with_name('win9x-user-cpl3-tests.py');ns={'__file__':str(source)};exec(source.read_text().split('controls=[]')[0],ns);globals().update(ns)
O=P/'indirect-review';raw=json.loads((P/'user-cas-review/raw-user-CMPXCHG.json').read_text());cases=[]
for system,name,at in [('98se','msadds.dll',0x1298),('me','msado15.dll',0x1db68),('me','msadomd.dll',0xbe98),('me','msadox.dll',0xddfd),('me','msjro.dll',0x79b1)]:
 row=next(r for r in raw if r['system']==system and r['file']==name);p=lab.pefile.PE(row['source']);assert p.get_data(at,6)==bytes.fromhex('f00fb10e85c0');out=[]
 for old in [0,0x200100]:
  variants=[]
  for label in ['original conditional CAS','candidate unconditional XCHG']:
   c=CPU(p.get_memory_mapped_image());u=c.u;u.reg_write(UC_X86_REG_EAX,0);u.reg_write(UC_X86_REG_ECX,0x200200);u.reg_write(UC_X86_REG_ESI,0x200000);u.reg_write(UC_X86_REG_EFLAGS,0x202);u.mem_write(0x200000,struct.pack('<I',old))
   if label!='original conditional CAS':u.mem_write(BASE+at,bytes.fromhex('8bc18706'))
   u.emu_start(BASE+at,BASE+at+6,count=4);assert not c.events and u.reg_read(UC_X86_REG_CS)&3==3
   variants.append({'variant':label,'return_old':u.reg_read(UC_X86_REG_EAX),'memory':int.from_bytes(u.mem_read(0x200000,4),'little'),'ZF_after_original_TEST':bool(u.reg_read(UC_X86_REG_EFLAGS)&0x40)})
  assert variants[0]['return_old']==variants[1]['return_old']==old
  assert variants[0]['memory']==(0x200200 if old==0 else old)and variants[1]['memory']==0x200200
  out.append({'initial_memory':old,'outcomes':variants})
 cases.append({'system':system,'file':name,'source_sha256':row['sha256'],'CAS_rva':hex(at),'cases':out,'decision':'Preserve conditional install-if-zero. Same returned old value and following TEST flags do not make the unconditional memory write equivalent.'})
result={'CPL':3,'IOPL':0,'actual_sites':len(cases),'input_cases':10,'proposed_replacements_applied':0,'sites':cases,'scope':'Original CAS/TEST slices versus a deliberately naive same-size MOV/XCHG candidate in emulator memory. No Windows payload or ISO was modified.'}
(O/'conditional-CAS-tests.json').write_text(json.dumps(result,indent=2));print(json.dumps({'actual_sites':5,'CPL3_cases':10,'invalid_replacements_rejected':5}))
