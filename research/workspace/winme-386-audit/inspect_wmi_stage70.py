from pathlib import Path
import contextlib,io,json,re,sys,hashlib
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text()
s=s.replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/wmi-stage70/installed'")
s=s.replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'")
s=s.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("if depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']:","if depth<10:")
names=['WBEMUPGD.DLL','WINMGMT.EXE','UPGRADE.IMP','WBEMCORE.LOG','WINMGMT.LOG','MOFCOMP.LOG','WBEMUPGD.LOG','CIM.REP','SETUP.LOG']
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
assert old in s;s=s.replace(old,repr(names))
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
out=root/'reports/install-386-v2/boot-failure/wmi-stage70/installed'
j=json.loads((out.parent/'installed-files.json').read_text())
for p in out.rglob('CIM.REP'):
 print('REPOSITORY',len(p.read_bytes()),hashlib.sha256(p.read_bytes()).hexdigest())
if '--brief'in sys.argv:
 for p in out.rglob('*.LOG'):print(p.name,p.read_text(encoding='cp1252',errors='replace')[-1200:])
 sys.exit()
for k,entries in j['listing'].items():
 if any(w in k.upper()for w in ['WBEM','REPOSITORY','LOG']):print(k,[(e['name'],e['size'])for e in entries])
for p in out.rglob('*.LOG'):print(p.name,p.read_text(encoding='cp1252',errors='replace')[-4000:])
for p in out.rglob('WBEMUPGD.DLL'):
 sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python');import pefile
 pe=pefile.PE(str(p));print('UPGRADE imports',[(e.dll.decode(),[i.name.decode()if i.name else i.ordinal for i in e.imports])for e in pe.DIRECTORY_ENTRY_IMPORT])
 print('UPGRADE strings',[x.decode(errors='replace')for x in re.findall(rb'[ -~]{8,}',p.read_bytes()) if any(w in x.lower()for w in [b'progress',b'upgrade',b'repository',b'winmgmt',b'log',b'timeout'])])
