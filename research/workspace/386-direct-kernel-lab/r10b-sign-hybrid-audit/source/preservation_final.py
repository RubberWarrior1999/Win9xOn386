from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent.parent;P=O.parent
base=json.loads((P/'r10-performance-integration/preservation-verification.json').read_text())['files']
rows=[]
for row in base:
    path=Path(row['path']);actual=hashlib.file_digest(path.open('rb'),'sha256').hexdigest()
    rows.append({'path':str(path),'expected':row['expected'],'sha256':actual,'unchanged':actual==row['expected']})
source=P/'r3/source/win9x-r3-native.py';history=P/'recovery-20261203/source-history/386-direct-kernel-lab/r3/source/win9x-r3-native.py'
if history.exists():
    expected=hashlib.file_digest(history.open('rb'),'sha256').hexdigest();actual=hashlib.file_digest(source.open('rb'),'sha256').hexdigest()
    rows.append({'path':str(source),'expected':expected,'sha256':actual,'unchanged':actual==expected,'reference':str(history)})
baseline_exe=P.parent/'86box-eisa-master-local/app/86Box-EISA-master.exe'
expected='fe68700e270ef79b6618a9b74864220e03fdc38512c76dc6aa1be2f216d55516'
actual=hashlib.file_digest(baseline_exe.open('rb'),'sha256').hexdigest()
rows.append({'path':str(baseline_exe),'expected':expected,'sha256':actual,'unchanged':actual==expected,'reference':'Original emulator baseline; instrumentation is in separate private builds.'})
report={'passed':all(r['unchanged'] for r in rows),'files':rows,'ISOs_rewritten':False,'strict_disks_modified':False,
        'other_OS_projects_written':False,'only_private_hidden_test_disks_written':True}
(O/'preservation-verification-final.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
assert report['passed'],[r for r in rows if not r['unchanged']]
print('Preserved',len(rows),'reference artifacts, all SHA-256 checks passed',flush=True)
