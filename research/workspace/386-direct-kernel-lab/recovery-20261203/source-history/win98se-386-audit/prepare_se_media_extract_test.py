"""Isolated DOS/386 test of CAB members in the actual complete ISO."""
from pathlib import Path
import sys,json,hashlib,uuid,shutil,re
R=Path(__file__).resolve().parent;H=R.parent;O=R/'reports/se-runtime-media';V=O/'dos-extract-vm';assert not V.exists();V.mkdir()
from fat_image import FATImage
media=json.loads((O/'iso-build-v3.json').read_text());assert Path(media['output_iso']).is_file()
build=json.loads((O/'cabinet-build.json').read_text());targets={}
for chain in build['chains']:
 for e in chain['members']:
  if e['patched']:targets[e['name'].lower()]={'member':e['name'],'cab':e['cab'],'expected_sha256':e['expected_sha256']}
for e in json.loads((R/'reports/se-msxml-load-error/xml-java-repair/package-restore.json').read_text())['packages']:
 name=Path(e['guest_path']).name.lower();targets[name]={'member':name,'cab':'WIN98_60.CAB'if name=='dajava.cab'else'WIN98_22.CAB','expected_sha256':e['sha256']}
cases=[{'id':'SE'+str(i).zfill(2),**x}for i,x in enumerate(targets.values())];assert len(cases)==13
boot=FATImage((R/'original/boot-floppy.img').read_bytes())
for name,off in boot.files():
 if name=='JO.SYS':boot.d[off]=229
boot.write('CONFIG.SYS',b'device=himem.sys /testmem:off\r\ndevice=oakcdrom.sys /D:oemcd001\r\nfiles=60\r\nbuffers=20\r\ndos=high\r\nstacks=9,256\r\nlastdrive=z\r\n')
auto=['@echo off','path=a:\\','mscdex.exe /d:oemcd001 /l:r','set temp=c:\\','set tmp=c:\\','echo SE v3 original extractor tests >c:\\SEAUDIT.LOG']
for x in cases:
 auto+=['md c:\\'+x['id'],'echo BEGIN '+x['id']+' >>c:\\SEAUDIT.LOG',f'r:\\win98\\extract.exe /A /Y /L C:\\{x["id"]} R:\\WIN98\\{x["cab"]} {x["member"]} >>C:\\SEAUDIT.LOG','if errorlevel 1 echo ERROR '+x['id']+' >>c:\\SEAUDIT.LOG','echo END '+x['id']+' >>c:\\SEAUDIT.LOG']
auto+=['echo DONE >c:\\SEDONE.TXT','type c:\\SEAUDIT.LOG']
boot.write('AUTOEXEC.BAT',('\r\n'.join(auto)+'\r\n').encode('ascii'));(V/'boot.img').write_bytes(boot.d)
old=H/'386-cpu-identification-audit/iso-update/legacy-cab-vm'
shutil.copyfile(old/'disk.img',V/'disk.img');shutil.copytree(old/'nvr',V/'nvr')
cfg=(old/'86box.cfg').read_text();cfg=re.sub(r'^uuid = .*$', 'uuid = '+str(uuid.uuid4()),cfg,flags=re.M)
cfg=re.sub(r'^cdrom_01_image_path = .*$', 'cdrom_01_image_path = '+Path(media['output_iso']).as_posix(),cfg,flags=re.M)
(V/'86box.cfg').write_text(cfg)
report={'VM':str(V),'ISO':media['output_iso'],'ISO_sha256':media['output_sha256'],'CPU':'AMD 80386DX 40 MHz, 32 MiB, dynarec disabled','extractor':'Original Windows 98 SE WIN98/EXTRACT.EXE','extractor_sha256':hashlib.sha256((R/'original/WIN98/EXTRACT.EXE').read_bytes()).hexdigest(),'cases':cases,'other_guests_untouched':True,'completed':False}
(O/'DOS-extraction-preparation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
