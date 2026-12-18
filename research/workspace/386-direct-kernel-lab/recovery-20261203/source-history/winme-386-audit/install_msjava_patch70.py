"""Use guarded same-size FAT installer for MSJAVA only."""
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'install_sql_and_probe70.py').read_text()
s=s.replace('disk-before-sqloledb-patch.img','disk-before-msjava-patch.img')
a=s.index('files=[');end=s.index('records=[]',a)
s=s[:a]+"files=[(['WINDOWS','SYSTEM','MSJAVA.DLL'],reports/'java-stage70/installed/WINDOWS/SYSTEM/MSJAVA.DLL',reports/'runtime-patch/MSJAVA-386.DLL')]\n"+s[end:]
s=s.replace('disk-sqloledb-patch.json','disk-msjava-patch.json')
exec(compile(s,str(__file__),'exec'))
