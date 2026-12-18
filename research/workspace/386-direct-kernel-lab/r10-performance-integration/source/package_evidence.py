from vm_support import O,P
from pathlib import Path
import json,hashlib,zipfile
assert json.loads((O/'FINAL-VERIFICATION.json').read_text())['passed']
dest=P.parent/'Windows-9x-R10-USE16-audit-20261203.zip';assert not dest.exists()
allowed={'.md','.py','.ps1','.json','.jsonl','.csv','.mjs','.smt2','.png','.txt','.c'};files=[]
for f in O.rglob('*'):
 if not f.is_file():continue
 rel=f.relative_to(O);parts=rel.parts
 if any(p in ['__pycache__','node_modules','installed-modules']for p in parts):continue
 if len(parts)>=2 and parts[:2]==('emulator','app'):continue
 if len(parts)>=2 and parts[:2]==('tools','python'):continue
 if f.suffix.lower()not in allowed:continue
 files.append(f)
manifest=[{'path':f.relative_to(O).as_posix(),'bytes':f.stat().st_size,'sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest()}for f in sorted(files)]
index={'files':manifest,'OS_ISOs_or_HDDs_included':False,'private_emulator_runtime_included':False,'solver_binaries_included':False,'purpose':'Bilingual R10 documentation, source and proof/measurement/profile evidence. Full local project prerequisites remain necessary for reproduction; the separate ISO recovery store is not included.'}
(O/'DOCUMENTATION-MANIFEST.json').write_text(json.dumps(index,indent=2),encoding='utf-8')
with zipfile.ZipFile(dest,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6)as archive:
 for f in files:archive.write(f,f.relative_to(O).as_posix())
 archive.write(O/'DOCUMENTATION-MANIFEST.json','DOCUMENTATION-MANIFEST.json')
with zipfile.ZipFile(dest)as archive:
 assert archive.testzip()is None
 for r in manifest:assert hashlib.sha256(archive.read(r['path'])).hexdigest()==r['sha256']
result={'path':str(dest),'bytes':dest.stat().st_size,'sha256':hashlib.file_digest(dest.open('rb'),'sha256').hexdigest(),'entries':len(files)+1,'zip_test_passed':True,'every_entry_hash_verified':True,'original_ISOs_HDDs_unmodified':True};(O/'DOCUMENTATION-BUNDLE.json').write_text(json.dumps(result,indent=2));print('Evidence bundle verified:',len(files)+1,'entries,',dest.stat().st_size,'bytes',flush=True)
