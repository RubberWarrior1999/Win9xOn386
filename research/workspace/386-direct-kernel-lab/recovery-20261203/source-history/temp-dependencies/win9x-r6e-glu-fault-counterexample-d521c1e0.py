from pathlib import Path
import sys,json
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab/r6';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,unicorn
from unicorn.x86_const import *
r=json.loads((P/'graphics-selector/build.json').read_text())[0];p=pefile.PE(r['source']);results=[]
for at in [94200,94286]:
 old=p.get_data(at,6);assert old[:3]==bytes.fromhex('6bc003')and old[3:]==bytes.fromhex('03450c');new=bytes.fromhex('8d0440')+old[3:];states=[]
 for raw in [old,new]:
  u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);page=at&~4095;u.mem_map(page,8192);u.mem_write(at,raw);u.reg_write(UC_X86_REG_EAX,0x40000000);u.reg_write(UC_X86_REG_EBP,0x30000);u.reg_write(UC_X86_REG_EFLAGS,0x202);fault=[]
  def invalid(uc,kind,address,size,value,_):fault.append({'EIP':uc.reg_read(UC_X86_REG_EIP),'EAX':uc.reg_read(UC_X86_REG_EAX),'EFLAGS':uc.reg_read(UC_X86_REG_EFLAGS),'address':address,'size':size});return False
  u.hook_add(unicorn.UC_HOOK_MEM_INVALID,invalid)
  try:u.emu_start(at,at+len(raw),count=3)
  except unicorn.UcError:pass
  assert len(fault)==1;states.append(fault[0])
 assert states[0]['EIP']==states[1]['EIP']==at+3 and states[0]['EAX']==states[1]['EAX']and(states[0]['EFLAGS']^states[1]['EFLAGS'])&0x801
 results.append({'site_RVA':at,'original_bytes':old.hex(),'rejected_replacement':new.hex(),'original_fault':states[0],'replacement_fault':states[1],'reason':'ADD EAX,[EBP+0xC] can fault before its flag overwrite. The same EIP and EAX are insufficient: CF/OF differ after overflowing IMUL versus flag-preserving LEA.'})
(P/'GLU-rejected-fault-counterexamples.json').write_text(json.dumps({'counterexamples':results,'both_sites_withdrawn_from_R6e':True,'scope':'Concrete original GLU bytes under an unmapped operand page; no claim that normal Windows workloads necessarily crash.'},indent=2));print('Rejected GLU fault-context counterexamples confirmed',len(results),flush=True)
