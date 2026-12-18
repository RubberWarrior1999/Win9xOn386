"""Verify the existing355-file game manifest without extraction or copying."""
from pathlib import Path
import sys,hashlib,json
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
manifest=P.parent/'nt4-386-audit/performance-v51/StreetChaves-payload.json';m=json.loads(manifest.read_text());base=P.parent/'StreetChaves_1.5A';rows=[];progress=E/'integration-round1/StreetChaves-local-progress.jsonl'
assert not progress.exists(),'Keep prior verification evidence'
with progress.open('x',encoding='utf-8')as out:
 for r in m['files']:
  p=base/r['relative'];row={'relative':r['relative']}
  if not p.exists():row.update(match=False,error='missing')
  else:row.update(bytes=p.stat().st_size,sha256=sha(p));row['match']=row.get('bytes')==r['bytes']and row.get('sha256')==r['sha256']
  rows.append(row);out.write(json.dumps(row)+'\n');out.flush()
  if len(rows)%100==0:print('Verified game files',len(rows),flush=True)
write('integration-round1/StreetChaves-local-verification.json',{'UTC':now(),'manifest':str(manifest),'manifest_sha256':sha(manifest),'files':len(rows),'matches':sum(r['match']for r in rows),'bytes':sum(r.get('bytes',0)for r in rows),'rows':rows,'game_started_in_Win9x':False,'game_or_capability_patches':False})
print('Game identity',sum(r['match']for r in rows),'/',len(rows),flush=True)
