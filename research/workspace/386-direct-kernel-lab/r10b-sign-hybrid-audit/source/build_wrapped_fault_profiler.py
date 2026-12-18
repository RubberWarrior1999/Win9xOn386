"""Link wrappers around the original exception objects; never rebuild their code."""
from lab import *
import subprocess,os,shutil
ns={'__name__':'definitions_only','__file__':__file__}
s=(O/'source/build_fault_profiler.py').read_text(encoding='utf-8')
exec(compile(s[:s.index("s=(BASE/'source/build_host_profiler.py')")],'fault-instrument-definitions','exec'),ns)
root=O/'emulator-trace-r2';root.mkdir(exist_ok=True)
old=O/'emulator-trace';meta=json.loads((old/'build.json').read_text())
raw=(old/'source/automation.c').read_text(encoding='utf-8')
raw=raw.replace('static w9f_fault w9f_faults[128];', 'static w9f_fault w9f_lastpf; static int w9f_have_lastpf; static uint32_t w9f_pf_ds,w9f_pf_es,w9f_pf_ss,w9f_pf_regs[8];\nstatic w9f_fault w9f_faults[128];',1)
marker=' if(vector!=6 && vector!=13 && vector!=8 && !(vector==14 && last->off==0x14f9))return;'
assert marker in raw
raw=raw.replace(marker,marker+r'''
 if(vector==14){
   w9f_have_lastpf=1;w9f_lastpf.vector=vector;w9f_lastpf.error=error;w9f_lastpf.cr2=cr2_value;w9f_lastpf.count++;
   for(j=0;j<8;j++)w9f_lastpf.before[j]=w9f_ring[(w9f_pos+j)&7];
   w9f_pf_ds=cpu_state.seg_ds.base;w9f_pf_es=cpu_state.seg_es.base;w9f_pf_ss=cpu_state.seg_ss.base;
   uint32_t r[8]={EAX,ECX,EDX,EBX,ESP,EBP,ESI,EDI};memcpy(w9f_pf_regs,r,sizeof(r));
 }
''',1)
marker='      else if(argc==2 && !strcmp(argv[1],"stats")){'
assert marker in raw
raw=raw.replace(marker,r'''
      else if(argc==2 && !strcmp(argv[1],"last")){
        w9f_insn *i=&w9f_lastpf.before[7];
        sb_printf(&resp,"{\"ok\":true,\"present\":%s,\"count\":%llu,\"error\":%u,\"cr2\":%u,\"cs\":%u,\"base\":%u,\"off\":%u,\"prefix\":%u,\"ds_base\":%u,\"es_base\":%u,\"ss_base\":%u,\"GPR_at_fault\":[%u,%u,%u,%u,%u,%u,%u,%u]}",w9f_have_lastpf?"true":"false",(unsigned long long)w9f_lastpf.count,w9f_lastpf.error,w9f_lastpf.cr2,i->selector,i->base,i->off,i->prefix,w9f_pf_ds,w9f_pf_es,w9f_pf_ss,w9f_pf_regs[0],w9f_pf_regs[1],w9f_pf_regs[2],w9f_pf_regs[3],w9f_pf_regs[4],w9f_pf_regs[5],w9f_pf_regs[6],w9f_pf_regs[7]);
      }
'''+marker,1)
raw+=r'''
extern int x86_int_external;
extern uint32_t abrt_error;
extern void __real_x86_int(int);
extern void __real_x86_doabrt(int);
extern void __real_x86_doabrt_2386(int);
void __wrap_x86_int(int n){if(!x86_int_external)w9f_event(n,0,cr2);__real_x86_int(n);}
void __wrap_x86_doabrt(int n){w9f_event(n,abrt_error,cr2);__real_x86_doabrt(n);}
void __wrap_x86_doabrt_2386(int n){w9f_event(n,abrt_error,cr2);__real_x86_doabrt_2386(n);}
'''
source=root/'automation.c';source.write_text(raw,encoding='utf-8')
args=next(r['compile_arguments'] for r in meta['changed_private_translation_units'] if Path(r['private']).name=='automation.c')[:]
obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH']
q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2000:]
rsp=(BASE/'emulator/private-link.rsp').read_text(encoding='utf-8')
for name,new in [('automation.obj',obj),('386.obj',old/'386.obj'),('386_dynarec.obj',old/'386_dynarec.obj')]:
    previous=str(BASE/'emulator'/name).replace('\\','/');assert previous in rsp;rsp=rsp.replace(previous,str(new).replace('\\','/'))
response=root/'link.rsp';response.write_text(rsp,encoding='utf-8')
app=root/'app';shutil.copytree(BASE/'emulator/app',app,dirs_exist_ok=True)
exe=app/'86Box-win9x-profiler.exe'
compiler=Path(args[0]).with_name('g++.exe');link=[str(compiler),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386']
q=subprocess.run(link,cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2000:]
save('emulator-trace-r2/build.json',{'private_executable':str(exe),'sha256':sha(exe),'exception_delivery_objects':'Original shared objects from the R10 link response, read-only; calls observed through GNU linker --wrap. Their implementation is not recompiled.','private_pre_instruction_objects':[str(old/'386.obj'),str(old/'386_dynarec.obj')],'private_automation_sha256':sha(source),'host_window_visible':False,'guest_writes_in_trace':False,'modeled_cycle_charge':0,'link_command':link})
print('Wrapped exception profiler built',sha(exe),flush=True)
