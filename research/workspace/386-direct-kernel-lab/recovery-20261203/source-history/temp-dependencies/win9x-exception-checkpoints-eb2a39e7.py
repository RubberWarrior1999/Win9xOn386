from pathlib import Path
import sys,json
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab/r6';sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')]
import unicorn,keystone
from unicorn.x86_const import *
K=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI,UC_X86_REG_EFLAGS,UC_X86_REG_EIP];NAMES=['eax','ecx','edx','ebx','esp','ebp','esi','edi','eflags','eip']
def fault_context(assembly,start=0x1000):
 raw=bytes(K.asm(assembly,addr=0x1000)[0]);u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);u.mem_map(0x1000,4096);u.mem_write(0x1000,raw);u.mem_map(0x8000,4096)
 for r,v in zip(REG[:-2],[0x12345678,0x11223344,0x55667788,0xabcdef01,0x8800,0x8820,0x77665544,0x20000]):u.reg_write(r,v)
 u.reg_write(UC_X86_REG_EFLAGS,0xad7);observed=[]
 def invalid(uc,access,address,size,value,_):observed.append({'memory_access':access,'address':address,'size':size,'state':dict(zip(NAMES,list(uc.reg_read_batch(REG))))});return False
 u.hook_add(unicorn.UC_HOOK_MEM_INVALID,invalid)
 try:u.emu_start(start,0x1000+len(raw),count=100)
 except unicorn.UcError:pass
 assert len(observed)==1;return {'bytes':raw.hex(),**observed[0]}
orig='bswap eax;mov eax,[edi];bswap eax';a=fault_context(orig);b=fault_context(orig,0x1002);assert a['state']['eip']==b['state']['eip']and a['state']['eax']!=b['state']['eax']
seq='xchg al,ah;rol eax,16;xchg al,ah';c=fault_context('pushfd;'+seq+';popfd;mov ebx,[edi];pushfd;'+seq+';popfd');d=fault_context('pushfd;'+seq+';mov ebx,[edi];'+seq+';popfd');assert c['state']['esp']!=d['state']['esp']
report={'tests':[{'case':'Removing a normally dead BSWAP before a faulting overwrite','original':a,'naive_removal':b,'reason_rejected':'Normal successful execution overwrites EAX, but the same faulting MOV at the same EIP exposes a different pre-fault EAX.'},{'case':'Sharing one PUSHFD/POPFD across a potentially faulting access','original':c,'naive_fusion':d,'reason_rejected':'A page-fault handler sees a different ESP and transient saved EFLAGS on the stack; final register equality does not repair this.'}],'counterexamples_confirmed':2,'binary_changes_applied':0,'scope':'Actual x86 execution in Unicorn with an unmapped operand page. These are rejection regression cases, not a complete model of every Win9x exception handler.'}
(P/'exception-checkpoints.json').write_text(json.dumps(report,indent=2));print('Exception counterexamples confirmed:',2)
