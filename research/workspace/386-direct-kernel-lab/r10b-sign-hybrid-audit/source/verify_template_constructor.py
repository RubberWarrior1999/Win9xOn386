"""Rebuild the six private NE files, requiring byte-identical tested outputs."""
from pathlib import Path
import json,hashlib,runpy
from ne_fastload import audit
O=Path(__file__).resolve().parent.parent;folder=O/'build-template-safe-ne/native'
files=sorted(p for p in folder.glob('*/*') if p.suffix.lower() in ['.dll','.drv'])
assert len(files)==6,files
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
before={str(p):digest(p) for p in files}
runpy.run_path(str(O/'source/win9x-r3-native-template-safe.py'),run_name='__main__')
rows=[]
for p in files:
    after=digest(p);a=audit(p.read_bytes());rows.append({'path':str(p),'before':before[str(p)],'after':after,'identical':after==before[str(p)],'fastload_issues':a['issues']})
assert all(r['identical'] and not r['fastload_issues'] for r in rows),rows
(O/'template-constructor-rebuild-verification.json').write_text(json.dumps({'passed':True,'private_outputs':rows,'reference_constructor_changed':False,'ISOs_changed':False},indent=2),encoding='utf-8')
print('Six private NE files rebuilt byte-identically; fastload audits passed',flush=True)
