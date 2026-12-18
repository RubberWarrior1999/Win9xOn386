from pathlib import Path
import contextlib,io,struct,json,sys
root=Path(__file__).resolve().parent
s=(root/'extract_boot_files.py').read_text().replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/registration-repair70/latest'").replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'").replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("['IO.SYS','MSDOS.SYS','WIN.COM','VMM32.VXD','VMM.VXD','NTKERN.VXD','KRNL386.EXE','KERNEL32.DLL','SHLWAPI.DLL','SYSTEM.INI','BOOTLOG.TXT','BOOTLOG.PRV','SETUPLOG.TXT']", "['REGFIX.BIN','WIN.INI','SYSTEM.INI','SETUPLOG.TXT','FAULTLOG.TXT']")
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
out=root/'reports/install-386-v2/boot-failure/registration-repair70/latest';p=out/'REGFIX.BIN';results=[]
if p.exists():
 b=p.read_bytes()
 for at in range(0,len(b)-71,72):
  r=b[at:at+72];stage,value=struct.unpack_from('<II',r,64);results.append({'target':r[:64].split(b'\0')[0].decode('ascii',errors='replace'),'stage':stage,'result':hex(value)})
 latest={r['target']:r for r in results}
 print('REGISTRATION',json.dumps(list(latest.values())if '--brief'in sys.argv else results,indent=2))
 (out.parent/'registration-results.json').write_text(json.dumps(results,indent=2))
else:print('Registration probe has not run yet.')
for name in ['SYSTEM.INI','WIN.INI']:
 p=out/'WINDOWS'/name
 if p.exists():
  print(name,[line for line in p.read_text(encoding='cp1252',errors='replace').splitlines()if line.lower().startswith(('shell=','run=','load='))])
for name in ['SETUPLOG.TXT','FAULTLOG.TXT']:
 if '--brief'in sys.argv and name=='FAULTLOG.TXT':continue
 p=out/name if (out/name).exists()else out/'WINDOWS'/name
 if p.exists():
  lines=p.read_text(encoding='cp1252',errors='replace').splitlines()[-(6 if '--brief'in sys.argv else 16):]
  print(name,'\n'+'\n'.join(x for x in lines if not any(y in x.lower()for y in ['productkey','product key','productid','product id','username','b6byc'])))
