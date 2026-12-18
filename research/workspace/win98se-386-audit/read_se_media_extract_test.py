from pathlib import Path
import sys,json,hashlib
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-media'
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/me/ac-detection-patch'));from fat_file import locate
prep=json.loads((O/'DOS-extraction-preparation.json').read_text());rows=[]
with (Path(prep['VM'])/'disk.img').open('rb')as f:
 try:done=locate(f,('SEDONE.TXT',))[0].strip()==b'DONE'
 except AssertionError:done=False
 try:log=locate(f,('SEAUDIT.LOG',))[0].decode('cp437')
 except AssertionError:log=''
 for x in prep['cases']:
  row=dict(x)
  try:b=locate(f,(x['id'],x['member'].upper()))[0];row.update({'bytes':len(b),'actual_sha256':hashlib.sha256(b).hexdigest(),'exact':hashlib.sha256(b).hexdigest()==x['expected_sha256']})
  except AssertionError:row['present_or_consistent']=False
  rows.append(row)
report={'ISO':prep['ISO'],'ISO_sha256':prep['ISO_sha256'],'CPU':prep['CPU'],'extractor':prep['extractor'],'done':done,'all_thirteen_exact':done and all(x.get('exact')for x in rows),'cases':rows,'log':log,'full_Setup_installation_tested':False}
(O/'DOS-extraction-results.json').write_text(json.dumps(report,indent=2));print(json.dumps({'done':done,'exact_files':sum(bool(x.get('exact'))for x in rows),'cases':13,'last_log_lines':log.splitlines()[-5:]},indent=2))
