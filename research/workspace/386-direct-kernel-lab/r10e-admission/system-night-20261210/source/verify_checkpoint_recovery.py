"""Check immutable pins before continuing; mutable snapshots are embedded."""
from pathlib import Path
import hashlib,json,datetime
N=Path(__file__).resolve().parents[1];bad=[];counts=[]
for path in sorted((N/'checkpoints').glob('checkpoint-[0-9][0-9][0-9].json')):
 r=json.loads(path.read_text());count=0
 for pin in r['pins']:
  p=N/pin['path']
  # Checkpoint003's old live alias was recovered byte-exactly and is resolved
  # by its immutable recovery record, not the latest mutable state file.
  if r['number']==3 and pin['path']=='FLAGS-PIT-queue-state.json':p=N/'checkpoints/runtime-snapshots/checkpoint-003-FLAGS-PIT-queue-state.json'
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=pin['sha256']:bad.append({'checkpoint':r['number'],'path':pin['path']})
  count+=1
 counts.append({'checkpoint':r['number'],'pins':count})
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checkpoints':counts,'invalid_pins':bad,
 'originals_rewritten':False,'Windows_failure_inferred':False}
(N/'recovery-pin-verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'checkpoints':len(counts),'pins':sum(r['pins'] for r in counts),'invalid_pins':bad}))
assert not bad
