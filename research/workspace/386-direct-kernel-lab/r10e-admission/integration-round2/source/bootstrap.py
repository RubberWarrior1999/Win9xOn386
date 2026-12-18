from pathlib import Path
import sys,json,hashlib
E=Path(__file__).resolve().parents[2];R=E/'integration-round2';sys.path.insert(0,str(E/'source'))
from common import *
from resources import require
request=Path(r'C:\Users\user\.codex\attachments\72d1ac69-8cdb-4b9a-8787-dfaa92088914\Texto pegado.txt').read_bytes()
p=R/'REQUEST-ES.txt';assert not p.exists();p.write_bytes(request)
usage=require('integration-round2-initial',20_000_000)
(R/'resource-baseline.json').write_text(json.dumps(usage,indent=2))
prior=read('integration-round1/round-evidence-manifest.json');checks=[]
for name in ['ROUND-REPORT-ES.md','ROUND-REPORT-EN.md','14-answers.json','CURRENT-STATE.json','FINAL-STORAGE.json']:
 p=E/'integration-round1'/name;assert sha(p)==prior['files'][name];checks.append({'path':str(p),'sha256':sha(p)})
(R/'START.json').write_text(json.dumps({'UTC':now(),'request_sha256':hashlib.sha256(request).hexdigest(),'prior_reports_verified':checks,'reference_check_reused':str(E/'reference-preservation.json'),'one_VM_and_one_controller':True,'Windows_modifications':0,'ISO_modifications':0,'R10e_remaining_growth_budget_bytes':5_000_000_000-usage['growth_bytes']},indent=2))
print(json.dumps({k:usage[k]for k in ['UTC','SSD_free_bytes','session_allocated_bytes','growth_bytes']},indent=2))
