from pathlib import Path
import sys
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
from keystone import Ks,KS_ARCH_X86,KS_MODE_16
root=Path(__file__).resolve().parent
reloc=bytes.fromhex('fa31c08ed88ec08ed0bc007cfbbe007cbf0006b90001f3a5ea1d060000')
k=Ks(KS_ARCH_X86,KS_MODE_16)
code,_=k.asm('mov bp,3;retry:xor ax,ax;xor dx,dx;int 0x13;xor ax,ax;mov es,ax;mov bx,0x7c00;mov ax,0x0201;mov cx,1;xor dx,dx;int 0x13;jnc success;dec bp;jnz retry;failed:hlt;jmp failed;success: .byte 0xea,0x00,0x7c,0x00,0x00',addr=0x61d)
with (root/'vm/setup-386/disk.img').open('r+b') as f:f.write(reloc+bytes(code))
print('Test MBR now resets floppy and retries changed media')
