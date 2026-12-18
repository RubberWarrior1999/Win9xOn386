"""Create a separate full-install test with a standard setup answer file."""
from pathlib import Path
import shutil,struct,sys
sys.path.insert(0,r'C:\Users\user\Downloads\win98se-386-audit')
sys.path.insert(0,r'C:\Users\user\Downloads\nt4-386-audit\tools\python')
from fat_image import FATImage
from keystone import Ks,KS_ARCH_X86,KS_MODE_16
root=Path(__file__).resolve().parent;src=root/'vm/setup-386-v1';vm=root/'vm/install-386-v1'
assert not vm.exists(),'Do not overwrite an existing installation test'
vm.mkdir();shutil.copytree(src/'nvr',vm/'nvr');shutil.copyfile(src/'disk.img',vm/'disk.img')
with (vm/'disk.img').open('r+b') as f:
 mbr=bytearray(f.read(512));start=struct.unpack_from('<I',mbr,454)[0];f.seek(start*512);b=f.read(512)
 bps=struct.unpack_from('<H',b,11)[0];res=struct.unpack_from('<H',b,14)[0];spf=struct.unpack_from('<H',b,22)[0];nfat=b[16];entries=struct.unpack_from('<H',b,17)[0]
 for i in range(nfat):f.seek((start+res+i*spf)*bps);f.write(b'\xf8\xff\xff\xff'+bytes(spf*bps-4))
 f.seek((start+res+nfat*spf)*bps);f.write(bytes(entries*32))
 # Initial VBR is a placeholder. After Setup writes a real system VBR, boot C.
 k=Ks(KS_ARCH_X86,KS_MODE_16)
 code,_=k.asm('''mov ax,0x0201;mov bx,0x7c00;mov cx,1;mov dx,0x0180;int 0x13;jc floppy;cmp word ptr [0x7c3e],0xf4fa;je floppy;mov dl,0x80;.byte 0xea,0x00,0x7c,0x00,0x00;floppy:mov bp,3;retry:xor ax,ax;xor dx,dx;int 0x13;xor ax,ax;mov es,ax;mov bx,0x7c00;mov ax,0x0201;mov cx,1;xor dx,dx;int 0x13;jnc success;dec bp;jnz retry;failed:hlt;jmp failed;success:.byte 0xea,0x00,0x7c,0x00,0x00''',addr=0x61d)
 reloc=bytes.fromhex('fa31c08ed88ec08ed0bc007cfbbe007cbf0006b90001f3a5ea1d060000')
 mbr[:446]=bytes(446);mbr[:len(reloc)+len(code)]=reloc+bytes(code);f.seek(0);f.write(mbr)
inf='''[BatchSetup]
Version=3.0 (32-bit)
SaveDate=10/05/26
[Version]
Signature="$CHICAGO$"
[Setup]
Express=0
InstallDir="C:\\WINDOWS"
InstallType=0
EBD=0
ShowEULA=0
TimeZone="Eastern"
Uninstall=0
[NameAndOrg]
Name=""
Org=""
Display=1
[System]
ComputerName="ME386"
Description="Windows Me 386 experiment"
'''.replace('\n','\r\n').encode('ascii')
floppy=FATImage((src/'boot.img').read_bytes());floppy.write('MSBATCH.INF',inf)
auto=b'@echo off\r\npath=a:\\;r:\\win9x\r\nmscdex.exe /d:oemcd001 /l:r\r\nset temp=c:\\\r\nset tmp=c:\\\r\nver >c:\\bootlog.txt\r\ncopy a:\\msbatch.inf c:\\msbatch.inf >nul\r\necho STARTING WINDOWS ME INSTALL /NM /IS >>c:\\bootlog.txt\r\nr:\\win9x\\setup.exe /nm /is /ie c:\\msbatch.inf\r\necho SETUP RETURNED >>c:\\bootlog.txt\r\n'
floppy.write('AUTOEXEC.BAT',auto);(vm/'boot.img').write_bytes(floppy.d)
cfg='\n'.join(line for line in (src/'86box.cfg').read_text().splitlines() if not line.startswith('uuid ='))+'\n';(vm/'86box.cfg').write_text(cfg)
(root/'reports/install-386-v1').mkdir(exist_ok=True)
(vm/'Start test.cmd').write_text('@echo off\r\n"C:\\Users\\user\\Downloads\\win98se-386-audit\\emulator\\86Box.exe" -P "'+str(vm)+'"\r\n')
print(vm)
