"""Read only the files needed to validate the current MSXML test boot."""
from pathlib import Path
import contextlib,io
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text().replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/after-msxml70/installed'").replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'")
s=s.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']", "['MSDOS.SYS','MSXML.DLL','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT','FAULTLOG.TXT','WININIT.INI','WININIT.LOG']")
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
p=root/'reports/install-386-v2/boot-failure/after-msxml70/installed'
for name in ['SETUPLOG.TXT','FAULTLOG.TXT']:
 path=p/name if (p/name).exists() else p/'WINDOWS'/name
 if not path.exists():continue
 lines=path.read_text(encoding='cp1252',errors='replace').splitlines()
 # Never output license/user fields from the early setup log.
 safe=[x for x in lines[-35:]if not any(y in x.lower()for y in ['productkey','product key','productid','product id','registeredowner','username','b6byc'])]
 print(name,'\n'+'\n'.join(safe))
