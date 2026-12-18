from pathlib import Path
import datetime,json,hashlib,shutil,sys
D=Path(__file__).resolve().parent;E=D.parent;S=E/'system-session-20261210-185350'
J=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
t=J(E/'ACTIVE-SYSTEM-NIGHT.json')
assert Path(t['session'])==S
p=Path(t['latest_checkpoint']);h=t['SHA256'];chain=[];seen={}
while p:
 assert sha(p.read_bytes())==h
 j=J(p);n=0
 for item in j['pins']:
  file=S/item['path'];v=file.read_bytes()
  assert len(v)==item['bytes'] and sha(v)==item['SHA256'],item
  seen[item['path']]=item['SHA256']
 for item in j['append_only_prefixes']:
  with (S/item['path']).open('rb') as f:assert sha(f.read(item['prefix_bytes']))==item['prefix_SHA256']
  n+=1
 chain.append(dict(id=j['number'],sha=h,pins=len(j['pins']),prefixes=n))
 prev=j['previous_checkpoint']
 if not prev:break
 p=S/prev['path'];h=prev['SHA256']
assert [i['id'] for i in chain]==list(range(8,0,-1))
assert sha(Path(j['session']['previous_checkpoint']).read_bytes())==j['session']['previous_checkpoint_SHA256']
assert sha((S/'guest-system-r3/R10EUX.EXE').read_bytes())==J(S/'guest-system-r3/build.json')['exe_SHA256']
v=J(S/'system-coordinator-state.json')
assert v['kind']=='Me12_protocol_returned' and v['shutdown'] and not v['failure']
ref=E/'windows/me-system-12b'
runtime={p.name:sha(p.read_bytes()) for p in ref.iterdir() if p.suffix in ['.json','.zlib','.png','.bin'] and p.name!='process.json'}
assert J(ref/'results.json')['native_shutdown_verified']
first=[json.loads(x) for x in (E/'resource-samples.jsonl').read_text().splitlines() if '9X-30min-' in x][0]
out=dict(start='2026-12-12T22:51:40Z',end='2026-12-12T23:21:40Z',start_free=205935648768,first_scan=first['session_allocated_bytes'],historic_chain=chain,distinct_pins=len(seen),previous_session_end=Z if (Z:=t['deadline_UTC']) else None,old_status_stale=True,post_checkpoint_coordinator=v,r3_files=runtime,raw_not_touched=True)
(D/'recovery.json').open('x').write(json.dumps(out,indent=2))
print(len(seen),sum(i['pins'] for i in chain),len(runtime),first['session_allocated_bytes'])
