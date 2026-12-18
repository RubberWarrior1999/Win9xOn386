"""Wait for this turn's dependent checks, then publish; no guest or reference writes."""
from pathlib import Path
import json,time,subprocess,sys
O=Path(__file__).resolve().parent.parent
deadline=time.monotonic()+1800
print('Waiting for report dependencies and fourteen preservation checks',flush=True)
while time.monotonic()<deadline:
    try:
        a=json.loads((O/'finalization-checks.json').read_text());b=json.loads((O/'preservation-verification-final.json').read_text())
        if a.get('status')=='failed' or not b['passed']:raise RuntimeError('A final check failed; publication refused.')
        if a['passed'] and len(a['steps'])==10 and len(b['files'])==14:break
    except (FileNotFoundError,json.JSONDecodeError):pass
    time.sleep(2)
else:raise TimeoutError('Publication dependencies still incomplete; this is not a Windows failure.')
print('Dependencies verified; writing reports and bundle',flush=True)
p=subprocess.run([sys.executable,'-B','-X','utf8',str(O/'source/close_recipe_audit.py')],cwd=O/'source')
raise SystemExit(p.returncode)
