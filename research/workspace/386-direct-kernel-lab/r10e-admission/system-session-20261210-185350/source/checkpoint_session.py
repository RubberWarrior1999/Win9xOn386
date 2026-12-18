"""Append-only new-session checkpoints, rooted in the verified old028 anchor."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];E=S.parent
sys.path.insert(0,str(E/'source'));from resources import sample
sha=lambda b:hashlib.sha256(b).hexdigest()
directory=S/'checkpoints';previous=sorted(directory.glob('checkpoint-[0-9][0-9][0-9].json'));number=len(previous)+1
session=json.loads((S/'SESSION.json').read_text());pins=[];live={};prefixes=[]
for p in sorted(S.rglob('*')):
 if not p.is_file() or 'checkpoints' in p.relative_to(S).parts:continue
 if p.name.endswith('-state.json'):
  try:live[str(p.relative_to(S))]=json.loads(p.read_text())
  except (FileNotFoundError,json.JSONDecodeError):live[str(p.relative_to(S))]={'read_race_preserved':True}
  continue
 if p.name in ['CURRENT-STATE.md','RESEARCH-QUEUE.json','INTERRUPTIONS.md']:continue
 if p.suffix=='.jsonl':
  b=p.read_bytes();prefixes.append(dict(path=str(p.relative_to(S)),prefix_bytes=len(b),prefix_SHA256=sha(b)));continue
 if p.suffix not in ['.py','.json','.md','.txt','.smt2','.c','.asm','.h','.zlib']:continue
 if p.stat().st_size>10_000_000:continue
 b=p.read_bytes();pins.append(dict(path=str(p.relative_to(S)),bytes=len(b),SHA256=sha(b)))
cases={}
for tag in ['me-system-12','fe-system-data-9']:
 case=E/'windows'/tag
 if not case.exists():continue
 rows={}
 for name in ['preparation.json','run-started.json','progress-state.json','results.json','ordinary-error.json','interrupted-live-state.json']:
  p=case/name
  if p.exists():
   try:rows[name]=json.loads(p.read_text())
   except (FileNotFoundError,json.JSONDecodeError):rows[name]={'read_race_preserved':True}
 cases[tag]=rows
result=dict(number=number,label=sys.argv[1],UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),session=session,
 previous_checkpoint=dict(path=str(previous[-1].relative_to(S)),SHA256=sha(previous[-1].read_bytes())) if previous else None,
 external_checkpoint028=dict(path=session['previous_checkpoint'],SHA256=session['previous_checkpoint_SHA256']),
 pins=pins,append_only_prefixes=prefixes,runtime_state_snapshots=live,private_case_runtime_snapshots=cases,
 CURRENT_STATE_snapshot=(S/'CURRENT-STATE.md').read_text(),RESEARCH_QUEUE_snapshot=json.loads((S/'RESEARCH-QUEUE.json').read_text()),
 INTERRUPTIONS_snapshot=(S/'INTERRUPTIONS.md').read_text(),resource=sample('new-eight-hour-checkpoint-'+str(number),scan=True))
out=directory/f'checkpoint-{number:03d}.json';out.open('x',encoding='utf-8').write(json.dumps(result,indent=2))
pointer=dict(session=str(S),latest_checkpoint=str(out),SHA256=sha(out.read_bytes()),deadline_UTC=session['deadline_UTC'],status='active',
 previous_completed_session=session['previous_session'])
(E/'ACTIVE-SYSTEM-NIGHT.json').write_text(json.dumps(pointer,indent=2),encoding='utf-8')
print(json.dumps(dict(checkpoint=str(out),pins=len(pins),SSD_free_bytes=result['resource']['SSD_free_bytes'],R10e_allocated_bytes=result['resource']['session_allocated_bytes'])))
