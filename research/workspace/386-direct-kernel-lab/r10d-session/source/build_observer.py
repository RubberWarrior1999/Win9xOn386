"""Build only a private automation TU, sharing unchanged DLLs and CPU objects."""
from pathlib import Path
import json,sys,os,subprocess,hashlib,shutil
from resources import require
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';C=P/'r10c-generated-code-contracts';O=P/'r10d-session';v3='--full-lifetime' in sys.argv;v2=v3 or '--materialized-flags' in sys.argv;root=O/('emulator-v3' if v3 else 'emulator-v2' if v2 else 'emulator');root.mkdir(exist_ok=True)
require('private-observer-build',150_000_000)
s=(C/'emulator-contracts/automation.c').read_text()
if v2:
 s=s.replace('#include "cpu.h"','#include "cpu.h"\nextern uint8_t znptable8[256];\n#include "x86_flags.h"',1)
 needle='static void w9c_fill(uint32_t*w,uint32_t off,uint32_t pref){'
 helper='static uint16_t w9h_flags_view(void){uint16_t f=cpu_state.flags&~0x8d5;if(CF_SET())f|=C_FLAG;if(PF_SET())f|=P_FLAG;if(AF_SET())f|=A_FLAG;if(ZF_SET())f|=Z_FLAG;if(NF_SET())f|=N_FLAG;if(VF_SET())f|=V_FLAG;return f;}\n'
 s=s.replace(needle,helper+needle,1).replace('off,pref,cpu_state.flags,cpu_state.eflags','off,pref,w9h_flags_view(),cpu_state.eflags',1)

s=s.replace('ph<=8','ph<=16')
s=s.replace('[9][42]','[17][42]').replace('p<9;p++','p<17;p++').replace('if(n>8)respond_error("phase range")','if(n>16)respond_error("phase range")')
# Extend only the previous phase-7 observations, not their claimed completeness.
s=s.replace('w9j_phase!=7 ||','(w9j_phase!=7 && w9j_phase<9) ||')
s=s.replace('phase7 REP MOVS/STOS','phase7 and9-16 REP MOVS/STOS')
extra=r'''
/* Bounded per-event generated-PF evidence. No handler or PTE modifications. */
#define W9H_MAX 65536
#define W9H_DEPTH 64
#define W9H_TRACE 4096
typedef struct {uint32_t object,phase,error,returned,retry_seen,retry_ok,entry_seen,pre[64],fault[64],entry[64],resume[64],after_tables[4];} w9h_event;
static w9h_event w9h_events[W9H_MAX];
static unsigned w9h_used,w9h_dropped,w9h_depth,w9h_depth_dropped;
static int w9h_stack[W9H_DEPTH],w9h_retry=-1;
static uint32_t w9h_before[64];static int w9h_before_valid;
static uint32_t w9h_trace[4][W9H_TRACE][64];static unsigned w9h_trace_used[4],w9h_trace_total[4];static int w9h_trace_owner[4]={-1,-1,-1,-1};
static void w9h_tables(w9h_event*e){uint32_t*p=e->after_tables,a=e->fault[10];p[0]=(e->fault[11]&0xfffff000)+4*(a>>22);p[1]=w9c_phys(p[0]);p[2]=p[3]=0xffffffff;if(p[1]&1){p[2]=(p[1]&0xfffff000)+4*((a>>12)&1023);p[3]=w9c_phys(p[2]);}}
static void w9h_pre(uint32_t off,uint32_t pref){
 for(int d=(int)w9h_depth-1;d>=0;d--){w9h_event*e=&w9h_events[w9h_stack[d]];
  if(!e->entry_seen){w9c_fill(e->entry,off,pref);e->entry_seen=1;}
  int slot=(e->error>=4&&e->error<=7)?(int)e->error-4:-1;
  if(slot>=0&&w9h_trace_owner[slot]==w9h_stack[d]){w9h_trace_total[slot]++;if(w9h_trace_used[slot]<W9H_TRACE)w9c_fill(w9h_trace[slot][w9h_trace_used[slot]++],off,pref);}
  uint32_t*o=e->fault;
  if(CS==o[0]&&cs==o[1]&&cr3==o[11]&&SS==o[18]&&cpu_state.seg_ss.base==o[19]&&ESP==o[26]){
   w9c_fill(e->resume,off,pref);e->returned=off==o[5]?1:2;w9h_tables(e);w9h_retry=w9h_stack[d];
   /* Preserve unresolved inner contexts rather than silently replacing them. */
   for(unsigned j=d+1;j<w9h_depth;j++)w9h_events[w9h_stack[j]].returned=3;
   w9h_depth=d;break;
  }
 }
 w9h_before_valid=w9u_active>=0&&cs==w9u_blocks[w9u_active].base;
 if(w9h_before_valid)w9c_fill(w9h_before,off,pref);
}
static void w9h_fault(int vector,uint32_t error,uint32_t off,uint32_t pref){
 if(vector!=14||w9u_active<0||cs!=w9u_blocks[w9u_active].base)return;
 if(w9h_used==W9H_MAX){w9h_dropped++;return;}
 unsigned id=w9h_used++;w9h_event*e=&w9h_events[id];e->object=w9u_active;e->phase=w9j_phase;e->error=error;
 if(w9h_before_valid)memcpy(e->pre,w9h_before,256);w9c_fill(e->fault,off,pref);e->fault[30]=error;
 int slot=error>=4&&error<=7?(int)error-4:-1;if(slot>=0&&w9h_trace_owner[slot]<0)w9h_trace_owner[slot]=id;
 if(w9h_depth<W9H_DEPTH)w9h_stack[w9h_depth++]=id;else{w9h_depth_dropped++;e->returned=4;}
}
static void w9h_result(uint32_t linear,uint16_t selector,uint32_t off,uint32_t pref,int mode,int ok){
 if(w9h_retry<0)return;w9h_event*e=&w9h_events[w9h_retry];if(selector==e->resume[0]&&linear==e->resume[1]+e->resume[5]){e->retry_seen=1;e->retry_ok=ok;w9h_retry=-1;}
}
'''
needle='static void w9c_pre(uint32_t off,uint32_t pref){'
assert needle in s;s=s.replace(needle,extra+'\n'+needle,1)
s=s.replace(' w9e_pre(off,pref);',' w9e_pre(off,pref);\n w9h_pre(off,pref);',1)
s=s.replace(' w9e_fault(vector,error,last->off,last->prefix);',' w9e_fault(vector,error,last->off,last->prefix);\n w9h_fault(vector,error,last->off,last->prefix);',1)
s=s.replace('static void w9e_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);','static void w9e_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);\nstatic void w9h_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);',1)
s=s.replace('    w9e_result(linear,selector,off,prefix,mode,ok);','    w9e_result(linear,selector,off,prefix,mode,ok);\n    w9h_result(linear,selector,off,prefix,mode,ok);',1)
cmd=r'''
    if(!strcmp(argv[0],"w9h")){
     resp.len=0;
     if(argc==2&&!strcmp(argv[1],"metadata")){sb_printf(&resp,"{\"ok\":true,\"records\":%u,\"dropped\":%u,\"unresolved_depth\":%u,\"depth_dropped\":%u,\"capacity\":%u,\"trace\":[",w9h_used,w9h_dropped,w9h_depth,w9h_depth_dropped,W9H_MAX);for(int i=0;i<4;i++)sb_printf(&resp,"%s{\"error\":%u,\"event\":%d,\"retained\":%u,\"total\":%u}",i?",":"",i+4,w9h_trace_owner[i],w9h_trace_used[i],w9h_trace_total[i]);sb_printf(&resp,"]}");}
     else if(argc==4&&!strcmp(argv[1],"events")){unsigned at=strtoul(argv[2],NULL,0),n=strtoul(argv[3],NULL,0);if(n>32)n=32;sb_printf(&resp,"{\"ok\":true,\"records\":[");for(unsigned i=at;i<w9h_used&&i<at+n;i++){w9h_event*e=&w9h_events[i];sb_printf(&resp,"%s{\"index\":%u,\"object\":%u,\"phase\":%u,\"error\":%u,\"return_kind\":%u,\"retry_seen\":%u,\"retry_ok\":%u,\"entry_seen\":%u,\"pre\":",i==at?"":",",i,e->object,e->phase,e->error,e->returned,e->retry_seen,e->retry_ok,e->entry_seen);w9m_array(e->pre,64);sb_printf(&resp,",\"fault\":");w9m_array(e->fault,64);sb_printf(&resp,",\"handler_entry\":");w9m_array(e->entry,64);sb_printf(&resp,",\"first_return\":");w9m_array(e->resume,64);sb_printf(&resp,",\"fault_page_at_return\":");w9m_array(e->after_tables,4);sb_printf(&resp,"}");}sb_printf(&resp,"]}");}
     else if(argc==5&&!strcmp(argv[1],"trace")){unsigned k=strtoul(argv[2],NULL,0),at=strtoul(argv[3],NULL,0),n=strtoul(argv[4],NULL,0);if(k>3)respond_error("trace index");else{if(n>128)n=128;sb_printf(&resp,"{\"ok\":true,\"records\":[");for(unsigned i=at;i<w9h_trace_used[k]&&i<at+n;i++){if(i!=at)sb_printf(&resp,",");w9m_array(w9h_trace[k][i],64);}sb_printf(&resp,"]}");}}
     else respond_error("w9h metadata | events first count | trace slot first count");
    }else '''
needle='    if(!strcmp(argv[0],"w9estore"))';assert needle in s;s=s.replace(needle,cmd+needle.lstrip(),1)
if v2:
 s=s.replace('entry_seen,pre[64],fault[64]','entry_seen,pre_extra[16],pre[64],fault[64]',1)
 s=s.replace('static uint32_t w9h_before[64];','static uint32_t w9h_before[64],w9h_before_extra[16];',1)
 s=s.replace('if(w9h_before_valid)w9c_fill(w9h_before,off,pref);','if(w9h_before_valid){w9c_fill(w9h_before,off,pref);for(int j=0;j<16;j++)w9h_before_extra[j]=0xffffffff;uint32_t a=w9h_before[32],b=w9h_before[33];if((a&4095)<1)w9c_page(a-1,w9h_before_extra);if((b&4095)<3)w9c_page(b-3,w9h_before_extra+4);if((a&4095)>4092)w9c_page(a+3,w9h_before_extra+8);if((b&4095)>4092)w9c_page(b+3,w9h_before_extra+12);}',1)
 s=s.replace('if(w9h_before_valid)memcpy(e->pre,w9h_before,256);','if(w9h_before_valid){memcpy(e->pre,w9h_before,256);memcpy(e->pre_extra,w9h_before_extra,64);}',1)
 s=s.replace('w9m_array(e->pre,64);sb_printf(&resp,",\\\"fault\\\":");','w9m_array(e->pre,64);sb_printf(&resp,",\\\"pre_extra_pages\\\":");w9m_array(e->pre_extra,16);sb_printf(&resp,",\\\"fault\\\":");',1)
if v3:
 s=s.replace('#define W9E_CHANGES 256','#define W9E_CHANGES 1024').replace('#define W9E_STORES 4096','#define W9E_STORES 16384')
 s=s.replace('(w9j_phase!=7 && w9j_phase<9) || ','').replace('phase7 and9-16 REP MOVS/STOS','all observed phases REP MOVS/STOS')
source=root/'automation.c';source.write_text(s,encoding='utf-8');meta=json.loads((B/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH']
q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-5000:]
rsp=(C/'emulator-contracts/link.rsp').read_text().replace(str(C/'emulator-contracts/automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';app.mkdir(exist_ok=True)
links=[]
for f in ([] if v2 else (C/'emulator-contracts/app').iterdir()):
 if f.is_file() and f.suffix.lower()!='.exe':
  dest=app/f.name
  if not dest.exists():
   try:os.link(f,dest)
   except PermissionError:shutil.copyfile(f,dest)
  links.append({'source':str(f),'private_link':str(dest),'hardlinked':os.path.samefile(f,dest),'bytes':f.stat().st_size})
(root/'shared-files.json').write_text(json.dumps(links,indent=2),encoding='utf-8')
exe=app/'86Box-win9x-profiler.exe'
q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-5000:]
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
(root/'build.json').write_text(json.dumps({'exe_sha256':sha(exe),'source_sha256':sha(source),'CPU_objects_changed':False,'flags_materialized_without_state_writes':v2,'lifetime_all_phases':v3,'first_writer_capacity':1024 if v3 else 256,'REP_store_capacity':16384 if v3 else 4096,'dependency_directory':str(O/'emulator/app'),'phase_capacity':16,'fault_capacity':65536,'handler_steps_retained_per_error':4096,'shared_DLL_bytes':sum(x['bytes'] for x in links)},indent=2),encoding='utf-8')
print('Private observer built',sha(exe),flush=True)
