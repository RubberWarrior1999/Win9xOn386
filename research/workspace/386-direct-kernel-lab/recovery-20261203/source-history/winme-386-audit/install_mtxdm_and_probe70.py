"""Install tested MTXDM patch and five-target probe on the stopped diagnostic disk."""
from pathlib import Path
p=Path(__file__).with_name('install_sql_and_probe70.py')
s=p.read_text()
s=s.replace('disk-before-sqloledb-patch.img','disk-before-mtxdm-patch.img')
s=s.replace("['PROGRA~1','COMMON~1','SYSTEM','OLEDB~1','SQLOLEDB.DLL']","['WINDOWS','SYSTEM','MTXDM.DLL']")
s=s.replace('regsvr32-sqloledb-live/installed/PROGRA~1/COMMON~1/SYSTEM/OLEDB~1/SQLOLEDB.DLL','regsvr32-mtxdm-live/installed/WINDOWS/SYSTEM/MTXDM.DLL')
s=s.replace('runtime-patch/SQLOLEDB-386.DLL','runtime-patch/MTXDM-386.DLL')
s=s.replace('regsvr32-sqloledb-live/installed/REGFIX.EXE','regsvr32-mtxdm-live/installed/REGFIX.EXE')
s=s.replace('disk-sqloledb-patch.json','disk-mtxdm-patch.json')
assert 'SQLOLEDB' not in s and 'sqloledb' not in s
exec(compile(s,str(p),'exec'))
