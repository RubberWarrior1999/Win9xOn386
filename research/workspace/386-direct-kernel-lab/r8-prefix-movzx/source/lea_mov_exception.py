"""Three MOV families, same PCs/lengths, real debug/IDT and fetch faults."""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r8-prefix-movzx';s=(O/'source/protected_exception_lab.py').read_text()
s=s.replace("D=O/'protected-lab'","D=O/'lea-mov/exception-lab'")
s=s.replace('cpu_use_dynarec = 0\\nfpu_type','cpu_use_dynarec = 0\\ncpu_debug_regs_486 = 1\\nfpu_type')
s=s.replace("'run_case:','cli'","'run_case:','push 2','push 8','call make_iret','clear_resume_flag:','cli'")
s=s.replace("c += ['fatal:'","c += ['make_iret:','iretd','fatal:'")
a=s.index(' modes=');b=s.index('\n c=[',a)
variants={'absolute':['33d28d0578563412','33d2c7c078563412'],'register':['33d28d03','33d28bc3'],'zero-extension':['33d2678d07','33d20fb7c3']}
modes=[(family+'-'+title,n,family)for family in variants for title,n in [('TF',1),('execute-BP',2),('fetch-PF-TF',10)]]
s=s[:a]+' modes='+repr(modes)+'\n variants={k:[bytes.fromhex(x)for x in v]for k,v in '+repr(variants)+'.items()}'+s[b:]
assert "f'mov byte ptr [{CODE+32}],0xc3'"in s
s=s.replace("f'mov byte ptr [{CODE+32}],0xc3'","f'mov byte ptr [{CODE+8}],0xc3',f'mov byte ptr [{CODE+32}],0xc3'")
s=s.replace('int.from_bytes(padded[4:],','int.from_bytes(padded[4:8],')
s=s.replace("f'mov ebx,{DATA}',f'mov ebp,0x23456789'","'mov ebx,0x1234ffff',f'mov ebp,0x23456789'")
ns={'__name__':'private_LEA_MOV_exception_lab','__file__':__file__};exec(compile(s,'private-LEA-MOV-IDT-experiment','exec'),ns)
if sys.argv[1]=='build':
 assert not(ns['D']/'payload.bin').exists();ns['build']()
else:ns['run'](sys.argv[1])
