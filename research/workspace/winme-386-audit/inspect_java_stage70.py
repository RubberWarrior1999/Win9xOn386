"""Read-only extraction of Java startup files from the diagnostic FAT16 disk."""
from pathlib import Path
import contextlib,io,json,hashlib
root=Path(__file__).resolve().parent
out=root/'reports/install-386-v2/boot-failure/java-stage70/installed'
s=(root/'extract_boot_files.py').read_text()
s=s.replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/java-stage70/installed'")
s=s.replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'")
s=s.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("if depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']:","if depth<10:")
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
s=s.replace(old,"['SYSTEM.DAT','USER.DAT','MSJAVA.DLL','MSOERT2.DLL','MSDASQL.DLL','MSDAPS.DLL','MSDATL2.DLL','STMGR.EXE','XMLDSO4.CAB','DAJAVA.CAB','JAVALOG.TXT','JAVA.INF','JVMSETUP.LOG','WIN.INI','WININIT.INI','FAULTLOG.TXT']")
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
j=json.loads((out.parent/'installed-files.json').read_text())
for path,items in j['listing'].items():
 if 'JAVA'in path:
  print(path,[(x['name'],x['size'])for x in items if x['name']not in ['.','..']])
for p in out.rglob('*'):
 if not p.is_file():continue
 if p.name.endswith('.DAT'):
  b=p.read_bytes();needle=b'xmldso4.cab';at=b.lower().find(needle)
  print(p.name,'size',len(b),'Java command present',at>=0)
  if at>=0:print('Context',repr(b[max(0,at-180):at+180]))
 elif p.name.endswith('.LOG')or p.name.endswith('.INI'):print(p.name,p.read_text(encoding='cp1252',errors='replace')[-2000:])
 else:print(p.relative_to(out),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
