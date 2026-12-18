"""Read-only host inventory under the original shared VM lock; launches nothing."""
from pathlib import Path
import datetime,importlib.util,json
N=Path(__file__).resolve().parents[1]
p=N.parents[2]/'Windows31-RealMode/tools/vm_guard.py'
# Downloads is three parents above this session directory.
p=Path(r'C:\Users\user\Downloads\Windows31-RealMode\tools\vm_guard.py')
spec=importlib.util.spec_from_file_location('original_shared_guard',p)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'guard':str(p),'started_VM':False}
try:
 with m.VMGuard():
  m.assert_host_vm_available();r['status']='available_at_probe_only'
except Exception as e:r.update(status='occupied_or_inventory_unavailable',detail=str(e))
with (N/'VM-availability.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(r)+'\n')
print(json.dumps(r))
