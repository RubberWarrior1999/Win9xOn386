"""Regression for the actual Me6 read-error defect; no emulator required."""
from pathlib import Path
import ast,io,json
path=Path(__file__).with_name('run_cx486_application.py');tree=ast.parse(path.read_text());fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='diagnostic_rpc');namespace={'json':json};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(path),'exec'),namespace)
class Transport:
 def __init__(self,responses):self.input=io.BytesIO(('\n'.join(json.dumps(r)for r in responses)+'\n').encode());self.commands=[]
 def write(self,b):self.commands.append(b)
 def flush(self):pass
 def readline(self):return self.input.readline()
class Client:pass
c=Client();c.f=Transport([{'ok':True,'data':'90'},{'ok':False,'error':'no page at linear0xC292F070'},{'ok':True,'eip':0xc000bdf8}]);namespace['c']=c
answers=[namespace['diagnostic_rpc'](s)for s in ['memr 4096 1 linear 1','memr 0xc292f070 256 linear 1','regs']]
assert answers[0]['ok']and not answers[1]['ok']and answers[2]['ok']and len(c.f.commands)==3
out=path.parents[1]/'diagnostic-read-regression.json';out.write_text(json.dumps({'success_read_preserved':True,'unmapped_read_returned_without_exception':True,'following_register_request_still_processed':True,'responses':answers,'one_existing_transport':True},indent=2))
print('Regression passed: success → no-page → registers, same transport, no fatal diagnostic assertion.')
