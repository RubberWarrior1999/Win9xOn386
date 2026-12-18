"""Prepare a DOS 7.1 floppy from the user's Win98 SE media for Me setup."""
from pathlib import Path
import sys,json,hashlib
sys.path.insert(0,r'C:\Users\user\Downloads\win98se-386-audit')
from fat_image import FATImage
root=Path(__file__).resolve().parent
src=root.parent/'win98se-386-audit/original/boot-floppy.img'
f=FATImage(src.read_bytes());tools=root/'boot-tools';tools.mkdir(exist_ok=True)
if '--extract-cab' in sys.argv:
 (tools/'EBD.CAB').write_bytes(f.read('EBD.CAB'));print('Extracted DOS boot tools cabinet');sys.exit()
f.write('CONFIG.SYS',b'device=himem.sys /testmem:off\r\ndevice=oakcdrom.sys /D:oemcd001\r\nfiles=60\r\nbuffers=20\r\ndos=high\r\nstacks=9,256\r\nlastdrive=z\r\n')
auto=b'@echo off\r\npath=a:\\;r:\\win9x\r\nmscdex.exe /d:oemcd001 /l:r\r\necho.\r\necho Windows Me CD-ROM should be drive R:\r\necho After preparing the guest hard disk, run:\r\necho R:\\WIN9X\\SETUP.EXE /NM /IS\r\necho The /NM switch does not establish 386 compatibility.\r\n'
f.write('AUTOEXEC.BAT',auto)
for name,off in list(f.files()):
 if name=='JO.SYS':f.d[off]=229
for name in ['FORMAT.COM','SYS.COM']:
 p=next(tools.glob(name.lower()),None) or next(tools.glob(name),None)
 if p:f.write(name,p.read_bytes())
out=root/'Windows Me - DOS boot floppy.img';out.write_bytes(f.d)
check=FATImage(out.read_bytes());assert check.read('AUTOEXEC.BAT')==auto
assert len(f.d)==1474560 and f.d[510:512]==b'\x55\xaa'
print('Created',out)
report={'source_boot_floppy_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'output_sha256':hashlib.sha256(f.d).hexdigest(),'files':[n for n,o in check.files()],'verified':'FAT file round-trip, size and boot signature only; not boot-tested in 86Box.'}
(root/'reports/boot-floppy.json').write_text(json.dumps(report,indent=2))
