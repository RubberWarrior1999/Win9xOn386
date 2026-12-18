from pathlib import Path
import contextlib,io,json,collections
root=Path(__file__).resolve().parent
s=(root/'analyze_rundll32_fault70.py').read_text().replace('rundll32-kernel32-live','regsvr32-msdart-live')
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
j=json.loads((root/'reports/install-386-v2/boot-failure/regsvr32-msdart-live/exception-analysis.json').read_text())
print('EXCEPTIONS',collections.Counter((h['code'],h['pc'])for h in j['hits']))
for key in set((h['code'],h['pc'])for h in j['hits']):
 h=next(h for h in j['hits']if (h['code'],h['pc'])==key)
 print(h)
s=(root/'extract_boot_files.py').read_text().replace("'reports/install-386-v2/boot-failure/installed'","'reports/install-386-v2/boot-failure/regsvr32-msdart-live/installed'").replace("'vm/install-386-v2/disk.img'","'vm70/Me - 386 - boot diagnosis/disk.img'").replace('out.mkdir(exist_ok=True)','out.mkdir(parents=True,exist_ok=True)')
s=s.replace("'SETUPLOG.TXT'","'SETUPLOG.TXT','FAULTLOG.TXT','MSDART32.DLL'")
with contextlib.redirect_stdout(io.StringIO()):exec(compile(s,str(__file__),'exec'))
p=root/'reports/install-386-v2/boot-failure/regsvr32-msdart-live/installed'
for name in ['SETUPLOG.TXT','FAULTLOG.TXT']:
 f=p/name if (p/name).exists()else p/'WINDOWS'/name
 if f.exists():
  lines=f.read_text(encoding='cp1252',errors='replace').splitlines()[-24:]
  print(name,'\n'+'\n'.join(x for x in lines if not any(y in x.lower()for y in ['productkey','product key','productid','product id','username','b6byc'])))
