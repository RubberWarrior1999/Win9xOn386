"""Adapt the tested Me registration/package harness to exact SE setup commands.

Only MSXML and MSJAVA registrations are attempted. XMLDSO4 uses SE's own
MSJAVA16.INF arguments (ending 4,26), and DAJAVA uses AXA.INF arguments.
"""
from pathlib import Path
import json
R=Path(__file__).resolve().parent
p=(R.parent/'winme-386-audit/build_registration_probe70.py').read_text()
p=p.replace("shellmode='--java-shell'in sys.argv","shellmode=True")
p=p.replace("root/'reports/install-386-v2/boot-failure'/('registration-shell-repair70'if shellmode else 'registration-repair70')","root/'reports/se-msxml-load-error/xml-java-repair'")
start=p.index('targets=[');end=p.index('\nif shellmode:targets.append',start)
inventory=json.loads((R/'reports/se-runtime-complete-audit/inventory.json').read_text())
targets=[('C:\\'+row['file'].replace('/','\\'))for row in inventory['files']if row.get('registration_export')and not row['file'].endswith('MSJAVA.DLL')]
assert len(targets)==11
p=p[:start]+'targets='+repr(targets)+p[end:]
start=p.index("javacases=[('JAVA:XMLDSO4'");end=p.index('\n javarecords=',start)
packages=[('JAVA:XMLDSO4',r'C:\WINDOWS\Java\classes\xmldso4.cab,0,0,0,0,4,26',['com\\ms\\xml\\'+s for s in ['dso','om','parser','util']]),('JAVA:DAJAVA',r'C:\WINDOWS\SYSTEM\dajava.cab,0,4,10,0610,0,14',['com\\ms\\dxmedia','com\\ms\\dxmedia\\rawcom']),('JAVA:IEJAVA',r'C:\WINDOWS\SYSTEM\iejava.cab,0,0,0,0,0,10',['com\\ms\\ie'])]
p=p[:start]+'javacases='+repr(packages)+p[end:]
p=p.replace('args[0]==0x700005','args[0]==0x700000+len(targets)-1').replace('list(range(6))','list(range(len(namespacetext)))')
p=p.replace("int(name[-1])==hrfail","int(name[len('register'):])==hrfail")
start=p.index('cases=[{}');end=p.index('\nfor case in cases:test',start)
p=p[:start]+"cases=[{}, *[{kind:i}for kind in ['loadfail','exportfail','hrfail']for i in range(len(targets))],{'olefail':True},*[{'keyfail':i}for i in range(len(namespacetext))],{'filefail':True}]"+p[end:]
p=p.replace('Sequential XMLDSO4 and DAJAVA after all COM registrations return S_OK','SE XMLDSO4, DAJAVA and IEJAVA after MSXML and MSJAVA registrations return S_OK')
p=p.replace('six namespaces verified','seven namespaces verified')
# Execute from the ordinary WIN.INI run entry, retaining the real Explorer
# shell. Only the post-registration f-string fragments change; do not alter
# shellmode's import-table layout or Java/registry instrumentation.
p=p.replace('shellmode=True','shellmode=True;restore_shell=False')
p='\n'.join(line.replace('if shellmode else','if restore_shell else') if line.strip().startswith('{') else line for line in p.splitlines())+'\n'
p=p.replace('restored==[True]and launched==[True]and disabled==[True]','not restored and not launched and not disabled')
p=p.replace('bool(disabled)==(shellmode or expected==0)','bool(disabled)==(expected==0)')
p=p.replace('assert restored==[True]and launched==[True]','assert not restored and not launched')
p=p.replace('Temporary SYSTEM.INI shell=C:\\\\REGFIX.EXE; restores Explorer.exe and clears WIN.INI run after logging, then launches Explorer','WIN.INI windows/run=C:\\\\REGFIX.EXE; Explorer shell retained, run cleared only after registration and package namespace checks succeed')
p=p.replace('Java shell repair mode','Java startup repair mode')
exec(compile(p,'SE XML and Java registration repair','exec'),{'__file__':str(R/'build_se_xml_java_repair.py')})
