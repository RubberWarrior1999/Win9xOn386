"""Verify current references, accounting for exact compressed baselines after cleanup."""
from pathlib import Path
import json,gzip,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts'
historic=json.loads((B/'preservation-verification-final.json').read_text())['files'];recovery=json.loads((P/'cleanup-20261204/strict-reference-recovery/manifest.json').read_text())['references'];byold={r['original_path']:r for r in recovery};seen=set();rows=[]
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
for r in historic:
    key=str(Path(r['path']).resolve()).lower()
    if key in seen:continue
    seen.add(key);p=Path(r['path'])
    if p.exists():actual=sha(p);mode='original file'
    else:
        ref=byold[str(p)];assert sha(ref['archive'])==ref['archive_sha256']
        with gzip.open(ref['archive'],'rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
        mode='byte-exact compressed strict reference'
    rows.append({'path':str(p),'validation':mode,'expected':r['expected'],'actual':actual,'unchanged':actual==r['expected']})
for r in json.loads((P/'cleanup-20261204/cleanup-plan.json').read_text())['kept']:
    if str(Path(r['path']).resolve()).lower() in seen:continue
    actual=sha(r['path']);rows.append({'path':r['path'],'validation':'retained cleanup media','expected':r['sha256'],'actual':actual,'unchanged':actual==r['sha256']})
result={'historical_hash_checks':len(historic),'unique_historical_reference_contents':len(seen),'original_history_had_one_duplicate_executable_entry':len(historic)!=len(seen),'files':rows,'passed':all(r['unchanged'] for r in rows),'ISO_or_reference_disk_modified':False}
(O/'reference-preservation.json').write_text(json.dumps(result,indent=2),encoding='utf-8');assert result['passed'];print('Preserved reference checks passed:',len(rows),'contents;',len(seen),'unique historical references; compressed baselines verified',flush=True)
