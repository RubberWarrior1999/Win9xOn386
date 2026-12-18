"""Build and verify a loader that waits for IO.SYS before booting the HDD.

Preparation only: does not alter a running VM's disk.
"""
from pathlib import Path
import struct,sys,json
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
from keystone import Ks,KS_ARCH_X86,KS_MODE_16
from unicorn import Uc,UC_ARCH_X86,UC_MODE_16,UC_HOOK_INTR,UC_HOOK_CODE
from unicorn.x86_const import UC_X86_REG_AX,UC_X86_REG_BX,UC_X86_REG_CX,UC_X86_REG_DX,UC_X86_REG_ES,UC_X86_REG_EFLAGS
root=Path(__file__).resolve().parent;vm=root/'vm/install-386-v1';out=root/'reports/install-386-v1'
with (vm/'disk.img').open('rb') as f:
 original=f.read(512);start=struct.unpack_from('<I',original,454)[0];f.seek(start*512);vbr=f.read(512)
 bps=struct.unpack_from('<H',vbr,11)[0];res=struct.unpack_from('<H',vbr,14)[0];nf=vbr[16];spf=struct.unpack_from('<H',vbr,22)[0];entries=struct.unpack_from('<H',vbr,17)[0];heads=struct.unpack_from('<H',vbr,26)[0];spt=struct.unpack_from('<H',vbr,24)[0]
 rootsector=start+res+nf*spf
 cyl,rem=divmod(rootsector,heads*spt);head,sec=divmod(rem,spt)
 assert cyl==0 and entries==512 and bps==512 and spt==63 and heads==16
 # Read all 32 root-directory sectors to 0x8000, respecting the track boundary.
 first=min(32,spt-sec);second=32-first
 asm=f'''mov bx,0x8000;mov ax,{0x0200+first};mov cx,{sec+1};mov dx,{(head<<8)|0x80};int 0x13;jc floppy;'''
 if second:asm+=f'mov bx,{0x8000+first*512};mov ax,{0x0200+second};mov cx,1;mov dx,{((head+1)<<8)|0x80};int 0x13;jc floppy;'
 asm+='''mov si,0x8000;mov cx,512;entry:cmp byte ptr [si],0;je floppy;cmp byte ptr [si],0xe5;je next;cmp dword ptr [si],0x20204f49;jne next;cmp dword ptr [si+4],0x20202020;jne next;cmp word ptr [si+8],0x5953;jne next;cmp byte ptr [si+10],0x53;jne next;cmp dword ptr [si+28],0;je floppy;jmp harddisk;next:add si,32;loop entry;jmp floppy;harddisk:mov ax,0x0201;mov bx,0x7c00;mov cx,1;mov dx,0x0180;int 0x13;jc floppy;mov dl,0x80;.byte 0xea,0x00,0x7c,0x00,0x00;floppy:mov bp,3;retry:xor ax,ax;xor dx,dx;int 0x13;xor ax,ax;mov es,ax;mov bx,0x7c00;mov ax,0x0201;mov cx,1;xor dx,dx;int 0x13;jnc success;dec bp;jnz retry;failed:hlt;jmp failed;success:.byte 0xea,0x00,0x7c,0x00,0x00'''
 code,_=Ks(KS_ARCH_X86,KS_MODE_16).asm(asm,addr=0x61d)
 reloc=bytes.fromhex('fa31c08ed88ec08ed0bc007cfbbe007cbf0006b90001f3a5ea1d060000')
 patched=bytearray(original);patched[:446]=bytes(446);assert len(reloc)+len(code)<446;patched[:len(reloc)+len(code)]=reloc+bytes(code)
 assert patched[446:]==original[446:]
 results=[]
 for present in [False,True]:
  u=Uc(UC_ARCH_X86,UC_MODE_16);u.mem_map(0,0x100000);u.mem_write(0x7c00,bytes(patched));directory=bytearray(32*512)
  if present:
   directory[0:11]=b'IO      SYS';struct.pack_into('<I',directory,28,100000)
  selected=[]
  def intr(uc,number,data):
   assert number==0x13
   ax=uc.reg_read(UC_X86_REG_AX);dx=uc.reg_read(UC_X86_REG_DX);bx=uc.reg_read(UC_X86_REG_BX);cx=uc.reg_read(UC_X86_REG_CX)
   if ax>>8==2:
    n=ax&255;h=dx>>8;secno=(cx&63)-1;c=((cx>>8)|((cx&0xc0)<<2));lba=(c*heads+h)*spt+secno;addr=(uc.reg_read(UC_X86_REG_ES)<<4)+bx
    if dx&255==0x80 and rootsector<=lba<rootsector+32:uc.mem_write(addr,bytes(directory[(lba-rootsector)*512:(lba-rootsector+n)*512]))
    else:
     selected.append('HDD' if dx&255==0x80 else 'floppy');uc.mem_write(addr,b'\xf4'+bytes(n*512-1))
   uc.reg_write(UC_X86_REG_EFLAGS,uc.reg_read(UC_X86_REG_EFLAGS)&~1)
  def hook(uc,address,size,data):
   if address==0x7c00 and selected:uc.emu_stop()
  u.hook_add(UC_HOOK_INTR,intr);u.hook_add(UC_HOOK_CODE,hook);u.emu_start(0x7c00,0xffff,count=20000)
  expected='HDD' if present else 'floppy';assert selected==[expected],selected;results.append({'IO.SYS_present':present,'boot_target':selected[0],'passed':True})
 (out/'recovery-mbr-original.bin').write_bytes(original);(out/'recovery-mbr-patched.bin').write_bytes(patched)
 (out/'recovery-mbr-tests.json').write_text(json.dumps({'partition_table_preserved':True,'tests':results,'boot_code_bytes':len(reloc)+len(code)},indent=2))
 print(json.dumps(results));print('Prepared only; installation disk unchanged.')
