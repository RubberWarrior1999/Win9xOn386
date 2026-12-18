"""Read own DOS test outputs and compare against audited expected hashes."""
from pathlib import Path
import sys,json,hashlib,datetime
O=Path(__file__).resolve().parent;H=O.parents[1]
sys.path.insert(0,str(H/'386-cpu-identification-audit/me/ac-detection-patch'));from fat_file import locate
p=json.loads((O/'microsoft-validation/legacy-guest-preparation.json').read_text());D=Path(p['VM'])/'disk.img';results=[]
with D.open('rb') as f:
 try:done=locate(f,('DONE.TXT',))[0].strip()==b'DONE'
 except AssertionError:done=False
 try:log=locate(f,('AUDIT.LOG',))[0].decode('cp437');(O/'microsoft-validation/legacy-guest-AUDIT.txt').write_text(log,encoding='utf-8')
 except AssertionError:log=''
 for c in p['cases']:
  r={'id':c['id'],'system':c['system'],'revision':c['revision'],'member':c['member']}
  try:
   data=locate(f,(c['id'],c['member'].upper()))[0];h=hashlib.sha256(data).hexdigest();r.update({'bytes':len(data),'sha256':h,'expected_sha256':c['expected_sha256'],'exact_match':h==c['expected_sha256']})
  except AssertionError:r['present_or_consistent']=False
  results.append(r)
report={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'CPU':p['CPU'],'scope':p['test_scope'],'done':done,'all_six_exact':done and all(r.get('exact_match') for r in results),'cases':results,'log':log,'full_Setup_installation_tested':False}
(O/'microsoft-validation/legacy-guest-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
