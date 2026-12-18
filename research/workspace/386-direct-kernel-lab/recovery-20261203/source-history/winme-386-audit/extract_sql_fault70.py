from pathlib import Path
import contextlib,io
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text().replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/regsvr32-sqloledb-live/installed'").replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'").replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("if depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']:","if depth<10:")
s=s.replace("['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']", "['SQLOLEDB.DLL','WIN.INI','SETUPLOG.TXT','FAULTLOG.TXT','REGFIX.EXE']")
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
for p in (root/'reports/install-386-v2/boot-failure/regsvr32-sqloledb-live/installed').rglob('SQLOLEDB.DLL'):print(p)
