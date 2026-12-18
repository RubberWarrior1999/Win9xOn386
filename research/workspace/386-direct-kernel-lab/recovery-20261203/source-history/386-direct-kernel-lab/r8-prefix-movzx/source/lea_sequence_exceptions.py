"""Whole-sequence traces, with real RF/TF/DR6/DR7 and instruction-fetch PF."""
from pathlib import Path
import sys,json
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r8-prefix-movzx';s=(O/'source/protected_exception_lab.py').read_text()
s=s.replace("D=O/'protected-lab'","D=O/'lea-sequences/exception-lab'")
s=s.replace('cpu_use_dynarec = 0\\nfpu_type','cpu_use_dynarec = 0\\ncpu_debug_regs_486 = 1\\nfpu_type')
s=s.replace("'run_case:','cli'","'run_case:','push 2','push 8','call make_iret','clear_resume_flag:','cli'")
s=s.replace("c += ['fatal:'","c += ['make_iret:','iretd','fatal:'")
seeds=json.loads((O/'lea-sequences/seed-proofs.json').read_text())['cases'];variants={r['name']:['33d2'+''.join(r['original']),'33d2'+''.join(r['alternative'])]for r in seeds};modes=[(family+'-'+title,n,family)for family in variants for title,n in [('TF',1),('execute-BP',2),('fetch-PF-TF',10)]]
a=s.index(' modes=');b=s.index('\n c=[',a);s=s[:a]+' modes='+repr(modes)+'\n variants={k:[bytes.fromhex(x)for x in v]for k,v in '+repr(variants)+'.items()}'+s[b:]
s=s.replace('padded=raw.ljust(8,','padded=raw.ljust(16,').replace('int.from_bytes(padded[4:],','int.from_bytes(padded[4:8],')
s=s.replace("f'mov byte ptr [{CODE+32}],0xc3'","f'mov dword ptr [{CODE+8}],{int.from_bytes(padded[8:12],\"little\")}',f'mov dword ptr [{CODE+12}],{int.from_bytes(padded[12:16],\"little\")}',f'mov byte ptr [{CODE+32}],0xc3'")
s=s.replace("f'mov ebx,{DATA}',f'mov ebp,0x23456789'","'mov ebx,0x1234ffff',f'mov ebp,0x23456789'")
# Every record gets DR7 as its 21st DWORD. Buffer/event strides remain aligned.
s=s.replace("f'add dword ptr [{MAIL+16}],80'","f'add dword ptr [{MAIL+16}],84'")
s=s.replace("'<20I'","'<21I'").replace('j*80','j*84').replace("'GS'],'scope'","'GS','DR7'],'scope'")
ns={'__name__':'private_LEA_sequence_IDT_lab','__file__':__file__};exec(compile(s,'private-LEA-sequences-IDT','exec'),ns)
original=ns['record_gprs']
def with_dr7(*args,**kwargs):return original(*args,**kwargs)+['mov eax,dr7','mov [edi+80],eax']
ns['record_gprs']=with_dr7
if sys.argv[1]=='build':
 assert not(ns['D']/'payload.bin').exists();ns['build']()
else:ns['run'](sys.argv[1])
