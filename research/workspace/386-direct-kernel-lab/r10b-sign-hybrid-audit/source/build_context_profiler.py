"""Read-only raw-RAM page-table snapshots at fault time and real-mode probe trace."""
from lab import *
import subprocess,os,shutil
root=O/'emulator-context';root.mkdir(exist_ok=True)
fields=['cs','cs_base','cs_limit','cs_access','cs_ar_high','pc','prefix','flags_low_raw','flags_high_raw','cr0','cr2','cr3','ds','ds_base','ds_limit','es','es_base','es_limit','ss','ss_base','ss_limit','ss_ar_high','eax','ecx','edx','ebx','esp','ebp','esi','edi','error','emu_ms','source_linear','destination_linear','fault_PDE_address','fault_PDE','fault_PTE_address','fault_PTE','code_PDE_address','code_PDE','code_PTE_address','code_PTE','source_PDE_address','source_PDE','source_PTE_address','source_PTE','destination_PDE_address','destination_PDE','destination_PTE_address','destination_PTE','ivt6','code_u32_0','code_u32_1','code_u32_2','code_u32_3','code_u32_4','code_u32_5','code_u32_6','code_u32_7','stack_u32_0','stack_u32_1','stack_u32_2','stack_u32_3','instruction_serial']
assert len(fields)==64
extra=r'''
extern int w9f_enabled;
extern uint32_t abrt_error;
static uint32_t w9c_real[1024][64],w9c_probe[256][64],w9c_firstpf[64],w9c_lastpf[64],w9c_gp[64];
static uint64_t w9c_real_n,w9c_pf_n,w9c_gp_n,w9c_serial;
static unsigned w9c_probe_n;static int w9c_probe_active;
static uint32_t w9c_phys(uint32_t a){uint32_t v=0xffffffff;if((uint64_t)a+4<=((uint64_t)mem_size<<10))memcpy(&v,ram+a,4);return v;}
static void w9c_page(uint32_t linear,uint32_t *p){
 p[0]=p[1]=p[2]=p[3]=0xffffffff;if(!(cr0&0x80000000))return;
 p[0]=(cr3&0xfffff000)+4*(linear>>22);p[1]=w9c_phys(p[0]);
 if(p[1]&1){p[2]=(p[1]&0xfffff000)+4*((linear>>12)&1023);p[3]=w9c_phys(p[2]);}
}
static uint32_t w9c_translate(uint32_t a){if(!(cr0&0x80000000))return a;uint32_t p[4];w9c_page(a,p);if(p[1]!=0xffffffff&&(p[1]&1)&&(p[3]&1))return(p[3]&0xfffff000)|(a&4095);return 0xffffffff;}
static void w9c_fill(uint32_t*w,uint32_t off,uint32_t pref){
 uint32_t raw[34]={CS,cpu_state.seg_cs.base,cpu_state.seg_cs.limit,cpu_state.seg_cs.access,cpu_state.seg_cs.ar_high,off,pref,cpu_state.flags,cpu_state.eflags,cr0,cr2,cr3,DS,cpu_state.seg_ds.base,cpu_state.seg_ds.limit,ES,cpu_state.seg_es.base,cpu_state.seg_es.limit,SS,cpu_state.seg_ss.base,cpu_state.seg_ss.limit,cpu_state.seg_ss.ar_high,EAX,ECX,EDX,EBX,ESP,EBP,ESI,EDI,abrt_error,(uint32_t)emu_ms,0,0};
 memcpy(w,raw,sizeof(raw));int a32=!!(cpu_state.seg_cs.ar_high&0x40);uint32_t px=pref;
 for(int j=0;j<4;j++){unsigned b=px&255;px>>=8;if(b==0x67)a32=!a32;else if(b!=0xf3&&b!=0xf2&&b!=0x66&&b!=0x26&&b!=0x36&&b!=0x3e&&b!=0x64&&b!=0x65&&b!=0xf0)break;}
 w[32]=cpu_state.seg_ds.base+(a32?ESI:(ESI&65535));w[33]=cpu_state.seg_es.base+(a32?EDI:(EDI&65535));
 w9c_page(cr2,w+34);w9c_page(cpu_state.seg_cs.base+off,w+38);w9c_page(w[32],w+42);w9c_page(w[33],w+46);w[50]=w9c_phys(24);
 uint32_t phys=w9c_translate(cpu_state.seg_cs.base+off);for(int j=0;j<8;j++)w[51+j]=(phys!=0xffffffff&&(phys&4095)+j*4<=4092)?w9c_phys(phys+j*4):0xffffffff;
 uint32_t stack=cpu_state.seg_ss.base+((cpu_state.seg_ss.ar_high&0x40)?ESP:(ESP&65535));phys=w9c_translate(stack);for(int j=0;j<4;j++)w[59+j]=(phys!=0xffffffff&&(phys&4095)+j*4<=4092)?w9c_phys(phys+j*4):0xffffffff;w[63]=(uint32_t)w9c_serial;
}
static void w9c_pre(uint32_t off,uint32_t pref){
 w9c_serial++;
 if(!(cr0&1) && cs>=0x5000 && cs<0x9000 && off>=0x1000 && off<=0x1300)w9c_fill(w9c_real[w9c_real_n++&1023],off,pref);
 if((pref&0xffffff)==0xcaa60f && !(cr0&1))w9c_probe_active=1;
 if(w9c_probe_active && w9c_probe_n<256)w9c_fill(w9c_probe[w9c_probe_n++],off,pref);
}
static void w9c_fault(int vector,uint32_t error,uint32_t off,uint32_t pref){
 if(vector==14 && off==0x14f9){uint32_t v[64];w9c_fill(v,off,pref);v[30]=error;if(!w9c_pf_n)memcpy(w9c_firstpf,v,sizeof(v));memcpy(w9c_lastpf,v,sizeof(v));w9c_pf_n++;}
 if(vector==13 && off==0x935){w9c_fill(w9c_gp,off,pref);w9c_gp[30]=error;w9c_gp_n++;}
}
'''
command=r'''
    if(!strcmp(argv[0],"w9c")){
      resp.len=0;sb_printf(&resp,"{\"ok\":true,\"pf_count\":%llu,\"gp0935_count\":%llu,\"real_count\":%llu,\"probe_count\":%u",(unsigned long long)w9c_pf_n,(unsigned long long)w9c_gp_n,(unsigned long long)w9c_real_n,w9c_probe_n);
      uint32_t *single[3]={w9c_firstpf,w9c_lastpf,w9c_gp};const char *names[3]={"first_PF14F9","last_PF14F9","GP0935"};
      for(int k=0;k<3;k++){sb_printf(&resp,",\"%s\":[",names[k]);for(int j=0;j<64;j++)sb_printf(&resp,"%s%u",j?",":"",single[k][j]);sb_printf(&resp,"]");}
      sb_printf(&resp,",\"probe\":[");for(unsigned k=0;k<w9c_probe_n;k++){sb_printf(&resp,"%s[",k?",":"");for(int j=0;j<64;j++)sb_printf(&resp,"%s%u",j?",":"",w9c_probe[k][j]);sb_printf(&resp,"]");}sb_printf(&resp,"],\"real_history\":[");
      unsigned n=w9c_real_n<1024?w9c_real_n:1024;for(unsigned k=0;k<n;k++){uint32_t*v=w9c_real[(w9c_real_n-n+k)&1023];sb_printf(&resp,"%s[",k?",":"");for(int j=0;j<64;j++)sb_printf(&resp,"%s%u",j?",":"",v[j]);sb_printf(&resp,"]");}sb_printf(&resp,"]}");
    }else '''
previous=O/'emulator-trace-r2';raw=(previous/'automation.c').read_text(encoding='utf-8')
raw=raw.replace('int w9f_enabled=0;',extra+'\nint w9f_enabled=0;',1)
needle=' w9f_ring[w9f_pos++&7]=(w9f_insn){base,off,prefix,as,{a,c,d,b,sp,bp,si,di},sel,mode};';assert needle in raw;raw=raw.replace(needle,needle+'\n w9c_pre(off,prefix);',1)
needle=' if(vector!=6 && vector!=13 && vector!=8 && !(vector==14 && last->off==0x14f9))return;';assert needle in raw;raw=raw.replace(needle,needle+'\n w9c_fault(vector,error,last->off,last->prefix);',1)
needle='    if (!strcmp(argv[0],"w9f")) {';assert needle in raw;raw=raw.replace(needle,command+needle.lstrip(),1)
source=root/'automation.c';source.write_text(raw,encoding='utf-8');meta=json.loads((O/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH'];q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
rsp=(previous/'link.rsp').read_text(encoding='utf-8').replace(str(previous/'automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';shutil.copytree(previous/'app',app,dirs_exist_ok=True);exe=app/'86Box-win9x-profiler.exe';link=[str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'];q=subprocess.run(link,cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2000:]
save('emulator-context/layout.json',{'fields':fields,'flags':'Raw low/high emulator flags; no new flag canonicalization is performed by this observer. Registers, segment limits, raw page entries and actual taken branches are recorded.','page_table_read':'Direct read-only RAM snapshots, physical addresses bounded by configured RAM size. No MMIO/guest bus access, no A/D mutation, no modeled cycles.'})
save('emulator-context/build.json',{'private_executable':str(exe),'sha256':sha(exe),'source_sha256':sha(source),'exception_delivery':'Link wrappers around unchanged R10 original exception objects','shared_sources_modified':False,'guest_architectural_state_modified_by_observer':False,'native_opcode_tables_modified':False})
print('Built context observer',sha(exe),flush=True)
