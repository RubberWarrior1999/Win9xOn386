"""Create an isolated, disposable FAT16 disk and automatic setup-start test."""
from pathlib import Path
import sys,shutil,struct
sys.path.insert(0,r'C:\Users\user\Downloads\win98se-386-audit')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
from fat_image import FATImage
from keystone import Ks,KS_ARCH_X86,KS_MODE_16
root=Path(__file__).resolve().parent;vm=root/'vm/setup-386';vm.mkdir(parents=True,exist_ok=True)
f=FATImage((root/'Windows Me - DOS boot floppy.img').read_bytes())
auto=b'@echo off\r\npath=a:\\;r:\\win9x\r\nmscdex.exe /d:oemcd001 /l:r\r\nset temp=c:\\\r\nset tmp=c:\\\r\nver >c:\\bootlog.txt\r\necho CD ACCESS TEST >>c:\\bootlog.txt\r\ndir r:\\win9x\\w9xsetup.bin >>c:\\bootlog.txt\r\necho SETUP START /NM /IS >>c:\\bootlog.txt\r\necho STARTING WINDOWS ME SETUP ON 386\r\nr:\\win9x\\setup.exe /nm /is\r\necho SETUP RETURNED >>c:\\bootlog.txt\r\necho SETUP RETURNED TO DOS\r\n'
f.write('AUTOEXEC.BAT',auto);(vm/'boot.img').write_bytes(f.d)
sectors=1024*16*63;start=63;total=sectors-start;spf=256;spc=16;image=vm/'disk.img'
assert not image.exists(),'Do not overwrite an existing test disk'
with image.open('wb') as handle:handle.truncate(sectors*512)
def chs(lba):
 cyl,rem=divmod(lba,16*63);head,sec=divmod(rem,63);return bytes([head,(sec+1)|((cyl>>8)<<6),cyl&255])
mbr=bytearray(512);reloc=bytes.fromhex('fa31c08ed88ec08ed0bc007cfbbe007cbf0006b90001f3a5ea1d060000')
k=Ks(KS_ARCH_X86,KS_MODE_16);code,_=k.asm('xor ax,ax;mov es,ax;mov bx,0x7c00;mov ax,0x0201;mov cx,1;xor dx,dx;int 0x13;jc failed; .byte 0xea,0x00,0x7c,0x00,0x00;failed:hlt;jmp failed',addr=0x61d)
mbr[:len(reloc)+len(code)]=reloc+bytes(code)
mbr[446:462]=struct.pack('<B3sB3sII',128,chs(start),6,chs(sectors-1),start,total);mbr[510:]=b'\x55\xaa'
b=bytearray(512);b[:11]=b'\xeb\x3c\x90MSWIN4.1';struct.pack_into('<HBHBHHBHHHII',b,11,512,spc,1,2,512,0,248,spf,63,16,start,total);b[36:39]=bytes([128,0,41]);struct.pack_into('<I',b,39,0x3869803);b[43:62]=b'ME TEST    '+b'FAT16   ';b[62:66]=b'\xfa\xf4\xeb\xfd';b[510:]=b'\x55\xaa'
with image.open('r+b') as handle:
 handle.write(mbr);handle.seek(start*512);handle.write(b)
 for i in range(2):handle.seek((start+1+i*spf)*512);handle.write(b'\xf8\xff\xff\xff')
nvr=vm/'nvr';nvr.mkdir(exist_ok=True);c=bytearray((root/'vm/boot-386/nvr/asus386.nvr').read_bytes())
c[0x12]=0xf0;c[0x19]=47;c[0x1a]=0
struct.pack_into('<H',c,0x1b,1024);c[0x1d]=16;struct.pack_into('<H',c,0x1e,65535);c[0x20]=8;struct.pack_into('<H',c,0x21,1023);c[0x23]=63
c[0x2e:0x30]=(sum(c[0x10:0x2e])&65535).to_bytes(2,'big');(nvr/'asus386.nvr').write_bytes(c)
cfg=(root/'vm/boot-386/86box.cfg').read_text().replace('boot.img',(vm/'boot.img').as_posix())
cfg+='\n[Hard disks]\nhdd_01_fn = '+image.as_posix()+'\nhdd_01_ide_channel = 0:0\nhdd_01_parameters = 63, 16, 1024, 0, ide\nhdd_01_speed = ramdisk\n'
(vm/'86box.cfg').write_text(cfg)
print('Prepared',vm)
