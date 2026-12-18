"""Link only after qualified COFF and native counter controls; never launch."""
from pathlib import Path
import sys,json,subprocess,hashlib,datetime,os
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent
sys.path.insert(0,str(E/'source'));from resources import require,sample
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
root=N/'emulator-use32-counters';prior=E/'integration-round2/emulator-guid-bind'
q=json.loads((N/'observer-USE32-COFF-qualification-r2.json').read_text());unit=json.loads((N/'observer-USE32-native-unit-qualification.json').read_text())
assert q['changed_function']==['w9p_tick'] and unit['passed']==20
m=json.loads((root/'compile-manifest.json').read_text());assert sha(root/'automation.obj')==m['object_SHA256']==q['new_object_SHA256']
assert sha(prior/'automation.obj')==q['old_object_SHA256'];assert not(root/'build.json').exists()
require('link-private-USE32-observer',140_000_000)
for p in m['pinned_other_link_inputs']:assert sha(p['path'])==p['sha256'],p['path']
rsp=(prior/'link.rsp').read_text();needle=str(prior/'automation.obj').replace('\\','/');assert rsp.count(needle)==1
rsp=rsp.replace(needle,str(root/'automation.obj').replace('\\','/'));response=root/'link.rsp';response.write_text(rsp)
args=m['compile_arguments'];env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env.get('PATH','')
app=root/'app';app.mkdir();exe=app/'86Box-win9x-profiler.exe'
command=[str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386']
run=subprocess.run(command,cwd=root,env=env,capture_output=True,text=True)
(root/'link.log').write_text(run.stdout+run.stderr,encoding='utf-8');assert run.returncode==0,run.stderr[-4000:]
for p in m['pinned_other_link_inputs']:assert sha(p['path'])==p['sha256'],p['path']
dependencies=json.loads((N/'host-runtime-dependencies.json').read_text());runtime=Path(dependencies['runtime_source']);links=[]
for d in dependencies['dependencies']:
 source=runtime/d['name'];assert sha(source)==d['SHA256'];dest=app/d['name'];os.link(source,dest)
 assert sha(dest)==d['SHA256'];links.append({'name':d['name'],'SHA256':d['SHA256'],'new_payload_copy_bytes':0})
plugins=Path(dependencies['plugin_root']);(app/'qt.conf').write_text('[Paths]\nPlugins='+plugins.as_posix()+'\n',encoding='utf-8')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exe':str(exe),'exe_SHA256':sha(exe),'exe_bytes':exe.stat().st_size,
 'source_SHA256':sha(root/'automation.c'),'object_SHA256':sha(root/'automation.obj'),'parent_EXE_SHA256':sha(prior/'app/86Box-win9x-profiler.exe'),
 'only_changed_translation_unit':'automation.c','only_normalized_changed_function':'w9p_tick',
 'other_link_inputs_verified_before_and_after':m['pinned_other_link_inputs'],'CPU_objects_unchanged':True,
 'link_command':command,'COFF_qualification_SHA256':sha(N/'observer-USE32-COFF-qualification-r2.json'),
 'native_unit_qualification_SHA256':sha(N/'observer-USE32-native-unit-qualification.json'),
 'runtime_hardlinks':links,'plugins':str(plugins),'VM_started':False,'native_emulator_positive_control_required':True,
 'guest_writes_or_CPU_cycle_changes':False,'old_EXE_and_ISO_untouched':True}
(root/'build.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
sample('private-USE32-observer-linked',scan=True)
print(json.dumps({'exe_SHA256':out['exe_SHA256'],'new_EXE_bytes':out['exe_bytes'],'unchanged_link_inputs':len(m['pinned_other_link_inputs']),'VM_started':False}))
