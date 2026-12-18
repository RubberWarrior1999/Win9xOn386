"""New filesystem evidence on closed private references, not a replayed VM."""
from pathlib import Path
import sys,json,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;sys.path.insert(0,str(N/'source'))
from fat16_integrity import audit
rows=[]
for name in ['me-apps-11','fe-appdata-8']:
 case=E/'windows'/name;image=case/'disk.img'
 assert json.loads((case/'disk-checkpoint-closed.json').read_text())['native_guest_shutdown']
 with image.open('rb') as f:row=audit(f,image.stat().st_size)
 row.update(case=name,role='closed Me11 operating system' if name.startswith('me-') else 'data volume, not FE boot validation')
 rows.append(row)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'volumes':rows,'VM_started':False,'repair_attempted':False}
(N/'closed-private-FAT-baseline.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps([{'case':r['case'],'pass':r['structural_checks_passed'],'files':r['statistics'].get('files'),
 'issues':r['issues'][:3],'orphan_clusters':r['orphan_clusters']} for r in rows]))
