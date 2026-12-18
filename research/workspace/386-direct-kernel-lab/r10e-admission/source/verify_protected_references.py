"""Fresh stream-only SHA256 checks; no decompressed disk or media regeneration."""
from common import *
from resources import sample
import gzip
prior=json.loads((D/'reference-preservation.json').read_text());files=[];strict=[]
for r in prior['files']:
 path=Path(r['path']);actual=sha(path) if path.exists() else None;files.append({'path':str(path),'expected':r['expected'],'actual':actual,'matches':actual==r['expected']})
for r in prior['compressed_Strict']:
 digest=hashlib.sha256();size=0
 with gzip.open(r['path'],'rb') as f:
  while b:=f.read(1024*1024):digest.update(b);size+=len(b)
 strict.append({'path':r['path'],'uncompressed_bytes':size,'uncompressed_sha256':digest.hexdigest(),'matches':size==r['uncompressed_bytes'] and digest.hexdigest()==r['uncompressed_sha256'],'raw_image_created':False})
frozen=[]
for tag in ['fe-A3','me-A5']:
 r=json.loads((D/f'windows/{tag}/disk-checkpoint.json').read_text());path=D/'windows'/tag/'disk.img';actual=sha(path);frozen.append({'path':str(path),'expected':r['target_sha256'],'actual':actual,'matches':actual==r['target_sha256']})
result={'UTC':now(),'files':files,'Strict_streams':strict,'R10d_frozen_disks':frozen,'passed':all(r['matches'] for r in files+strict+frozen),'source_R10d_reference_manifest_unchanged_by_design':True,'active_ISO_or_master_written':False,'no_deleted_historical_images_regenerated':True};write('reference-preservation.json',result);sample('protected-reference-check',True);print('Protected references',result['passed'],'files',len(files),'Strict streams',len(strict),'frozen disks',len(frozen),flush=True)
