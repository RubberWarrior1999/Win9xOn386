"""Verify local report links and freeze a credential-free documentation/proof bundle."""
from pathlib import Path
import json,re,zipfile,hashlib,shutil,csv
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10c-generated-code-contracts';B=P/'r10b-sign-hybrid-audit'
state=json.loads((O/'CURRENT-STATE.json').read_text());assert json.loads((O/'reference-preservation.json').read_text())['passed']
assert state['summary']['corrected_matrix_pairs_equal_to_prior_original']==49
broken=[]
for p in O.glob('REPORT-*.md'):
    for href in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        href=href.split('#',1)[0]
        if not href or re.match(r'^[a-z]+://',href,re.I):continue
        if not (p.parent/href).exists():broken.append({'report':p.name,'target':href})
assert not broken,broken
measure=json.loads((O/'measurements-summary.json').read_text())['profiles']
with (O/'measurements-summary.csv').open('w',newline='',encoding='utf-8-sig') as f:
    names=['profile','cpu_hz','reverse_LODS32_model_cycles_saved','reverse_STOS_model_cycles_saved','biased_exact10_model_cycles_saved','functional_approval'];w=csv.DictWriter(f,fieldnames=names);w.writeheader();w.writerows({k:r[k] for k in names} for r in measure)
sources=[*O.glob('*.json'),*O.glob('REPORT-*.md'),O/'measurements-summary.csv',*(O/'source').glob('*.py'),*(O/'proofs').glob('*.smt2')]
for dirname in ['directional-superopt','directional-timing','biased10-timing']:
    for p in (O/dirname).rglob('*'):
        if p.is_file() and p.suffix.lower() in ['.json','.smt2','.asm','.csv']:sources.append(p)
case=O/'windows/original-am386'
for name in ['results.json','preparation.json','generated-objects.json','buffer-contracts.json','buffer-rep-stores.json','phase-frequencies.json','recipe-profile.json','copy-coverage.json','matrix-report.bin','mailbox-proof.json','display-caps.json']:
    p=case/name
    if p.exists():sources.append(p)
classification=O/'instrumentation/startup-timeout-1/classification.json';sources.append(classification)
manifest=[];files=sorted(set(sources))
def credentials(x):
    if isinstance(x,dict):return any((re.search(r'(^|_)(token|password|api_key|secret|authorization)$',str(k),re.I) and isinstance(v,str) and v) or credentials(v) for k,v in x.items())
    if isinstance(x,list):return any(credentials(v) for v in x)
    return False
for p in files:
    assert not re.search(r'(auth|token|request|response)',p.name,re.I)
    if p.suffix=='.json':assert not credentials(json.loads(p.read_text(encoding='utf-8'))),p.name
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    manifest.append({'path':p.relative_to(O).as_posix(),'bytes':p.stat().st_size,'SHA256':h})
(O/'bundle-manifest.json').write_text(json.dumps({'files':manifest,'excluded':['Windows HDDs','ISOs','OS DLLs','ROM/disk images','emulator binaries','auth tokens','full raw RAM'],'documentation_links_resolve':True},indent=2),encoding='utf-8');files.append(O/'bundle-manifest.json')
dest=O/'DIBENG-R10c-contract-audit.zip';assert not dest.exists(),'Preserve the published bundle; choose a new revision name.'
with zipfile.ZipFile(dest,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files:z.write(p,p.relative_to(O).as_posix())
with zipfile.ZipFile(dest) as z:
    assert z.testzip() is None
    for r in manifest:
        data=z.read(r['path']);assert len(data)==r['bytes'] and hashlib.sha256(data).hexdigest()==r['SHA256']
with dest.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
(O/'bundle-verification.json').write_text(json.dumps({'archive':str(dest),'files':len(files),'bytes':dest.stat().st_size,'SHA256':h,'ZIP_CRC_and_all_manifest_SHA256_passed':True,'local_report_links_resolve':True},indent=2),encoding='utf-8')
# Add a forward pointer without rewriting earlier evidence, ZIPs or strict references.
p=B/'CURRENT-STATE.json';old=json.loads(p.read_text());old['research_continuation']={'folder':str(O),'Spanish':str(O/'REPORT-ES.md'),'English':str(O/'REPORT-EN.md'),'status':'Observed copy lifetimes and baseline page faults characterized; exact10 cost hypothesis remains conditional.'};p.write_text(json.dumps(old,indent=2,ensure_ascii=False),encoding='utf-8')
print('Verified bundle',dest,'files',len(files),'bytes',dest.stat().st_size,'SHA256',h,flush=True)
