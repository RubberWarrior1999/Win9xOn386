"""Build one private automation TU; share immutable DLLs, pin link inputs for R10e."""
from common import *
from resources import require,sample
import os,subprocess
require('build-private-API-observer',130_000_000)
root=O/'emulator-api';root.mkdir(exist_ok=True);src=root/'automation.c'
if src.exists():
 assert not (root/'build.json').exists(),'Do not overwrite a completed executable revision.'
 old=root/'failed-build-1';old.mkdir(exist_ok=True)
 for name in ['automation.c','compile.log']:
  p=root/name
  if p.exists() and not (old/name).exists():(old/name).write_bytes(p.read_bytes())
s=(D/'emulator-v3/automation.c').read_text();needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s
s=s.replace(needle,(O/'source/api_observer.inc').read_text()+'\n'+needle+'\n ea_pre(off,pref);',1)
s=s.replace('ph>=1&&ph<=16','ph>=1&&(ph<=16||ph==90)').replace('p==ph&&done==ph-1&&heart','p==ph&&done==(ph==90?0:ph-1)&&heart')
needle='    if(!strcmp(argv[0],"w9h"))';assert needle in s;s=s.replace(needle,(O/'source/api_commands.inc').read_text()+'\n'+needle,1);src.write_text(s,encoding='utf-8')
meta=json.loads((B/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(src)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH']
rsp=(D/'emulator-v3/link.rsp').read_text().replace(str(D/'emulator-v3/automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp)
import re
inputs=[Path(x) for x in re.findall(r'"([^"\r\n]+\.obj)"',rsp) if Path(x)!=obj];pinned=[{'path':str(p),'sha256':sha(p),'mtime_ns':p.stat().st_mtime_ns} for p in inputs]
q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-5000:]
app=root/'app';app.mkdir(exist_ok=True);exe=app/'86Box-win9x-profiler.exe'
q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-5000:]
for p in pinned:assert sha(p['path'])==p['sha256'],'Concurrent link input modification: '+p['path']
write('emulator-api/build.json',{'exe_sha256':sha(exe),'source_sha256':sha(src),'changed_TU':'private automation.c only','CPU_source_or_object_modified_by_this_project':False,'link_input_hashes':pinned,'source_observer':str(D/'emulator-v3/automation.c'),'source_observer_sha256':sha(D/'emulator-v3/automation.c'),'DLL_directory':str(D/'emulator/app'),'CPU_object_historical_identity_not_assumed_from_mtime':True,'API_trace_capacity':8192,'API_pending_capacity':128,'guest_hooks_or_Windows_IAT_changes':False});sample('API-observer-built',True);print('Built private API observer',sha(exe),flush=True)
