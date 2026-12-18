"""Independent machine checks for every same-size generated encoding."""
from pathlib import Path
import sys,json,random,types
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import unicorn
from unicorn.x86_const import *
REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
DEBUG_ENABLED=False
RF_ISOLATED=False

def generated(catalogue=None,resultpath=None,trials=32):
 data=json.loads((catalogue or O/'lea67/formal-catalogue.json').read_text());rows=data.get('encodings',data.get('rows'));rng=random.Random(0x67386);count=0;ucache={}
 for row in rows:
  mode=row['mode'];uc=ucache.get(mode)
  if uc is None:
   uc=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32 if mode==32 else unicorn.UC_MODE_16);uc.mem_map(0x1000,0x1000,unicorn.UC_PROT_READ|unicorn.UC_PROT_EXEC);ucache[mode]=uc
  for trial in range(trials):
   vals=[rng.getrandbits(32)for r in REGS]
   if trial<4:vals=[([0,0xffff,0xffff0000,0xffffffff][trial])for r in REGS]
   flags=2|(rng.getrandbits(12)&0xcd5);out=[]
   for key in ['old','new']:
    raw=bytes.fromhex(row[key]if key in row else row['bytes']);uc.mem_write(0x1100,raw)
    for r,v in zip(REGS,vals):uc.reg_write(r,v)
    uc.reg_write(UC_X86_REG_EFLAGS,flags);uc.emu_start(0x1100,0x1100+len(raw),count=1)
    out.append([uc.reg_read(r)for r in REGS]+[uc.reg_read(UC_X86_REG_EFLAGS),uc.reg_read(UC_X86_REG_EIP)])
   # Short forms are research candidates; compare their defined state, then
   # check each own next EIP. They do not pass a same-boundary integration gate.
   assert out[0][:-1]==out[1][:-1],(row,vals,out)
   if row.get('same_size',True):assert out[0][-1]==out[1][-1]
   assert out[0][-1]==0x1100+len(bytes.fromhex(row['old']))
   count+=1
 report={'encoding_pairs':len(rows),'states_per_pair':trials,'paired_single_step_comparisons':count,'failures':0,'unicorn_version':unicorn.__version__,'all_eight_full_GPRs_EFLAGS_compared':True,'next_EIP_equal_for_same_size_pairs_only':True,'operand_memory':'Unmapped except instruction page; no operand memory access','scope':'Finite independent machine regression plus universal SMT lemmas. Single-instruction retirement and same-size next EIP checked; actual hardware/debug/fetch behavior tested separately in 86Box.'};(resultpath or O/'lea67/machine-checks.json').write_text(json.dumps(report,indent=2));print(report,flush=True)

def exception_lab(cpu=None):
 source=(O/'source/protected_exception_lab.py').read_text();source=source.replace("D=O/'protected-lab'","D=O/'lea67/exception-lab'")
 if DEBUG_ENABLED:
  source=source.replace("D=O/'lea67/exception-lab'","D=O/'lea67/exception-lab-dr'")
  assert 'cpu_use_dynarec = 0\\nfpu_type'in source
  source=source.replace('cpu_use_dynarec = 0\\nfpu_type','cpu_use_dynarec = 0\\ncpu_debug_regs_486 = 1\\nfpu_type')
 if RF_ISOLATED:
  source=source.replace("D=O/'lea67/exception-lab-dr'","D=O/'lea67/exception-lab-dr-rf'")
  assert "'run_case:','cli'"in source
  source=source.replace("'run_case:','cli'","'run_case:','push 2','push 8','call make_iret','clear_resume_flag:','cli'")
  source=source.replace("c += ['fatal:'","c += ['make_iret:','iretd','fatal:'")
 a=source.index(' modes=');b=source.index('\n c=[',a)
 source=source[:a]+" modes=[('LEA-TF',1,'reg'),('LEA-execute-BP',2,'reg'),('LEA-fetch-PF-TF',10,'reg')]\n variants={'reg':[bytes.fromhex('33d266678d00'),bytes.fromhex('33d2668d0433')]}"+source[b:]
 # Keep equal setup/common caller and the real IDT. Source upper halves nonzero.
 source=source.replace(f"f'mov ebx,{{DATA}}',f'mov ebp,0x23456789'", "'mov ebx,0x1234ffff',f'mov ebp,0x23456789'")
 ns={'__name__':'lea67_private_exception','__file__':__file__};exec(compile(source,'lea67-real-IDT-private-experiment','exec'),ns)
 if cpu is None:
  assert not(ns['D']/'payload.bin').exists(),'Preserve prior payload';ns['build']()
 else:ns['run'](cpu)

if __name__=='__main__':
 if len(sys.argv)>2 and sys.argv[2]=='dr':DEBUG_ENABLED=True
 if len(sys.argv)>2 and sys.argv[2]=='rf':DEBUG_ENABLED=True;RF_ISOLATED=True
 if len(sys.argv)==1:generated()
 elif sys.argv[1]=='build':exception_lab()
 else:exception_lab(sys.argv[1])
