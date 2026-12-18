from pathlib import Path
import json,hashlib,zipfile,shutil,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6';T=Path(r'C:\Users\user\AppData\Local\Temp');dest=R/'Windows-9x-386-R6e-research-and-docs-final.zip';assert not dest.exists(),'Preserve an earlier bundle'
summary=json.loads((O/'summary.json').read_text());assert summary['latest_media_revision']=='R6e'and summary['GLU_IMUL_to_LEA_sites']==9
assert all(r['status']=='passed'for r in summary['main_CAB_verification'])
assert all(r['load_succeeded']and r['sites_checked']==3 and r['all_386_replacements_present_in_loaded_code']for values in summary['real_Windows_load_tests'].values()for r in values)
assert not json.loads((O/'strict-final-arithmetic-gate.json').read_text())['failures'];assert not json.loads((O/'final-binary-validation-R6e.json').read_text())['failures'];assert not any(r['failures']for r in json.loads((O/'iso-payload-R6e/verification.json').read_text()))
assert not json.loads((O/'boolean-v2/proof-index.json').read_text())['missing_proof_ids'];assert json.loads((O/'boolean-encoding-tests/tests.json').read_text())['both_scans_completed']
shutil.copy2(T/'win9x-r6e-bundle-final.py',O/'source/win9x-r6e-bundle-final.py')
files=set()
def add(path):
 if path.is_file():files.add(path)
def tree(folder,suffixes=None):
 d=O/folder
 if d.exists():
  for p in d.rglob('*'):
   if p.is_file()and(suffixes is None or p.suffix.lower()in suffixes):add(p)
for p in O.glob('*.json'):
 if p.name not in ['DELIVERABLE-MANIFEST.json','bundle-verification.json']:add(p)
for name in ['README-EN.md','README-ES.md']:add(O/name)
tree('source',{'.py','.json'})
for folder in ['space-map-final','bswap-pairs','boolean-v2','boolean-crossregister','boolean-catalog','boolean-normalization','boolean-encoding-tests','multiply/plans-v4','multiply/fusion-v2','arithmetic-v3']:
 tree(folder,{'.json','.smt2','.jsonl','.md'})
for name in ['inventory-summary.json','planning-summary-v4.json','fusion-summary-v2.json','synthesis-tests.json']:add(O/'multiply'/name)
for name in ['NE-review.json','LE-review.json']:add(O/'arithmetic'/name)
tree('encodings',{'.json'})
for folder in ['compact-imports-strict/GLU','compact-imports/XADD','second-pass/acpi-caves-v2','second-pass/bswap-caves']:
 d=O/folder
 for name in ['build.json','tests.json','block-tests.json','segment-tests.json','rejected-site-preservation-tests.json']:add(d/name)
 for row in json.loads((d/'build.json').read_text()):add(Path(row['output']))
for folder in ['media','media-b','media-c','media-d','media-e']:
 for name in ['patches.json','CAB-verification.json','ISO-build.json','ISA386.TXT','cut-repair-attempts.json']:add(O/folder/name)
 for system in ['98fe','98se','me']:add(O/folder/'cabs'/system/'build.json')
for name in ['98fe.json','98se.json','me.json','reserved-header-supplement.json']:add(O/'media/full-extraction'/name)
tree('iso-payload-R6e',{'.json'})
# Retain the independently detected stale-image failure as evidence, without
# shipping superseded binaries or intermediate guest disks in the bundle.
add(O/'iso-payload-R6b/verification.json')
for base in ['second-pass/microbench','second-pass/xadd/microbench','second-pass/bswap-caves/microbench','second-pass/acpi-caves-v2/microbench','boolean-timing']:
 for p in(O/base).rglob('*'):
  if p.name in ['results.json','86box.cfg']:add(p)
for case in ['98fe-stock-2','98fe-vga-1','me-stock-1','me-vga-1','98fe-glustrict-1','me-glustrict-1','loadtest-strict']:
 for name in ['results.json','samples.json','injected-files.json','86box.cfg','guest.json']:add(O/'bench'/case/name)
manifest=[];started=time.monotonic()
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True)as z:
 for n,path in enumerate(sorted(files),1):
  relative=path.relative_to(P).as_posix();h=hashlib.sha256();size=0
  with path.open('rb')as src,z.open(relative,'w',force_zip64=True)as out:
   while chunk:=src.read(1024*1024):out.write(chunk);h.update(chunk);size+=len(chunk)
  manifest.append({'path':relative,'bytes':size,'sha256':h.hexdigest()})
  if n%4000==0:print('Bundled files',n,'/',len(files),'seconds',round(time.monotonic()-started),flush=True)
 record={'revision':'R6e','files':manifest,'excluded':'Installed/private VM disks, RAM dumps, automation tokens, unpacked Windows trees and full CAB payloads. Earlier revisions remain on disk. Retained stock/R2–R5 dependencies are required to regenerate media.','total_uncompressed_bytes':sum(x['bytes']for x in manifest)};z.writestr('DELIVERABLE-MANIFEST.json',json.dumps(record,indent=2))
(O/'DELIVERABLE-MANIFEST.json').write_text(json.dumps(record,indent=2));expected={r['path']:r for r in manifest};verified=0
with zipfile.ZipFile(dest)as z:
 for name,r in expected.items():
  h=hashlib.sha256();size=0
  with z.open(name)as f:
   while chunk:=f.read(1024*1024):h.update(chunk);size+=len(chunk)
  assert size==r['bytes']and h.hexdigest()==r['sha256'],name;verified+=1
report={'archive':str(dest),'archive_bytes':dest.stat().st_size,'archive_sha256':hashlib.file_digest(dest.open('rb'),'sha256').hexdigest(),'files_verified_by_full_read_CRC_size_and_SHA256':verified,'uncompressed_bytes':record['total_uncompressed_bytes'],'failures':[]};(O/'bundle-verification.json').write_text(json.dumps(report,indent=2));dest.with_suffix('.sha256.txt').write_text(report['archive_sha256']+'  '+dest.name+'\n');print(json.dumps(report),flush=True)
