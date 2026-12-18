from pathlib import Path
import contextlib,io
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text()
s=s.replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/post-setup-logs70/installed'")
s=s.replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'")
s=s.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("if depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']:","if depth<10:")
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
s=s.replace(old,repr(['SETUPAPI.LOG','WININIT.LOG','USERINIT.LOG','BOOTLOG.TXT','SFPLOG.TXT','SYSTEM.CAT']))
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
out=root/'reports/install-386-v2/boot-failure/post-setup-logs70/installed'
for p in out.rglob('*'):
 if not p.is_file()or p.suffix.upper()=='.CAT':continue
 print(p.name,len(p.read_bytes()))
 for x in p.read_text(encoding='cp1252',errors='replace').splitlines()[-25:]:
  if not any(y in x.lower()for y in ['productkey','product key','productid','product id','username','b6byc']):print(x)
