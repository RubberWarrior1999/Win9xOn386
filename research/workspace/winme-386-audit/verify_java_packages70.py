"""Read-only validation of live Java namespace registration and package ZIP contents."""
from pathlib import Path
import contextlib,io,json,zipfile
from read_creg70 import parse
root=Path(__file__).resolve().parent
out=root/'reports/install-386-v2/boot-failure/java-verification70/installed'
s=(root/'extract_boot_files.py').read_text()
s=s.replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/java-verification70/installed'")
s=s.replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'")
s=s.replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("if depth<3 and e['name'] in ['WINDOWS','SYSTEM','VMM32']:","if depth<10:")
old="['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']"
assert old in s
s=s.replace(old,"['SYSTEM.DAT','SYSTEM.INI','WIN.INI'] or (e['name'].endswith('.ZIP') and '/JAVA/' in path.upper())")
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
records=parse(out/'WINDOWS/SYSTEM.DAT')
prefix='\\HKLM\\SOFTWARE\\Microsoft\\Code Store Database\\Global Namespace\\Java Packages\\'
needed=['com\\ms\\xml\\'+n for n in ['dso','om','parser','util']]+['com\\ms\\dxmedia','com\\ms\\dxmedia\\rawcom']
results=[]
for ns in needed:
 matches=[v for k,v in records if k.lower().endswith((prefix+ns).lower()) or k.lower().endswith(('\\Java Packages\\'+ns).lower())]
 paths=[d.rstrip(b'\0').decode('cp1252') for values in matches for n,t,d in values if n.lower()=='path' and t==1]
 item={'namespace':ns,'paths':paths,'verified':False}
 if len(paths)==1:
  rel=paths[0].replace('\\','/').removeprefix('C:/').removeprefix('c:/')
  candidates=[p for p in out.rglob('*.ZIP') if str(p.relative_to(out)).replace('\\','/').lower()==rel.lower()]
  if len(candidates)==1:
   try:
    with zipfile.ZipFile(candidates[0]) as z:
     names=z.namelist();bad=z.testzip()
     package=ns.replace('\\','/')+'/'
     relevant=[n for n in names if n.lower().startswith(package.lower()) and n.lower().endswith('.class')]
     item.update(zip_entries=len(names),class_files=len(relevant),crc_failure=bad,verified=bad is None and len(relevant)>0)
   except zipfile.BadZipFile:item['error']='Bad ZIP'
 results.append(item)
(out.parent/'verification.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2));print('All six Java namespaces and package contents verified:',all(r['verified']for r in results))
