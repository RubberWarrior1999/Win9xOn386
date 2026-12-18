"""Build the tested registration harness for one SE DLL only."""
from pathlib import Path
R=Path(__file__).resolve().parent
p=(R.parent/'winme-386-audit/build_registration_probe70.py').read_text()
start=p.index('targets=[');end=p.index('\nif shellmode:targets.append',start)
p=p[:start]+"targets=[r'C:\\WINDOWS\\SYSTEM\\MSXML.DLL']"+p[end:]
p=p.replace("root/'reports/install-386-v2/boot-failure'/('registration-shell-repair70'if shellmode else 'registration-repair70')","root/'reports/se-msxml-load-error/registration-probe'")
start=p.index('cases=[{}');end=p.index('\nif shellmode:cases.extend',start)
p=p[:start]+"cases=[{}, {'loadfail':0},{'exportfail':0},{'hrfail':0},{'olefail':True}]"+p[end:]
exec(compile(p,'SE single-DLL registration probe','exec'),{'__file__':str(R/'build_se_msxml_probe.py')})
