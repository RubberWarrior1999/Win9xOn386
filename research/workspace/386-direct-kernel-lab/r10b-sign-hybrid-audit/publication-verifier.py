from pathlib import Path
import json,zipfile,hashlib
O=Path(__file__).resolve().parent
archive=max(O.glob('DIBENG-recipe-audit-20261204*.zip'),key=lambda p:p.stat().st_mtime_ns)
bad=[]
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    manifest=json.loads(z.read('documentation-bundle-manifest.json'))
    for r in manifest['files']:
        b=z.read(r['path'])
        if len(b)!=r['size'] or hashlib.sha256(b).hexdigest()!=r['sha256']:bad.append(r['path'])
family=json.loads((O/'recipe-superopt/family-catalog-context.json').read_text())
for lang in ['ES','EN']:
    report=(O/f'SUPEROPT-{lang}.md').read_text(encoding='utf-8')
    for r in family['recipes']:assert f"`{r['bytes']}`" in report,(lang,r['recipe'])
    assert '31056' in report and '9952' in report
checks=json.loads((O/'finalization-checks.json').read_text());preservation=json.loads((O/'preservation-verification-final.json').read_text())
assert checks['passed'] and len(checks['steps'])==10
assert preservation['passed'] and len(preservation['files'])==14
assert json.loads((O/'documentation-link-check.json').read_text())['passed']
result={'archive':str(archive),'archive_size':archive.stat().st_size,'archive_SHA256':hashlib.file_digest(archive.open('rb'),'sha256').hexdigest(),'ZIP_CRC_passed':True,'manifest_hash_mismatches':bad,'recipe_instruction_encodings_unchanged_in_both_reports':True,'same_run_frequencies_present':True,'dependency_steps_passed':10,'preserved_reference_hashes':14,'local_documentation_links_resolve':True,'passed':not bad}
(O/'publication-verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2),flush=True)
assert not bad
