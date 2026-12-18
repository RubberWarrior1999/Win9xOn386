"""Keep the Me9-used controller intact; create an unrun future controller."""
from pathlib import Path
import hashlib,json
S=Path(__file__).resolve().parent;p=S/'run_me_binding.py';raw=p.read_bytes();s=raw.decode()
needle=" write(f'windows/{tag}/generator-dump-complete.json',"
assert s.count(needle)==1
insert=" from export_handler_traces import export_handler_traces\n traces=export_handler_traces(rpc,case,read(f'windows/{tag}/full-PF-scope.json'))\n write(f'windows/{tag}/handler-trace-export.json',{'traces':traces,'export_complete':True,'UID':uid.hex()})\n"
out=S/'run_me_binding_v2.py';assert not out.exists();out.write_text(s.replace(needle,insert+needle),encoding='utf-8')
compile(out.read_text(),'unrun-controller-v2','exec')
assert hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256(raw).digest()
(S.parent/'handler-export-revision.json').write_text(json.dumps({'used_controller_sha256':hashlib.sha256(raw).hexdigest(),'future_controller_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'historical_source_unchanged':True,'new_controller_run_in_VM':False,'Me9_missing_payload_recovered':False},indent=2))
print('Future controller prepared; historical Me9 evidence gap remains explicit.')
