"""Reduce ordinary wizard prompts; product key remains for the human user."""
from pathlib import Path
import json
from fat_image import FATImage
R=Path(__file__).resolve().parent;V=R/'vm70/Windows 98 SE - 386 - automatic detection';O=R/'reports/se-automatic-v1'
p=V/'boot.img';backup=O/'boot-before-batch.img';assert not backup.exists();backup.write_bytes(p.read_bytes());f=FATImage(p.read_bytes())
inf='\r\n'.join(['[BatchSetup]','Version=3.0 (32-bit)','[Version]','Signature="$CHICAGO$"','[Setup]','Express=0','InstallDir="C:\\WINDOWS"','InstallType=0','EBD=0','ShowEULA=0','TimeZone="Eastern"','Uninstall=0','[NameAndOrg]','Name=""','Org=""','Display=1','[System]','ComputerName="SE386"','Description="Windows 98 SE 386 experiment"',''])
auto='\r\n'.join(['@echo off','path=a:\\;r:\\win98','mscdex.exe /d:oemcd001 /l:r','set temp=c:\\','set tmp=c:\\','ver >c:\\bootlog.txt','copy a:\\msbatch.inf c:\\msbatch.inf >nul','echo STARTING WINDOWS 98 SE /NM /IS >>c:\\bootlog.txt','r:\\win98\\setup.exe /nm /is /ie c:\\msbatch.inf','echo SETUP RETURNED >>c:\\bootlog.txt',''])
f.write('MSBATCH.INF',inf.encode('ascii'));f.write('AUTOEXEC.BAT',auto.encode('ascii'));p.write_bytes(f.d);assert FATImage(p.read_bytes()).read('MSBATCH.INF')==inf.encode('ascii')
report=json.loads((O/'preparation.json').read_text());report.update({'batch_setup':True,'product_key_supplied':False,'setup_command':'R:\\WIN98\\SETUP.EXE /NM /IS /IE C:\\MSBATCH.INF'});(O/'preparation.json').write_text(json.dumps(report,indent=2));print('Batch configured; no product key supplied; VM must be stopped before running this preparation.')
