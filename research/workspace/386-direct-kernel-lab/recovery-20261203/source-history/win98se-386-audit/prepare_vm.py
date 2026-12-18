from pathlib import Path
import struct,sys,shutil
from fat_image import FATImage
root=Path(__file__).resolve().parent
vm=root/'vm/original';vm.mkdir(parents=True,exist_ok=True)
app=root/'emulator';app.mkdir(exist_ok=True)
src=root.parent/'nt4-386-audit/emulator52'
for p in src.iterdir():
 if p.is_file() and p.suffix.lower() in ['.exe','.dll']:shutil.copy2(p,app/p.name)
if not (app/'roms').exists():shutil.copytree(src/'roms',app/'roms')
boot=FATImage((root/'original/boot-floppy.img').read_bytes())
boot.write('CONFIG.SYS',b'device=himem.sys /testmem:off\r\ndevice=oakcdrom.sys /D:oemcd001\r\nfiles=60\r\nbuffers=20\r\ndos=high\r\nstacks=9,256\r\nlastdrive=z\r\n')
boot.write('AUTOEXEC.BAT',b'@echo off\r\npath=a:\\;d:\\win98\r\nset temp=c:\\\r\nset tmp=c:\\\r\nmscdex.exe /d:oemcd001 /l:d\r\na:\\fdisk.exe /mbr\r\nd:\r\ncd \\win98\r\necho WIN98SE 386 BASELINE /NM\r\nsetup.exe /nm /is\r\n')
# Bypass the El Torito-specific JO.SYS startup so the floppy can boot directly.
for name,off in boot.files():
 if name=='JO.SYS':boot.d[off]=229
(vm/'boot.img').write_bytes(boot.d)
sectors=1024*16*63;start=63;total=sectors-start;spc=16;spf=256;rootsec=32
image=vm/'disk.img'
if not image.exists():
 with image.open('wb') as f:f.truncate(sectors*512)
 def chs(lba):
  cyl,rem=divmod(lba,16*63);head,sec=divmod(rem,63);return bytes([head,(sec+1)|((cyl>>8)<<6),cyl&255])
 mbr=bytearray(512);mbr[:4]=b'\xfa\xf4\xeb\xfd';mbr[446:462]=struct.pack('<B3sB3sII',128,chs(start),6,chs(sectors-1),start,total);mbr[510:]=b'\x55\xaa'
 b=bytearray(512);b[:11]=b'\xeb\x3c\x90MSWIN4.1';struct.pack_into('<HBHBHHBHHHII',b,11,512,spc,1,2,512,0,248,spf,63,16,start,total);b[36:39]=bytes([128,0,41]);struct.pack_into('<I',b,39,0x3869802);b[43:62]=b'WIN98 TEST '+b'FAT16   ';b[62:66]=b'\xfa\xf4\xeb\xfd';b[510:]=b'\x55\xaa'
 with image.open('r+b') as f:
  f.write(mbr);f.seek(start*512);f.write(b)
  for i in range(2):f.seek((start+1+i*spf)*512);f.write(b'\xf8\xff\xff\xff')
nvr=vm/'nvr';nvr.mkdir(exist_ok=True)
cmos=bytearray((root.parent/'nt4-386-audit/vm/original-386/nvr/asus386.nvr').read_bytes())
cmos[0x12]=0xf0;cmos[0x19]=47;cmos[0x1a]=0
struct.pack_into('<H',cmos,0x1b,1024);cmos[0x1d]=16;struct.pack_into('<H',cmos,0x1e,65535);cmos[0x20]=8;struct.pack_into('<H',cmos,0x21,1023);cmos[0x23]=63
cmos[0x10]=0x40 # A: 1.44 MB; no B:
cmos[0x2e:0x30]=(sum(cmos[0x10:0x2e])&65535).to_bytes(2,'big');(nvr/'asus386.nvr').write_bytes(cmos)
cfg=f'''[General]
confirm_exit = 0
sound_gain = -100
vid_renderer = qt_software

[Machine]
cpu_family = am386dx
cpu_multi = 1
cpu_speed = 40000000
cpu_use_dynarec = 0
fpu_type = 387
machine = asus386
mem_size = 32768
time_sync = disabled

[Video]
gfxcard = vga

[Input devices]
keyboard_type = keyboard_ps2
mouse_type = msserial

[Hard disks]
hdd_01_fn = {image.as_posix()}
hdd_01_ide_channel = 0:0
hdd_01_parameters = 63, 16, 1024, 0, ide
hdd_01_speed = ramdisk

[Floppy and CD-ROM drives]
fdd_01_type = 35_2hd
fdd_01_fn = {(vm/'boot.img').as_posix()}
fdd_02_type = none
cdrom_01_ide_channel = 1:0
cdrom_01_image_path = {(root.parent/'Windows 98 Second Edition.iso').as_posix()}
cdrom_01_parameters = 0, atapi
cdrom_01_speed = 24

[Storage controllers]
hdc_1 = ide_isa_2ch
'''
(vm/'86box.cfg').write_text(cfg)
print('Prepared',vm)
