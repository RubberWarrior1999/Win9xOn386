"""Compact append-only checkpoint. Mutable state is embedded, not a stale hash alias."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];E=N.parent
sys.path.insert(0,str(E/'source'))
from resources import sample
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
label=sys.argv[1]; directory=N/'checkpoints';directory.mkdir(exist_ok=True)
prior=sorted(directory.glob('checkpoint-[0-9][0-9][0-9].json'));number=len(prior)+1
resource=sample('system-night-checkpoint-'+str(number),scan=True)
state=(N/'CURRENT-STATE.md').read_text(encoding='utf-8')
pins=[]
for p in sorted(N.rglob('*')):
 if not p.is_file() or 'checkpoints' in p.relative_to(N).parts:continue
 if p.name.endswith('-state.json'):continue
 if p.name in ['CURRENT-STATE.md','RESEARCH-QUEUE.json','INTERRUPTIONS.md','VM-availability.jsonl']:continue
 if p.suffix.lower() not in ['.py','.json','.md','.txt','.smt2','.c','.asm']:continue
 if p.stat().st_size>10_000_000:continue
 pins.append({'path':str(p.relative_to(N)),'bytes':p.stat().st_size,'sha256':sha(p)})
r={'number':number,'label':label,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'session':json.loads((N/'SESSION.json').read_text()),'CURRENT_STATE_snapshot':state,
 'RESEARCH_QUEUE_snapshot':json.loads((N/'RESEARCH-QUEUE.json').read_text()),
 'INTERRUPTIONS_snapshot':(N/'INTERRUPTIONS.md').read_text(),
 'pins':pins,'resource':resource,
 'previous_checkpoint':{'path':str(prior[-1].relative_to(N)),'sha256':sha(prior[-1])} if prior else None,
 'runtime_state_snapshots':{p.name:json.loads(p.read_text()) for p in N.glob('*-state.json')},
 'protected_references_not_rewritten':True}
out=directory/f'checkpoint-{number:03d}.json';out.write_text(json.dumps(r,indent=2),encoding='utf-8')
pointer={'session':str(N),'latest_checkpoint':str(out),'sha256':sha(out),
         'deadline_UTC':r['session']['deadline_UTC'],'status':'active'}
(E/'ACTIVE-SYSTEM-NIGHT.json').write_text(json.dumps(pointer,indent=2),encoding='utf-8')
print(json.dumps({'checkpoint':str(out),'pins':len(pins),'SSD_free_bytes':resource['SSD_free_bytes'],
 'allocated_R10e_bytes':resource['session_allocated_bytes']}))
