"""Append a bounded passive window observer; preserve all CPU/link inputs."""
import sys
from pathlib import Path
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
import subprocess,re
I=E/'integration-round1';root=I/'emulator';root.mkdir(exist_ok=True)
assert not (root/'build.json').exists()
require('R10e-DIB-window-observer',130_000_000)
s=(E/'emulator-api/automation.c').read_text()
needle='int w9f_enabled=0;';assert s.count(needle)==1
s=s.replace(needle,(I/'source/w9a.inc').read_text()+'\n'+needle,1)
needle=' if(!w9f_enabled)return;\n w9f_ring';assert s.count(needle)==1
s=s.replace(needle,' if(!w9f_enabled)return;\n if(wa_on){wa_pre(off,prefix);return;}\n w9f_ring',1)
needle=' if(!w9f_enabled)return;\n w9f_insn *last';assert s.count(needle)==1
s=s.replace(needle,' if(!w9f_enabled)return;\n if(wa_on){wa_fault(vector,error,cr2_value);return;}\n w9f_insn *last',1)
needle='    if(!strcmp(argv[0],"eapi"))';assert s.count(needle)==1
s=s.replace(needle,(I/'source/w9a_commands.inc').read_text()+'\n'+needle,1)
src=root/'automation.c';src.write_text(s,encoding='utf-8')
meta=json.loads((B/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(src)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH']
rsp=(D/'emulator-v3/link.rsp').read_text().replace(str(D/'emulator-v3/automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp)
inputs=[Path(x) for x in re.findall(r'"([^"\r\n]+\.obj)"',rsp) if Path(x)!=obj];pinned=[{'path':str(p),'sha256':sha(p)} for p in inputs]
q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-6000:]
app=root/'app';app.mkdir(exist_ok=True);exe=app/'86Box-win9x-profiler.exe'
q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-6000:]
for p in pinned:assert sha(p['path'])==p['sha256'],p['path']
write('integration-round1/emulator/build.json',{'source_sha256':sha(src),'exe_sha256':sha(exe),'only_changed_TU':'automation.c','CPU_objects_unchanged':True,'link_inputs':pinned,'guest_writes':False,'bounded_window_records':1024,'bounded_function_records':1024,'bounded_fault_records':32,'TSC_domain':'Same pinned 86Box interpreter, pre-instruction host tsc; not physical hardware or Windows wall-clock','historical_collectors_bypassed_when_w9a_enabled':True})
sample('R10e-DIB-observer-built',True);print('Built',sha(exe),flush=True)
