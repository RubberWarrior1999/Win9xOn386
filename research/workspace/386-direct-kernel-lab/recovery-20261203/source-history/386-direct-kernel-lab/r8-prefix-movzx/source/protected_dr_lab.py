"""Fresh private debug-enabled replay; previous evidence is left untouched."""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');s=(P/'r8-prefix-movzx/source/protected_exception_lab.py').read_text()
s=s.replace("D=O/'protected-lab'","D=O/'protected-lab-dr'")
assert 'cpu_use_dynarec = 0\\nfpu_type'in s
s=s.replace('cpu_use_dynarec = 0\\nfpu_type','cpu_use_dynarec = 0\\ncpu_debug_regs_486 = 1\\nfpu_type')
if len(sys.argv)>2 and sys.argv[2]=='rf':
 s=s.replace("D=O/'protected-lab-dr'","D=O/'protected-lab-dr-rf'")
 assert "'run_case:','cli'"in s
 s=s.replace("'run_case:','cli'","'run_case:','push 2','push 8','call make_iret','clear_resume_flag:','cli'")
 s=s.replace("c += ['fatal:'","c += ['make_iret:','iretd','fatal:'")
ns={'__name__':'private_debug_enabled_replay','__file__':__file__};exec(compile(s,'private-debug-enabled-replay','exec'),ns)
if sys.argv[1]=='build':
 assert not(ns['D']/'payload.bin').exists();ns['build']()
else:ns['run'](sys.argv[1])
