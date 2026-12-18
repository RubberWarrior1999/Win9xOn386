from vm_support import O
import json,hashlib
base=(O/'windows-profiles').resolve();files=[]
for s in ['98fe','me']:
 for suffix in ['baseline','r2','r3','r4','r5','r6']:
  path=(base/(s+'-386-'+suffix)/'disk.img').resolve();assert path.is_relative_to(base)and path.name=='disk.img'and path.exists()
  assert (path.parent/'process.json').exists();files.append({'path':str(path),'bytes':path.stat().st_size,'sha256':hashlib.file_digest(path.open('rb'),'sha256').hexdigest(),'profile_directory':str(path.parent),'process':json.loads((path.parent/'process.json').read_text()),'reason':'Superseded private profile copy; preserve all code/config/log/proof outputs and both original retained source HDDs.'})
keep=[str((base/(s+'-386-r7')/'disk.img').resolve())for s in ['98fe','me']];assert all(__import__('pathlib').Path(p).exists()for p in keep)
(O/'private-cleanup-plan.json').write_text(json.dumps({'root':str(base),'delete_files':files,'retained_latest_private_HDDs':keep,'bytes_to_remove':sum(f['bytes']for f in files),'ISOs_to_remove':[],'original_source_HDDs_to_remove':[],'evidence_directories_to_remove':[]},indent=2));print('Prepared 12 superseded private HDD deletions; retain both originals and latest two profiles',flush=True)
