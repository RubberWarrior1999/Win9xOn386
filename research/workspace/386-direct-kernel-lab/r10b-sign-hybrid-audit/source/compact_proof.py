from lab import *
import random
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16
import unicorn.x86_const as X
old=['f7d8','6bc006','03f0'];new=['6bc0fa','03f0'];a=[bytes.fromhex(x)for x in old];b=[bytes.fromhex(x)for x in new];proof=S.compare(a,b,16,timeout_ms=20000);assert proof['equivalence']=='unsat'
regs=[getattr(X,'UC_X86_REG_'+r.upper())for r in S.A.REG];rng=random.Random(0x109c3)
def run(parts,values,flags):
 u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0x1000,4096);code=b''.join(parts);u.mem_write(0x1000,code)
 for r,v in zip(regs,values):u.reg_write(r,v)
 u.reg_write(X.UC_X86_REG_EFLAGS,flags);u.emu_start(0x1000,0x1000+len(code),count=8)
 return [u.reg_read(r)&0xffffffff for r in regs],u.reg_read(X.UC_X86_REG_EFLAGS)&0x8d5
for n in range(1024):
 values=[rng.getrandbits(32)for r in regs]
 if n<16:values[0]=(values[0]&0xffff0000)|[0,1,2,0x7fff,0x8000,0x8001,0xffff,0xfffa][n%8]
 flags=(rng.getrandbits(12)&0x8d5)|2;assert run(a,values,flags)==run(b,values,flags)
record={'id':'DIBENG-s1-09C3-IMUL-negative6','mode':16,'original_parts':old,'alternative_parts':new,'original_asm':['NEG AX','IMUL AX,AX,6','ADD SI,AX'],'alternative_asm':['IMUL AX,AX,-6','ADD SI,AX'],'bytes_original':7,'bytes_alternative':5,'gross_bytes_recovered':2,'certified_reusable_bytes':0,'full_GPR_flags_proof':proof,'independent_machine_pairs':1024,'proof_scope':'All eight full GPR parents and six final arithmetic flags. Final ADD overwrites IMUL undefined flags. No assumptions on AX/SI or upper halves.','instruction_boundaries_original':[0x9c3,0x9c5,0x9c8],'instruction_boundaries_alternative':[0x9c3,0x9c6],'integration_approved':False,'requires':['NE fixup-aware value/encoding audit','All interior entries and full block relayout; two leftover bytes cannot execute','Instruction-fetch/exception recovery and independent CPU cost selection']}
save('compact-proof.json',record);save('timing-input.json',{'distinct_sequences':[{'id':record['id'],'original_parts':old,'alternative_parts':new},{'id':'R10-ADD-LEA-control','original_parts':old,'alternative_parts':['f7d8','01c0','678d0440','03f0']}]});print('UNSAT all GPR/final flags; 1024 independent USE16 pairs passed',flush=True)
