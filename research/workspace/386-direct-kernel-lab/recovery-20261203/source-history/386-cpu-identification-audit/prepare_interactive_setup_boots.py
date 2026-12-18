"""Prepare separate startup floppies with an editable blank identity page.

Never modify a mounted floppy or an installed guest disk.
"""
from pathlib import Path
import json,sys,hashlib,struct,re
R=Path(__file__).resolve().parent;H=R.parent;O=R/'setup-identity';O.mkdir(exist_ok=True)
sys.path.insert(0,str(H/'win98se-386-audit'));from fat_image import FATImage
inf='\r\n'.join(['[BatchSetup]','Version=3.0 (32-bit)','[Version]','Signature="$CHICAGO$"','[Setup]','Express=0','EBD=0','[NameAndOrg]','Name=""','Org=""','Display=1',''])
rows=[]
for system,source,cd in [('98fe',H/'win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7/boot.img','win98'),('98se',H/'win98se-386-audit/vm70/Windows 98 SE - 386 - automatic detection/boot.img','win98'),('me',H/'winme-386-audit/vm70/Me - 386 - boot diagnosis/boot.img','win9x')]:
 floppy=FATImage(source.read_bytes())
 def wipe_file_clusters(name):
  off=dict(floppy.files()).get(name)
  if off is None:return
  cluster=struct.unpack_from('<H',floppy.d,off+26)[0];seen=set();unit=floppy.spc*floppy.bps
  while 2<=cluster<floppy.count+2:
   assert cluster not in seen;seen.add(cluster);nxt=floppy.getfat(cluster);start=floppy.data+(cluster-2)*unit;floppy.d[start:start+unit]=bytes(unit);cluster=nxt
 wipe_file_clusters('MSBATCH.INF');wipe_file_clusters('AUTOEXEC.BAT')
 auto='\r\n'.join(['@echo off','path=a:\\;r:\\'+cd,'mscdex.exe /d:oemcd001 /l:r','set temp=c:\\','set tmp=c:\\','copy a:\\msbatch.inf c:\\msbatch.inf >nul','r:\\'+cd+'\\setup.exe /nm /is /ie c:\\msbatch.inf',''])
 floppy.write('MSBATCH.INF',inf.encode('ascii'));floppy.write('AUTOEXEC.BAT',auto.encode('ascii'))
 check=FATImage(floppy.d);assert check.read('MSBATCH.INF')==inf.encode('ascii');assert check.read('AUTOEXEC.BAT')==auto.encode('ascii')
 assert b'386 Test' not in floppy.d and b'Org="Lab"' not in floppy.d and not re.search(rb'[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}',bytes(floppy.d))
 target=O/('Windows-'+system+'-386-interactive-startup.img')
 if target.exists():assert target.read_bytes()==floppy.d
 else:target.write_bytes(floppy.d)
 rows.append({'system':system,'source_boot_image':str(source),'output_boot_image':str(target),'sha256':hashlib.sha256(floppy.d).hexdigest(),'bytes':len(floppy.d),'name_blank':True,'organization_blank':True,'NameAndOrg_Display':1,'Express':0,'product_key_present':False,'computer_name_prefill':False,'current_guest_disk_modified':False,'original_mounted_floppy_modified':False,'live_wizard_verified':False})
(O/'interactive-boot-media.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
