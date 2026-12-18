"""Derive the Am386 controller from the preserved Cx486DLC control recipe."""
from pathlib import Path
import hashlib,json,ast,datetime
R=Path(__file__).resolve().parents[1];p=R/'source/run_application_r5.py';raw=p.read_bytes()
manifest=json.loads((R/'Me9-validation-checkpoint-09-final.json').read_text())
pins={k.replace('\\','/'):v for k,v in manifest['files'].items()}
assert hashlib.sha256(raw).hexdigest()==pins['integration-round2/source/run_application_r5.py']
s=raw.decode().replace('\r\n','\n');changes=[]
def change(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new);changes.append({'before':old,'after':new})
change("assert tag.startswith('me-apps-')","assert tag=='me-apps-10'")
change("assert '486DLC' in initial['cpu_family'].upper()", "assert initial['cpu_family']=='Am386DX'")
change("try:\n initial=c.command('info')", "from application_r6_services import install as install_R6_services\ninstall_R6_services(globals())\n\ntry:\n initial=c.command('info')")
change("targets += [(row['id'],soundbase+row['RVA'],row['argc'],-1,-1,row['outarg'])for row in layout['rows']]", "targets += [(row['id'],soundbase+row['RVA'],row['argc'],-1,-1,row['outarg'])for row in layout['rows']]\n    targets += [(15,0x49df1d,0,-1,-1,-1)]")
ast.parse(s);dest=R/'source/run_application_r6.py';assert not dest.exists();dest.open('x',encoding='utf-8').write(s)
meta={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent_source_SHA256':hashlib.sha256(raw).hexdigest(),'new_source_SHA256':hashlib.sha256(s.encode()).hexdigest(),'changes':changes,'one_VM_one_TCP':True,'hidden_VM':True,'new_services_RPCs_on_install':0,'native_hardware_inspection_and_preflight_gates_retained':True,'FormCreate_marker_is_entry_only_until_byte_and_return_qualification':True,'original_windows_and_game_unchanged':True}
(R/'application-r6-controller-build.json').open('x',encoding='utf-8').write(json.dumps(meta,indent=2));print('Am386 controller derived;4 explicit changes, AST valid, no VM launched.')
