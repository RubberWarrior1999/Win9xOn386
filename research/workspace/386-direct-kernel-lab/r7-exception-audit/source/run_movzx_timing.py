"""Own hidden 86Box calibration; never mutates NT4 profiles or OS disks."""
from pathlib import Path
import sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab'
code=(P/'r6/source/win9x-boolean-micro.py').read_text()
assert "O=P/'r6/boolean-timing'"in code
code=code.replace("O=P/'r6/boolean-timing'","O=P/'r7-exception-audit/movzx-timing'")
code=code.replace("and eax,0xffff;and eax,0xff;ret","xor ebx,ebx;mov bx,dx;and ebx,0xf;ret")
code=code.replace("and eax,0xff;ret","xor ebx,ebx;movzx ebx,dx;and ebx,0xf;ret")
code=code.replace("'mov eax,0x12345678'","'mov edx,0x76543210'").replace("'cmp eax,0x78'","'cmp ebx,0'")
code=code.replace('Incorrect Boolean result','Incorrect MOVZX result').replace('Boolean timing boot did not finish','MOVZX timing boot did not finish')
code=code.replace('Synthetic mask-combination calibration, not a substituted Windows site.','Same-boundary XOR EBX,EBX; MOV BX,DX versus MOVZX EBX,DX; AND EBX,0xf calibration. Both forms retain three instruction boundaries and byte lengths. Not a substituted Windows site or Windows speedup.')
for name in sys.argv[1:]or['386','dx2','dx4','am5x86']:
 sys.argv=[__file__,name]
 namespace={'__name__':'private_MOVZX_timing','__file__':__file__}
 exec(compile(code,'same-boundary-MOVZX-private-PIT-benchmark','exec'),namespace)
