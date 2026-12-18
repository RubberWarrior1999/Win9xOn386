"""Read-only extraction from the current Me disk, retaining earlier evidence."""
from pathlib import Path
import contextlib,io,json,sys,hashlib
ROOT=Path(__file__).resolve().parents[3]
AUDIT=ROOT/'winme-386-audit';OUT=Path(__file__).resolve().parent
src=(AUDIT/'extract_boot_files.py').read_text()
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
targets=['SYSTEM.DAT','USER.DAT','SYSDM.CPL','WIN.INI','SYSTEM.INI','FAULTLOG.TXT','MSINFO32.EXE','MSISYS.OCX','HELPCTR.EXE','MSINFO.INF','WBEMCORE.LOG','MOFCOMP.LOG','WINMGMT.LOG','CIM.REP','WINMGMT.EXE','WBEMUPGD.DLL','KERNEL32.DLL','SHLWAPI.DLL','TCPIP.SYS','MSXML.DLL','MSDART32.DLL','ODBC32.DLL','SQLOLEDB.DLL','MTXDM.DLL','MSJAVA.DLL','MSOERT2.DLL','WBEMCORE.DLL','WBEMCOMN.DLL','FASTPROX.DLL','WMI.DLL','WMICORE.DLL','WBEMDISP.DLL','JSCRIPT.DLL','VBSCRIPT.DLL','MSHTML.DLL','HCSYS.DLL','HCAPPRES.DLL','MSHINFO.DLL','HCUPDATE.DLL','MFC40.DLL','MSVCRT40.DLL','OLE32.DLL','OLEAUT32.DLL','ADVAPI32.DLL','SHELL32.DLL']
code=src.replace("root / 'reports/install-386-v2/boot-failure/installed'",'Path('+repr(str(OUT/'installed'))+')').replace("root/'vm/install-386-v2/disk.img'","root/'vm70/Me - 386 - boot diagnosis/disk.img'").replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)').replace("depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']",'depth<10').replace(old,repr(targets))
code=code.replace(repr(targets),repr(targets+['PCHEALTH.INF','HELPCTR.INF','MSINFO.HTM','HCLITE.INF','CLASSES.DAT','MSINFO32.DLL','HCUPDATE.EXE','BRPINFO.DLL']))
with contextlib.redirect_stdout(io.StringIO()):exec(compile(code,str(AUDIT/'extract_boot_files.py'),'exec'),{'__file__':str(AUDIT/'extract_boot_files.py')})
sys.path.insert(0,str(AUDIT))
from read_creg70 import parse
selected=[]
for key,values in parse(OUT/'installed/WINDOWS/SYSTEM.DAT'):
    if not any(s in key.lower() for s in ['centralprocessor','app paths\\msinfo','app paths\\helpctr','classes\\hcp','microsoft\\wbem','pchealth','helpctr']):continue
    if 'categories' in key.lower():continue
    selected.append({'key':key,'values':[(n,t,d.rstrip(b'\0').decode('cp1252') if t==1 else d.hex()) for n,t,d in values]})
(OUT/'selected-registry.json').write_text(json.dumps(selected,indent=2))
files=json.loads((OUT/'installed-files.json').read_text())['extracted']
print('Extracted',len(files),'files')
for x in selected:
    if 'centralprocessor' in x['key'].lower() or 'classes\\hcp' in x['key'].lower():print(json.dumps(x))
for p in (OUT/'installed').rglob('*.LOG'):print(p.name,p.read_text(encoding='cp1252',errors='replace')[-1500:])
for p in (OUT/'installed').rglob('FAULTLOG.TXT'):print('FAULTLOG tail',p.read_text(encoding='cp1252',errors='replace')[-1600:])
