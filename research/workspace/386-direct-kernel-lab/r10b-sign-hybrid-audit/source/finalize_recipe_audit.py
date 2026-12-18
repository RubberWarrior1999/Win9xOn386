"""Refresh dependent audit reports without changing any guest binary or reference."""
from pathlib import Path
import subprocess,sys,json,time
O=Path(__file__).resolve().parent.parent
steps=['merge_recipe_profiles.py','all_copy_observers.py','finalize_template_metadata.py','extend_template_certificates.py','template_space_overlay.py','template_aware_allocator.py','enrich_recipe_family.py','code_observer_registry.py','classify_generated_copy_epochs.py','write_superopt_reports.py']
records=[]
if '--resume' in sys.argv and (O/'finalization-checks.json').exists():
    for old in json.loads((O/'finalization-checks.json').read_text())['steps']:
        if old['exit_code'] or old['step']!=steps[len(records)]:break
        records.append(old)
(O/'finalization-checks.json').write_text(json.dumps({'passed':False,'status':'running','steps':records},indent=2),encoding='utf-8')
for step in steps[len(records):]:
    print('Refreshing',step,flush=True);start=time.monotonic()
    p=subprocess.run([sys.executable,'-B','-X','utf8',str(O/'source'/step)],cwd=O/'source',capture_output=True,text=True,encoding='utf-8')
    records.append({'step':step,'exit_code':p.returncode,'seconds':round(time.monotonic()-start,3),'stdout':p.stdout,'stderr':p.stderr})
    complete=len(records)==len(steps)
    (O/'finalization-checks.json').write_text(json.dumps({'passed':complete and all(r['exit_code']==0 for r in records),'status':'failed' if p.returncode else 'complete' if complete else 'running','steps':records},indent=2),encoding='utf-8')
    if p.returncode:
        print(p.stdout,p.stderr,flush=True);raise SystemExit(p.returncode)
print('All report dependencies and protected-byte regressions passed',flush=True)
