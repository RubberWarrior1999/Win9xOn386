from pathlib import Path
import contextlib, io, json, sys, re
sys.path.insert(0, r'C:\Users\user\Downloads\xp486-cpuid\tools\python')
import pefile
from read_creg70 import parse
root=Path(__file__).resolve().parent
src=(root/'extract_boot_files.py').read_text()
folder='reports/install-386-v2/boot-failure/msinfo-diagnosis70/installed'
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
targets=['MSINFO32.EXE','MSINFO.INF','SYSTEM.DAT','MSISYS.OCX','HELPCTR.EXE','MSINFO.DLL']
code=src.replace("'reports/install-386-v2/boot-failure/installed'",repr(folder)).replace("root/'vm/install-386-v2/disk.img'","root/'vm70/Me - 386 - boot diagnosis/disk.img'").replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)').replace("depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']",'depth<10').replace(old,repr(targets))
with contextlib.redirect_stdout(io.StringIO()):exec(compile(code,str(__file__),'exec'),{'__file__':str(__file__)})
out=root/folder
report={'files':json.loads((out.parent/'installed-files.json').read_text())['extracted'],'registry':[],'executables':[]}
for key,values in parse(out/'WINDOWS/SYSTEM.DAT'):
    if any(s in key.lower() for s in ['app paths\\msinfo32','shared tools\\msinfo','app paths\\helpctr']):
        if 'categories' in key.lower() or 'file filters' in key.lower():continue
        report['registry'].append({'key':key,'values':[(n,k,d.rstrip(b'\0').decode('cp1252') if k==1 else d.hex()) for n,k,d in values]})
for path in out.rglob('MSINFO32.EXE'):
    b=path.read_bytes();p=pefile.PE(data=b)
    strings=[m.group().decode('ascii') for m in re.finditer(rb'[\x20-\x7e]{6,}',b) if re.search(rb'helpctr|pchealth|msinfo|hcp:|system information|\.dll',m.group(),re.I)]
    imports={lib.dll.decode():[i.name.decode() if i.name else '#'+str(i.ordinal) for i in lib.imports] for lib in p.DIRECTORY_ENTRY_IMPORT}
    report['executables'].append({'path':str(path.relative_to(out)),'size':len(b),'entry':hex(p.OPTIONAL_HEADER.AddressOfEntryPoint),'base':hex(p.OPTIONAL_HEADER.ImageBase),'strings':strings,'imports':imports})
(out.parent/'inspection.json').write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
