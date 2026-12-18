"""Certify both closed private images before their next reuse; no full copy."""
from pathlib import Path
import sys,types,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];E=S.parent;P=E.parent
sys.path[:0]=[str(S/'source'),str(E/'source')]
from session_prepare import exclusive_closed
from resources import require
assert json.loads((S/'Me12-closed-disk-and-fault-audit.json').read_text())['native_shutdown']
source=(P/'r10d-session/source/disk_delta.py').read_text()
old="assert (case/'results.json').exists()"
new="assert json.loads((S/'Me12-closed-disk-and-fault-audit.json').read_text())['native_shutdown']"
assert source.count(old)==1;source=source.replace(old,new)
ns=dict(__name__='Me12_closed_delta_no_release',S=S);exec(compile(source,'qualified-delta-Me12-closed-pair','exec'),ns)
for tag in ['me-system-12','fe-system-data-9']:
 case=E/'windows'/tag;exclusive_closed(case/'disk.img')
 require('Me12-pair-compressed-evidence-'+tag,(case/'disk.img').stat().st_size)
 ns['compact'](tag,release=False)
 meta=json.loads((case/'disk-checkpoint.json').read_text())
 meta.update(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),native_guest_shutdown=True,
             full_functional_pass=False,original_diagnostic_errors=3 if tag=='me-system-12' else None,
             closed_audit=str(S/'Me12-closed-disk-and-fault-audit.json'))
 (case/'disk-checkpoint-closed.json').open('x').write(json.dumps(meta,indent=2))
print('Both closed images are byte-exactly reconstructible; RAW files retained for reuse.')
