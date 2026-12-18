"""Retry a faulting RET with a different kernel interrupt-stack page."""
from pathlib import Path
import sys,json
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');R8=P/'r8-prefix-movzx';s=(R8/'source/protected_exception_lab.py').read_text();s=s.replace("D=O/'protected-lab'","D=P/'r9-maximum-performance/return-fault-lab'")
s=s.replace('cpu_use_dynarec = 0\\nfpu_type','cpu_use_dynarec = 0\\ncpu_debug_regs_486 = 1\\nfpu_type')
s=s.replace("'run_case:','cli'","'run_case:','push 2','push 8','call make_iret','clear_resume_flag:','cli'").replace("c += ['fatal:'","c += ['make_iret:','iretd','fatal:'")
seeds=json.loads((R8/'lea-sequences/seed-proofs.json').read_text())['cases'];variants={r['name']:['33d2'+''.join(r['original']),'33d2'+''.join(r['alternative'])]for n,r in enumerate(seeds)if n in[0,1,3]};modes=[(family+'-'+title,n,family)for family in variants for title,n in [('TF',1),('execute-BP',2),('fetch-PF-TF',10),('RET-stack-PF',12)]]
a=s.index(' modes=');b=s.index('\n c=[',a);s=s[:a]+' modes='+repr(modes)+'\n variants={k:[bytes.fromhex(x)for x in v]for k,v in '+repr(variants)+'.items()}'+s[b:]
s=s.replace('padded=raw.ljust(8,','padded=raw.ljust(16,').replace('int.from_bytes(padded[4:],','int.from_bytes(padded[4:8],')
s=s.replace("f'mov byte ptr [{CODE+32}],0xc3'","f'mov dword ptr [{CODE+8}],{int.from_bytes(padded[8:12],\"little\")}',f'mov dword ptr [{CODE+12}],{int.from_bytes(padded[12:16],\"little\")}',f'mov byte ptr [{CODE+32}],0xc3'")
s=s.replace("f'mov ebx,{DATA}',f'mov ebp,0x23456789'","'mov ebx,0x1234ffff',f'mov ebp,0x23456789'")
s=s.replace('mov esp,0x90000','mov esp,0x90004')
needle="f'cmp dword ptr es:[{MAIL+8}],10','je use_tf'";assert needle in s;s=s.replace(needle,"f'cmp dword ptr es:[{MAIL+8}],12','je use_tf',"+needle)
needle="'keep_tf:',f'cmp dword ptr [{MAIL+8}],10'";assert needle in s
replacement="'keep_tf:',f'cmp dword ptr [{MAIL+8}],12','jne ret_page_done',f'mov eax,[esp+{ip}]',f'cmp eax,[{MAIL+24}]','jb ret_page_done',f'and dword ptr [{PT+(0x90000>>12)*4}],0xfffffffe',f'mov eax,{PD}','mov cr3,eax','ret_page_done:',f'cmp dword ptr [{MAIL+8}],10'";s=s.replace(needle,replacement)
needle="f'or dword ptr [{PTECROSS}],1'";assert needle in s;s=s.replace(needle,needle+",f'or dword ptr [{PT+(0x90000>>12)*4}],1'")
s=s.replace("f'add dword ptr [{MAIL+16}],80'","f'add dword ptr [{MAIL+16}],84'").replace("'<20I'","'<21I'").replace('j*80','j*84').replace("'GS'],'scope'","'GS','DR7'],'scope'")
ns={'__name__':'maximum_performance_return_fault_fixture','__file__':__file__};exec(compile(s,'maximum-performance-RET-recovery','exec'),ns);original=ns['record_gprs']
ns['PROFILES']['am5x86_160']=('am5x86',160000000,4,'486sp3c')
def with_dr7(*args,**kwargs):return original(*args,**kwargs)+['mov eax,dr7','mov [edi+80],eax']
ns['record_gprs']=with_dr7
if sys.argv[1]=='build':
 assert not(ns['D']/'payload.bin').exists();ns['build']()
else:ns['run'](sys.argv[1])
