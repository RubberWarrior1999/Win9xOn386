from pathlib import Path
import json,hashlib,zipfile,shutil
R=Path(r'C:\Users\user\Downloads');OUT=R/'386-direct-kernel-lab/r7-exception-audit';dest=R/'Windows-9x-386-R7-exception-audit.zip';assert not dest.exists(),'Preserve previous archive'
deps=OUT/'source/dependencies';deps.mkdir(exist_ok=True)
for src,name in[(R/'386-direct-kernel-lab/r6/source/win9x-boolean-micro.py','retained-r6-boolean-micro.py'),(Path(r'C:\Users\user\AppData\Local\Temp\win9x-r6-microbench.py'),'retained-r6-floppy-loader-and-runner.py')]:shutil.copy2(src,deps/name)
summary=json.loads((OUT/'summary.json').read_text());assert summary['new_OS_binaries_or_ISO_modified']==0;assert not json.loads((OUT/'proof-verification.json').read_text())['failures'];assert not json.loads((OUT/'machine/movzx-boundary-tests.json').read_text())['failures']
files=[]
for p in OUT.rglob('*'):
 if not p.is_file()or'__pycache__'in p.parts:continue
 if 'movzx-timing'in p.parts:
  if p.name not in['results.json','86box.cfg']:continue
 elif p.suffix not in['.json','.md','.py','.smt2']:continue
 if p.name in['artifact-manifest.json','archive-verification.json']:continue
 files.append(p)
manifest=[]
with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6,allowZip64=True)as z:
 for p in sorted(files):
  rel=p.relative_to(OUT).as_posix();h=hashlib.sha256();n=0
  with p.open('rb')as src,z.open('R7-exception-audit/'+rel,'w',force_zip64=True)as out:
   while block:=src.read(1024*1024):out.write(block);h.update(block);n+=len(block)
  manifest.append({'path':'R7-exception-audit/'+rel,'bytes':n,'sha256':h.hexdigest()})
 record={'revision':'R7 exception audit','files':manifest,'excluded':'VM disks/ROMs/floppies, automation tokens, host logs and previous OS distributions. Retained R6 originals and Python dependencies required for reproduction.'};z.writestr('artifact-manifest.json',json.dumps(record,indent=2))
(OUT/'artifact-manifest.json').write_text(json.dumps(record,indent=2));verified=0
with zipfile.ZipFile(dest)as z:
 for row in manifest:
  h=hashlib.sha256();n=0
  with z.open(row['path'])as f:
   while block:=f.read(1024*1024):h.update(block);n+=len(block)
  assert n==row['bytes']and h.hexdigest()==row['sha256'],row['path'];verified+=1
with dest.open('rb')as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
report={'archive':str(dest),'archive_bytes':dest.stat().st_size,'sha256':digest,'files_verified_by_full_read_CRC_size_SHA256':verified,'failures':[]};(OUT/'archive-verification.json').write_text(json.dumps(report,indent=2));dest.with_suffix('.sha256.txt').write_text(digest+'  '+dest.name+'\n');print(json.dumps(report),flush=True)
