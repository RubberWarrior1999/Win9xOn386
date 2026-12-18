"""Seal only the closed research session near its deadline; never start/stop VMs."""
from pathlib import Path
import sys,json,hashlib,datetime,os,msvcrt
N=Path(__file__).resolve().parents[1];E=N.parent
sys.path[:0]=[str(N/'source'),str(E/'source')]
from effective_session import get_session
from resources import sample,allocated
def read(p):return json.loads(Path(p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
session=get_session();deadline=datetime.datetime.fromisoformat(session['deadline_UTC'])
not_before=deadline-datetime.timedelta(seconds=60)
checkpoint=N/'checkpoints/checkpoint-028.json';chain=N/'checkpoint-verification-final-028.json'
c=read(checkpoint);verification=read(chain)
assert c['number']==28
assert not verification['invalid_pins']
assert read(N/'component-PIT-coordinator-closed.json')['observed_tool_exit_code']==0
assert read(N/'component-PIT-recovery-state.json')['kind']=='queue_closed_budget'
assert read(N/'protected-integrity-closeout.json')['passed']
assert read(N/'Me10-preservation-closeout.json')['passed']
assert read(N/'instrument-executables-closeout-integrity.json')['passed']
assert read(N/'final-report-evidence-review.json')['passed']
assert read(N/'SESSION-CLOSEOUT.json')['new_binary_admissions']==0
if '--seal' in sys.argv:assert read(N/'closeout-reference-metadata-stability.json')['passed']
pins={row['path']:row for row in c['pins']}
for name in ['FINAL-REPORT-ES.md','FINAL-REPORT-EN.md']:
 assert sha(N/name)==pins[name]['sha256']
if '--seal' not in sys.argv:
 print(json.dumps(dict(inspect_only=True,checkpoint=28,protected_reports_passed=True,
                       not_before_UTC=not_before.isoformat(),deadline_UTC=deadline.isoformat(),
                       no_resource_sample_or_file_write=True)));raise SystemExit(0)
assert datetime.datetime.now(datetime.timezone.utc)>=not_before,'Seal only in the final minute; no experiment starts.'
assert not (N/'CLOSEOUT-COMPLETED.json').exists()
lock=(N/'.component-PIT-coordinator.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1)
try:
 now=datetime.datetime.now(datetime.timezone.utc).isoformat()
 current=N/'CURRENT-STATE.md'
 previous_current=current.read_text();assert previous_current==c['CURRENT_STATE_snapshot']
 prefix='> Sesión ampliada cerrada: '+now+'. Experimentos propios terminados; checkpoint028 y cadena completa verificados. Informes ES/EN listos. ISO, Strict, maestros y Me10/Me11 preservados. No relanzar sin una nueva petición. El muestreo definitivo se conserva en final-resource-measurement.json y CLOSEOUT-COMPLETED.json. Entradas futuras: NEXT-SESSION-ENTRYPOINTS.md; alcances: EVIDENCE-LEVELS-AND-DEFERRED.md.\n\n'
 current.write_text(prefix+previous_current,encoding='utf-8')
 queue=read(N/'RESEARCH-QUEUE.json');queue.update(session_status='closed_authorized_session',completed_UTC=now,
               definitive_checkpoint='checkpoints/checkpoint-028.json',chain_verification='checkpoint-verification-final-028.json')
 for task in queue['tasks']:
  if task['id']=='4':
   task['next']='FLAGS five profiles and snapshot02 already complete; do not replay. GuardCPU/IOS/NIC native timing remains pending for a future authorized session. Component snapshot03 already analyzed.'
  if task['id']=='6':
   task['result']+=';component-PIT-analysis-snapshot-03.json'
 (N/'RESEARCH-QUEUE.json').write_text(json.dumps(queue,indent=2),encoding='utf-8')
 initial=read(N/'storage-initial.json');baseline=read(E/'resource-baseline.json')
 final=sample('system-night-definitive-completion',scan=True)
 rows=[]
 for line in (E/'resource-samples.jsonl').read_text().splitlines():
  x=json.loads(line)
  if x['UTC']>=initial['UTC']:rows.append(x)
 largest=[];seen=set()
 for root,dirs,files in os.walk(N):
  dirs[:]=[d for d in dirs if d!='__pycache__']
  for name in files:
   p=Path(root)/name;s=p.stat();key=(s.st_dev,s.st_ino)
   if key in seen:continue
   seen.add(key);largest.append(dict(path=str(p.relative_to(N)),logical_bytes=s.st_size,allocated_bytes=allocated(p),hardlink_count=s.st_nlink))
 largest.sort(key=lambda x:x['allocated_bytes'],reverse=True)
 resource=dict(UTC=final['UTC'],initial_SSD_free_bytes=initial['SSD_free_bytes'],final_SSD_free_bytes=final['SSD_free_bytes'],
   minimum_sampled_SSD_free_bytes=min(x['SSD_free_bytes'] for x in rows),
   final_R10e_allocated_bytes=final['session_allocated_bytes'],
   maximum_sampled_R10e_allocated_bytes=max(x['session_allocated_bytes'] for x in rows if 'session_allocated_bytes' in x),
   net_session_growth_bytes=final['session_allocated_bytes']-initial['session_allocated_bytes'],
   cumulative_R10e_growth_bytes=final['session_allocated_bytes']-baseline['initial_session_allocated_bytes'],
   largest_new_files_in_N=largest[:20],sampled_records=len(rows),
   qualifications=['Sampled extrema only, not continuous high-water marks.',
                   'Measured before writing this small measurement and completion certificate.',
                   'Shared SSD decline is not attributed entirely to this project.',
                   'Cluster-rounded allocation; hardlinks are deduplicated within R10e, links outside it may conservatively overcount growth.'])
 assert resource['cumulative_R10e_growth_bytes']<5_000_000_000
 rp=N/'final-resource-measurement.json';assert not rp.exists();rp.write_text(json.dumps(resource,indent=2))
 # Every new post-checkpoint source/report is sealed separately, not silently
 # inserted into or represented as an original checkpoint pin.
 additional=[]
 for p in sorted(N.rglob('*')):
  if not p.is_file() or 'checkpoints' in p.relative_to(N).parts:continue
  rel=str(p.relative_to(N))
  if rel in pins or p.name in ['CURRENT-STATE.md','RESEARCH-QUEUE.json','INTERRUPTIONS.md','VM-availability.jsonl']:continue
  if p.name.endswith('-state.json') or p.suffix not in ['.py','.md','.json']:continue
  if p.stat().st_size>10_000_000:continue
  additional.append(dict(path=rel,bytes=p.stat().st_size,SHA256=sha(p)))
 result=dict(status='closed',completed_UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),effective_deadline_UTC=session['deadline_UTC'],
   final_checkpoint=dict(path=str(checkpoint.relative_to(N)),SHA256=sha(checkpoint)),
   chain_verification=dict(path=chain.name,SHA256=sha(chain),summary=dict(checkpoints=len(verification['checkpoints']),
     pin_references=verification['pin_references'],chain_links=len(verification['chain_links']),
     verified_archive_members=verification['verified_archive_members'],invalid_pins=len(verification['invalid_pins']))),
   reports={name:sha(N/name) for name in ['FINAL-REPORT-ES.md','FINAL-REPORT-EN.md']},
   final_resource_measurement=dict(path=rp.name,SHA256=sha(rp)),
   final_resource_summary={k:resource[k] for k in ['initial_SSD_free_bytes','final_SSD_free_bytes','minimum_sampled_SSD_free_bytes',
     'maximum_sampled_R10e_allocated_bytes','net_session_growth_bytes','cumulative_R10e_growth_bytes']},
   additional_post_checkpoint_evidence=additional,
   CURRENT_STATE_update=dict(previous_snapshot_in_checkpoint=True,added_prefix=prefix,final_SHA256=sha(current)),
   RESEARCH_QUEUE_snapshot=queue,INTERRUPTIONS_SHA256=sha(N/'INTERRUPTIONS.md'),
   no_new_binary_admissions=True,all_native_experiments_closed=True,no_foreign_process_mutations=True,
   no_new_Windows_RAW_or_ISO_created=True,Windows_performance_or_stability_gain_not_claimed=True)
 out=N/'CLOSEOUT-COMPLETED.json';out.write_text(json.dumps(result,indent=2))
 pointer=read(E/'ACTIVE-SYSTEM-NIGHT.json');assert pointer['sha256']==sha(checkpoint)
 pointer.update(status='closed',completed_UTC=result['completed_UTC'],completion_certificate=str(out),completion_SHA256=sha(out),
                final_verification=str(chain),final_verification_SHA256=sha(chain))
 (E/'ACTIVE-SYSTEM-NIGHT.json').write_text(json.dumps(pointer,indent=2),encoding='utf-8')
 print(json.dumps(dict(status='closed',checkpoint=28,completion=str(out),additional_pins=len(additional),
                       SSD_free_bytes=resource['final_SSD_free_bytes'],net_session_growth_bytes=resource['net_session_growth_bytes'],
                       cumulative_R10e_growth_bytes=resource['cumulative_R10e_growth_bytes'],deadline_UTC=session['deadline_UTC'])))
finally:
 lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
