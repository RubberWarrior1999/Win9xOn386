"""Package research evidence without dependencies, vendor OS files or active ISO images."""
from pathlib import Path
import os,zipfile,json,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');R=P/'r9-maximum-performance';OUT=P.parent/'Windows-9x-386-486-R9-superoptimization-research.zip'
def main():
 assert not OUT.exists(),'Keep previous archives intact'
 files=[]
 for root,dirs,names in os.walk(R,followlinks=False):
  dirs[:]=[d for d in dirs if d not in['node_modules','__pycache__']]
  for name in sorted(names):
   p=Path(root)/name;files.append((p,'r9-maximum-performance/'+p.relative_to(R).as_posix()))
 support=P/'r8-prefix-movzx'
 for p in sorted((support/'source').glob('*.py')):files.append((p,'support/r8-prefix-movzx/source/'+p.name))
 names=['REPORT-EN.md','INFORME-ES.md','LEA-experiments-verified.json','lea67/inventory-summary.json','lea67/formal-catalogue.json','lea67/context-formal.json','lea67/context-summary.json','lea67/context-regressions.json','lea-mov/inventory-summary.json','lea-mov/jump-table-rejection.json','lea-sequences/seed-proofs.json','lea-sequences/proof-summary.json','lea-sequences/verified-experiments.json']
 for name in names:
  p=support/name
  if p.exists():files.append((p,'support/r8-prefix-movzx/'+name))
 for name in['win9x-r6-microbench.py','win9x-multiply-inventory.py']:
  p=P/'r6/source'/name;files.append((p,'support/r6/source/'+name))
 manifest=[]
 with zipfile.ZipFile(OUT,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6)as archive:
  for p,name in files:
   assert 'node_modules'not in name and p.suffix.lower()!='.iso';archive.write(p,name);manifest.append({'path':name,'bytes':p.stat().st_size,'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest()})
  archive.writestr('MANIFEST.json',json.dumps({'scope':'Research sources and evidence only. No Windows integration is promoted. External source corpus, Python dependencies, emulator and ROMs are required for reproduction.','files':manifest},indent=2))
 with zipfile.ZipFile(OUT)as archive:
  assert archive.testzip()is None
  for item in manifest:assert hashlib.sha256(archive.read(item['path'])).hexdigest()==item['sha256']
 report={'archive':str(OUT),'bytes':OUT.stat().st_size,'sha256':hashlib.file_digest(OUT.open('rb'),'sha256').hexdigest(),'entries_verified':len(manifest)+1,'all_entry_hashes_verified':True,'vendor_ISOs_included':False,'node_modules_included':False};P.parent.joinpath('Windows-9x-386-486-R9-superoptimization-research.sha256.txt').write_text(report['sha256']+'  '+OUT.name+'\n',encoding='ascii');R.joinpath('archive-verification.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':main()
