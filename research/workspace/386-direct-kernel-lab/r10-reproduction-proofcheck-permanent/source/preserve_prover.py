from pathlib import Path
import shutil,hashlib,json
root=Path(__file__).resolve().parents[1];src=Path(r'C:\Users\user\AppData\Local\Temp\win9x-z3');dst=root/'tools/python';dst.mkdir(parents=True,exist_ok=True)
for name in ['z3','z3_solver-5.4.1.0.dist-info']:
 assert not(dst/name).exists();shutil.copytree(src/name,dst/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
rows=[{'path':str(f.relative_to(dst)),'bytes':f.stat().st_size,'sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest()}for f in dst.rglob('*')if f.is_file()]
(root/'tools/prover-manifest.json').write_text(json.dumps({'source':str(src),'permanent_package':str(dst),'files':rows,'total_bytes':sum(r['bytes']for r in rows),'reason':'Keep the proved solver available after temporary-directory cleanup; original package/licensing metadata retained.'},indent=2));print('Permanent Z3 package preserved',sum(r['bytes']for r in rows),'bytes')
