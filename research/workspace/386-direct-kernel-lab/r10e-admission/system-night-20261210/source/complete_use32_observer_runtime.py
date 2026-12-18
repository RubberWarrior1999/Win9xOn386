"""Resume only runtime hardlinks after a filesystem denial; no relink/VM."""
from pathlib import Path
import sys,json,hashlib,os,datetime
N=Path(__file__).resolve().parents[1];E=N.parent
sys.path.insert(0,str(E/'source'));from resources import require,sample
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
root=N/'emulator-use32-counters';app=root/'app';exe=app/'86Box-win9x-profiler.exe';prior=E/'integration-round2/emulator-guid-bind'
q=json.loads((N/'observer-USE32-COFF-qualification-r3.json').read_text());unit=json.loads((N/'observer-USE32-native-unit-qualification.json').read_text())
m=json.loads((root/'compile-manifest.json').read_text());assert q['changed_function']==['w9p_tick'] and unit['passed']==20
assert sha(root/'automation.obj')==m['object_SHA256']==q['new_object_SHA256'];assert sha(prior/'automation.obj')==q['old_object_SHA256']
assert not(root/'build.json').exists();assert exe.exists() and exe.stat().st_size<100_000_000
assert (root/'link.log').read_text()==''
for p in m['pinned_other_link_inputs']:assert sha(p['path'])==p['sha256'],p['path']
require('complete-private-observer-runtime-links',80_000_000)
dep=json.loads((N/'host-runtime-dependencies.json').read_text());runtime=Path(dep['runtime_source']);links=[]
for d in dep['dependencies']:
 source=runtime/d['name'];assert sha(source)==d['SHA256'];dest=app/d['name']
 if dest.exists():assert os.path.samefile(source,dest) and sha(dest)==d['SHA256']
 else:os.link(source,dest)
 assert sha(dest)==d['SHA256'];links.append({'name':d['name'],'SHA256':d['SHA256'],'new_payload_copy_bytes':0})
plugins=Path(dep['plugin_root']);conf=app/'qt.conf';assert not conf.exists()
conf.write_text('[Paths]\nPlugins='+plugins.as_posix()+'\n',encoding='utf-8')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exe':str(exe),'exe_SHA256':sha(exe),'exe_bytes':exe.stat().st_size,
 'source_SHA256':sha(root/'automation.c'),'object_SHA256':sha(root/'automation.obj'),'parent_EXE_SHA256':sha(prior/'app/86Box-win9x-profiler.exe'),
 'only_changed_translation_unit':'automation.c','only_normalized_changed_function':'w9p_tick',
 'other_link_inputs_verified':m['pinned_other_link_inputs'],'CPU_objects_unchanged':True,
 'COFF_qualification_SHA256':sha(N/'observer-USE32-COFF-qualification-r3.json'),
 'native_unit_qualification_SHA256':sha(N/'observer-USE32-native-unit-qualification.json'),
 'runtime_hardlinks':links,'qt_conf_SHA256':sha(conf),'plugins':str(plugins),'VM_started':False,
 'native_emulator_positive_control_required':True,'guest_writes_or_CPU_cycle_changes':False,'old_EXE_and_ISO_untouched':True,
 'resume_reason':'initial link succeeded; first NTFS hardlink denied by filesystem permissions; no link/build/VM repeated'}
(root/'build.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
sample('private-observer-runtime-complete',scan=True)
print(json.dumps({'exe_SHA256':out['exe_SHA256'],'EXE_bytes':out['exe_bytes'],'hardlinks':len(links),'payload_copied':0,'VM_started':False}))
