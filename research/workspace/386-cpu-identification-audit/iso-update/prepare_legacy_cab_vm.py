"""Independent DOS/386 extraction test using original FE/Me EXTRACT.EXE."""
from pathlib import Path
import sys,struct,json,hashlib,shutil,uuid
O=Path(__file__).resolve().parent;H=O.parents[1];V=O/'legacy-cab-vm';assert not V.exists();V.mkdir()
sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pycdlib
sys.path.insert(0,str(H/'win98se-386-audit'));from fat_image import FATImage
boot=FATImage((H/'win98se-386-audit/original/boot-floppy.img').read_bytes())
for name,off in boot.files():
 if name=='JO.SYS':boot.d[off]=229
boot.write('CONFIG.SYS',b'device=himem.sys /testmem:off\r\ndevice=oakcdrom.sys /D:oemcd001\r\nfiles=60\r\nbuffers=20\r\ndos=high\r\nstacks=9,256\r\nlastdrive=z\r\n')
rows=json.loads((O/'cabinet-build.json').read_text());cases=[];payloads=[]
for r in rows:
 for kind,key in [('ORIG','original_cab'),('PATCH','patched_cab')]:
  code=('FE' if r['system']=='98fe' else 'ME')+('SYS' if r['member']=='sysdm.cpl' else 'VMM')+('O' if kind=='ORIG' else 'P')
  name=code+'.CAB';payloads.append((Path(r[key]),'/'+name+';1'))
  expected=r['original_member_sha256'] if kind=='ORIG' else r['patched_member_sha256']
  cases.append({'id':code,'system':r['system'],'revision':kind,'member':r['member'],'cab_path':r[key],'expected_sha256':expected})
auto=['@echo off','path=a:\\','mscdex.exe /d:oemcd001 /l:r','set temp=c:\\','set tmp=c:\\','echo Legacy CAB extraction on 386 >c:\\AUDIT.LOG']
for c in cases:
 code=c['id'];tool='FEEXT.EXE' if c['system']=='98fe' else 'MEEXT.EXE';auto+=['md c:\\'+code,'echo BEGIN '+code+' >>c:\\AUDIT.LOG','r:\\'+tool+' /Y /L C:\\'+code+' R:\\'+code+'.CAB '+c['member']+' >>C:\\AUDIT.LOG','if errorlevel 1 echo ERROR '+code+' >>c:\\AUDIT.LOG','echo END '+code+' >>c:\\AUDIT.LOG']
auto+=['echo ALL TESTS FINISHED >>c:\\AUDIT.LOG','type c:\\AUDIT.LOG','echo DONE >c:\\DONE.TXT']
boot.write('AUTOEXEC.BAT',('\r\n'.join(auto)+'\r\n').encode('ascii'));(V/'boot.img').write_bytes(boot.d)
c=pycdlib.PyCdlib();c.new(interchange_level=3,vol_ident='LEGACY_CAB_TEST')
for p,n in payloads:c.add_file(str(p),iso_path=n)
c.add_file(str(O/'microsoft-validation/98fe-extract.exe'),iso_path='/FEEXT.EXE;1');c.add_file(str(O/'microsoft-validation/me-extract.exe'),iso_path='/MEEXT.EXE;1');c.write(str(V/'test.iso'));c.close()
cyl=65;sectors=cyl*16*63;start=63;total=sectors-start;spc=4;spf=64
def chs(lba):
 cyl,rem=divmod(lba,1008);head,sec=divmod(rem,63);return bytes([head,sec+1|((cyl>>8)<<6),cyl&255])
m=bytearray(512);m[:4]=b'\xfa\xf4\xeb\xfd';m[446:462]=struct.pack('<B3sB3sII',128,chs(start),6,chs(sectors-1),start,total);m[510:]=b'\x55\xaa'
b=bytearray(512);b[:11]=b'\xeb\x3c\x90MSWIN4.1';struct.pack_into('<HBHBHHBHHHII',b,11,512,spc,1,2,512,0,248,spf,63,16,start,total);b[36:39]=bytes([128,0,41]);struct.pack_into('<I',b,39,0x386fd100);b[43:62]=b'CAB AUDIT  '+b'FAT16   ';b[62:66]=b'\xfa\xf4\xeb\xfd';b[510:]=b'\x55\xaa'
with (V/'disk.img').open('wb') as f:
 f.truncate(sectors*512);f.seek(0);f.write(m);f.seek(start*512);f.write(b)
 for i in range(2):f.seek((start+1+i*spf)*512);f.write(b'\xf8\xff\xff\xff')
(V/'nvr').mkdir();n=bytearray((H/'nt4-386-audit/vm/original-386/nvr/asus386.nvr').read_bytes());n[0x12]=0xf0;n[0x19]=47;n[0x1a]=0;struct.pack_into('<H',n,0x1b,cyl);n[0x1d]=16;struct.pack_into('<H',n,0x1e,65535);n[0x20]=8;struct.pack_into('<H',n,0x21,cyl-1);n[0x23]=63;n[0x10]=0x40;n[0x2e:0x30]=(sum(n[0x10:0x2e])&65535).to_bytes(2,'big');(V/'nvr/asus386.nvr').write_bytes(n)
cfg=(H/'win98se-386-audit/vm70/Windows 98 SE - 386 - automatic detection/86box.cfg').read_text();cfg=cfg.replace('cpu_speed = 33333333','cpu_speed = 40000000').replace('cpu_family = i386dx','cpu_family = am386dx').replace('63, 16, 1024','63, 16, 65').replace('hdd_01_fn = disk.img','hdd_01_fn = '+(V/'disk.img').as_posix()).replace('fdd_01_fn = boot.img','fdd_01_fn = '+(V/'boot.img').as_posix());cfg='\n'.join(line for line in cfg.splitlines() if not line.startswith(('cdrom_01_image','uuid =')));cfg=cfg.replace('[General]','[General]\nuuid = '+str(uuid.uuid4())).replace('[Floppy and CD-ROM drives]','[Floppy and CD-ROM drives]\ncdrom_01_image_path = '+(V/'test.iso').as_posix());(V/'86box.cfg').write_text(cfg+'\n')
report={'CPU':'AMD 80386DX 40 MHz','test_scope':'DOS extraction using original FE and Me EXTRACT.EXE; not full Setup','cases':cases,'VM':str(V),'disk_MiB':sectors*512/1024**2,'other_guests_untouched':True,'completed':False};(O/'microsoft-validation/legacy-guest-preparation.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
