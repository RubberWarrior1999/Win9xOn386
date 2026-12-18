"""Compile only automation.c; defer linking until independent COFF comparison."""
from pathlib import Path
import sys,json,hashlib,subprocess,os,re,datetime
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent
sys.path.insert(0,str(E/'source'));from resources import require,sample
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
prior=P/'r10e-admission/integration-round2/emulator-guid-bind';meta=json.loads((prior/'build.json').read_text())
source=prior/'automation.c';assert sha(source)==meta['source_sha256']
root=N/'emulator-use32-counters';assert not root.exists(),'preserve previous build attempt'
require('private-USE32-counter-observer-compile',140_000_000);root.mkdir()
s=source.read_text();old='if (!w9p_enabled || mode != 16) return;';new='if (!w9p_enabled || (mode != 16 && mode != 32)) return;'
assert s.count(old)==1;s=s.replace(old,new);src=root/'automation.c';src.write_text(s,encoding='utf-8')
base=json.loads((P/'r10b-sign-hybrid-audit/emulator-trace/build.json').read_text())
args=next(x['compile_arguments'] for x in base['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:]
obj=root/'automation.obj'
for flag,value in [('-o',str(obj)),('-c',str(src)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=value
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env.get('PATH','')
pins=meta['link_inputs'];changed=[]
for pin in pins:
 actual=sha(pin['path'])
 if actual!=pin['sha256']:changed.append({'path':pin['path'],'expected':pin['sha256'],'actual':actual})
assert not changed,('pinned link input changed; do not rebuild with mixed evidence',changed)
q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True)
(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent_build':str(prior/'build.json'),
 'parent_build_SHA256':sha(prior/'build.json'),'parent_source_SHA256':sha(source),'source_SHA256':sha(src),
 'single_source_change':{'old':old,'new':new},'compile_arguments':args,'compiler_SHA256':sha(args[0]),
 'compile_returncode':q.returncode,'pinned_other_link_inputs':pins,'CPU_objects_unchanged':True,
 'independent_text_and_data_equivalence_required_before_link':True,'VM_started':False,'guest_or_model_cycle_changes':False}
if q.returncode==0:out['object_SHA256']=sha(obj)
(root/'compile-manifest.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
assert q.returncode==0,q.stderr[-4000:]
print(json.dumps({'compiled':True,'other_pinned_inputs':len(pins),'object_bytes':obj.stat().st_size,'linked':False}))
