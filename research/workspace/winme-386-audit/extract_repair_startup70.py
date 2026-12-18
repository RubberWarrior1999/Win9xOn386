from pathlib import Path
import contextlib,io
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text().replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/registration-repair70/installed'").replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'").replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("'SETUPLOG.TXT'","'SETUPLOG.TXT','WIN.INI','REGFIX.BIN','REGFIX.EXE'")
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
print((root/'reports/install-386-v2/boot-failure/registration-repair70/installed/WINDOWS/WIN.INI').read_text(encoding='cp1252'))
