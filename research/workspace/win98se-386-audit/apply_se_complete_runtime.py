"""Apply the verified SE recovery set sequentially with a full checkpoint."""
from pathlib import Path
import subprocess,sys,json
R=Path(__file__).resolve().parent
assert sys.argv[1:]==['--apply']
steps=['install_se_msxml_registration.py','apply_se_data_runtime_patches.py','apply_se_installed_msxml.py','apply_se_installed_msjava.py','apply_se_installed_sysdm.py']
for script in steps:
 print('Applying',script,flush=True);subprocess.run([sys.executable,str(R/script),'--apply'],check=True)
subprocess.run([sys.executable,str(R/'inspect_se_java_package_files.py')],check=True)
packages=json.loads((R/'reports/se-msxml-load-error/xml-java-repair/package-file-check.json').read_text())
expected={'WINDOWS/JAVA/CLASSES/XMLDSO4.CAB','WINDOWS/SYSTEM/DAJAVA.CAB','WINDOWS/SYSTEM/IEJAVA.CAB'}
assert len([x for x in packages['installed']if x['path']in expected])==3
if any(not x['present']for x in packages['installed']if x['path']in expected):
 subprocess.run([sys.executable,str(R/'restore_se_java_packages.py'),'--apply'],check=True)
print('Complete SE runtime recovery set written and read back. Guest verification remains pending.')
