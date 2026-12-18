from pathlib import Path
import sys
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
from keystone import Ks,KS_ARCH_X86,KS_MODE_16
root=Path(__file__).resolve().parent
k=Ks(KS_ARCH_X86,KS_MODE_16)
# Relocate to 0600, then load the experimental boot floppy into 7C00.
reloc=bytes.fromhex('fa31c08ed88ec08ed0bc007cfbbe007cbf0006b90001f3a5ea1d060000')
assert len(reloc)==29
code,_=k.asm('xor ax,ax;mov es,ax;mov bx,0x7c00;mov ax,0x0201;mov cx,1;xor dx,dx;int 0x13;jc failed; .byte 0xea,0x00,0x7c,0x00,0x00;failed:hlt;jmp failed',addr=0x61d)
with (root/'vm/original/disk.img').open('r+b') as f:f.write(reloc+bytes(code))
print('Disposable disk boot code written')
