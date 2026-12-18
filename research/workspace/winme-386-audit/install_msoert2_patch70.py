"""Install the tested experimental page-boundary workaround, stopped VM only."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'install_sql_and_probe70.py').read_text()
s=s.replace('disk-before-sqloledb-patch.img','disk-before-msoert2-page-boundary.img')
a=s.index('files=[');end=s.index('records=[]',a)
s=s[:a]+"files=[(['WINDOWS','SYSTEM','MSOERT2.DLL'],reports/'java-stage70/installed/WINDOWS/SYSTEM/MSOERT2.DLL',reports/'runtime-patch/MSOERT2-page-boundary.DLL')]\n"+s[end:]
s=s.replace('disk-sqloledb-patch.json','disk-msoert2-page-boundary-patch.json')
exec(compile(s,str(__file__),'exec'))
