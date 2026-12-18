"""Observe RAM/PTE history and Windows' real PF entry/resumption without changing it."""
from lab import *
import os,subprocess,shutil
old=O/'emulator-bridge';root=O/'emulator-memory';root.mkdir(exist_ok=True)
extra=r'''
#define W9M_EVENTS 256
#define W9M_CHANGES 16384
#define W9M_TRACE 8192
typedef struct {uint32_t origin[64],entry[64],resume[64],other[64],gate[2],frame[6],entry_tables[4],resume_tables[4],other_tables[4],adj_before[3],adj_after[3];uint64_t insns;int entry_seen,resumed,other_seen;} w9m_event;
typedef struct {uint32_t kind,cell,oldv,newv,role,event_id,ms,serial,previous[24],current[64];} w9m_change;
static w9m_event w9m_events[W9M_EVENTS];static unsigned w9m_used,w9m_dropped;static int w9m_active=-1;
static w9m_change w9m_changes[W9M_CHANGES];static unsigned w9m_changed,w9m_changes_dropped;
static uint32_t w9m_pt_previous[128],w9m_pd_previous,w9m_previous[24];static int w9m_watch_init;
static uint32_t w9m_trace[2][W9M_TRACE][64];static unsigned w9m_trace_used[2],w9m_trace_total[2];static int w9m_trace_event[2]={-1,-1};
static uint32_t w9m_seg_file,w9m_fast_start,w9m_fast_len,w9m_expected;
static uint32_t w9m_cache_base,w9m_cache[3][16];static int w9m_cache_captured;
static uint32_t w9m_read_with_cr3(uint32_t pdbr,uint32_t a){uint32_t pd=w9c_phys((pdbr&0xfffff000)+4*(a>>22));if(!(pd&1))return 0xffffffff;uint32_t pt=w9c_phys((pd&0xfffff000)+4*((a>>12)&1023));if(!(pt&1))return 0xffffffff;return w9c_phys((pt&0xfffff000)+(a&4095));}
static void w9m_tables(const w9m_event*e,uint32_t*out){uint32_t va=e->origin[10],pdbr=e->origin[11];out[0]=(pdbr&0xfffff000)+4*(va>>22);out[1]=w9c_phys(out[0]);out[2]=out[3]=0xffffffff;if(out[1]&1){out[2]=(out[1]&0xfffff000)+4*((va>>12)&1023);out[3]=w9c_phys(out[2]);}}
static void w9m_adj(const w9m_event*e,uint32_t*out){uint32_t t[4];w9m_tables(e,t);for(int j=0;j<3;j++)out[j]=t[2]!=0xffffffff?w9c_phys(t[2]+4*j-4):0xffffffff;}
static void w9m_note(uint32_t kind,uint32_t cell,uint32_t oldv,uint32_t newv,uint32_t off,uint32_t pref,int event_id){
 if(w9m_changed==W9M_CHANGES){w9m_changes_dropped++;return;}w9m_change*c=&w9m_changes[w9m_changed++];c->kind=kind;c->cell=cell;c->oldv=oldv;c->newv=newv;c->event_id=event_id;c->ms=emu_ms;c->serial=w9c_serial;
 c->role=0;if((cr0&0x80000000) && (w9c_phys((cr3&0xfffff000)+0x800)&0xfffff001)==0x0101d001)c->role=1;
 memcpy(c->previous,w9m_previous,sizeof(c->previous));w9c_fill(c->current,off,pref);
}
static void w9m_pre(uint32_t off,uint32_t pref){
 uint32_t pd=w9c_phys(0x006b7800);uint32_t *pt=(uint32_t*)(ram+0x0101d680);
 if(!w9m_watch_init){memcpy(w9m_pt_previous,pt,sizeof(w9m_pt_previous));w9m_pd_previous=pd;w9m_watch_init=1;}
 else{
  if(pd!=w9m_pd_previous){w9m_note(0,0x006b7800,w9m_pd_previous,pd,off,pref,-1);w9m_pd_previous=pd;}
  if(memcmp(w9m_pt_previous,pt,sizeof(w9m_pt_previous))){for(int j=0;j<128;j++)if(pt[j]!=w9m_pt_previous[j]){w9m_note(1,0x0101d680+4*j,w9m_pt_previous[j],pt[j],off,pref,-1);w9m_pt_previous[j]=pt[j];}}
 }
 if(w9m_active>=0){
  int id=w9m_active;w9m_event*e=&w9m_events[id];e->insns++;
  if(!e->entry_seen){w9c_fill(e->entry,off,pref);e->entry_seen=1;w9m_tables(e,e->entry_tables);uint32_t st=cpu_state.seg_ss.base+((cpu_state.seg_ss.ar_high&0x40)?ESP:(ESP&65535));for(int j=0;j<6;j++)e->frame[j]=w9m_read_with_cr3(cr3,st+4*j);}
  uint32_t t[4];w9m_tables(e,t);if(t[2]!=e->resume_tables[2] || t[3]!=e->resume_tables[3]){w9m_note(2,t[2],e->resume_tables[3],t[3],off,pref,id);memcpy(e->resume_tables,t,sizeof(t));}
  for(int k=0;k<2;k++)if(w9m_trace_event[k]==id){w9m_trace_total[k]++;if(w9m_trace_used[k]<W9M_TRACE)w9c_fill(w9m_trace[k][w9m_trace_used[k]++],off,pref);}
  if(CS==e->origin[0] && cs==e->origin[1] && off==e->origin[5] && cr3==e->origin[11]){w9c_fill(e->resume,off,pref);e->resumed=1;w9m_tables(e,e->resume_tables);w9m_adj(e,e->adj_after);w9m_active=-1;}
  else if((CS&3)==3 && !e->other_seen){w9c_fill(e->other,off,pref);e->other_seen=1;w9m_tables(e,e->other_tables);}
 }
 uint32_t v[24]={CS,cs,off,pref,cpu_state.seg_cs.ar_high,cr0,cr3,cpu_state.seg_ds.base,cpu_state.seg_es.base,cpu_state.seg_ss.base,cpu_state.seg_fs.base,cpu_state.seg_gs.base,EAX,ECX,EDX,EBX,ESP,EBP,ESI,EDI,0,0,0,0};memcpy(w9m_previous,v,sizeof(v));
 uint32_t linear=cs+off;for(int j=0;j<4;j++)w9m_previous[20+j]=(cr0&0x80000000)?w9m_read_with_cr3(cr3,linear+j*4):w9c_phys(linear+j*4);
}
static void w9m_fault(int vector,uint32_t error,uint32_t off,uint32_t pref){
 if(vector!=14 || off!=0x14f9)return;
 if(w9m_used==W9M_EVENTS){w9m_dropped++;return;}int id=w9m_used++;w9m_event*e=&w9m_events[id];w9c_fill(e->origin,off,pref);e->origin[30]=error;w9m_adj(e,e->adj_before);memcpy(e->resume_tables,e->origin+34,16);
 uint32_t a=idt.base+14*8;e->gate[0]=w9m_read_with_cr3(cr3,a);e->gate[1]=w9m_read_with_cr3(cr3,a+4);w9m_active=id;
 if(EAX==w9m_expected && w9m_trace_event[0]<0)w9m_trace_event[0]=id;
 if((error&7)==4 && EAX==w9m_expected && (ESI&65535)==0 && cr2==cpu_state.seg_ds.base){w9m_trace_event[1]=id;w9m_trace_used[1]=w9m_trace_total[1]=0;
  if(w9m_fast_len && w9m_seg_file>=w9m_fast_start){w9m_cache_base=cpu_state.seg_ds.base-(w9m_seg_file-w9m_fast_start);uint32_t ofs[3]={0,0x100,0x7020};for(int k=0;k<3;k++)for(int j=0;j<16;j++)w9m_cache[k][j]=w9m_read_with_cr3(cr3,w9m_cache_base+ofs[k]+4*j);w9m_cache_captured=1;}
 }
}
static void w9m_array(const uint32_t*v,unsigned n){sb_printf(&resp,"[");for(unsigned j=0;j<n;j++)sb_printf(&resp,"%s%u",j?",":"",v[j]);sb_printf(&resp,"]");}
'''
command=r'''
    if(!strcmp(argv[0],"w9ram")){
      uint32_t a=argc>2?strtoul(argv[2],NULL,0):0;
      if(argc==4 && !strcmp(argv[1],"read")){unsigned n=strtoul(argv[3],NULL,0);if(n>65536 || (uint64_t)a+n>((uint64_t)mem_size<<10))respond_error("RAM range");else{resp.len=0;sb_printf(&resp,"{\"ok\":true,\"data\":\"");for(unsigned j=0;j<n;j++)sb_printf(&resp,"%02x",ram[a+j]);sb_printf(&resp,"\"}");}}
      else if(argc==5 && !strcmp(argv[1],"phase")){
        unsigned ph=strtoul(argv[4],NULL,0);int valid=(uint64_t)a+1024<=((uint64_t)mem_size<<10)&&strlen(argv[3])==32&&ph>=1&&ph<=8;uint8_t uid[16];uint32_t key[4]={0x9e3779b9,0xa5d6c3f1,0x13579bdf,0xc001d00d};
        for(int j=0;j<16&&valid;j++){unsigned x;if(sscanf(argv[3]+2*j,"%2x",&x)!=1)valid=0;else uid[j]=x;}
        uint32_t p=0,done=0,heart=0;if(valid){memcpy(&p,ram+a+12,4);memcpy(&done,ram+a+20,4);memcpy(&heart,ram+a+0x3e0,4);valid=!memcmp(ram+a,"W9XPR10\0",8)&&!memcmp(ram+a+0x3c0,uid,16)&&p==ph&&done==ph-1&&heart;for(int j=0;j<16&&valid;j++)valid=ram[a+0x3d0+j]==(uint8_t)(uid[j]^((uint8_t*)key)[j]);}
        if(!valid)respond_error("unverified/stale/incorrect-phase mailbox");else{memcpy(ram+a+16,&ph,4);resp.len=0;sb_printf(&resp,"{\"ok\":true}");}
      }else respond_error("w9ram read address bytes | phase verified_address run_id phase");
    }else if(!strcmp(argv[0],"w9m")){
      resp.len=0;
      if(argc==6 && !strcmp(argv[1],"config")){w9m_seg_file=strtoul(argv[2],NULL,0);w9m_fast_start=strtoul(argv[3],NULL,0);w9m_fast_len=strtoul(argv[4],NULL,0);w9m_expected=strtoul(argv[5],NULL,0);sb_printf(&resp,"{\"ok\":true}");}
      else if(argc==2 && !strcmp(argv[1],"brief")){sb_printf(&resp,"{\"ok\":true,\"PF_events\":%u,\"changes\":%u,\"dropped_events\":%u,\"dropped_changes\":%u,\"trace_used\":[%u,%u],\"trace_total\":[%u,%u]}",w9m_used,w9m_changed,w9m_dropped,w9m_changes_dropped,w9m_trace_used[0],w9m_trace_used[1],w9m_trace_total[0],w9m_trace_total[1]);}
      else if(argc==2 && !strcmp(argv[1],"events")){
        sb_printf(&resp,"{\"ok\":true,\"events\":[");for(unsigned k=0;k<w9m_used;k++){w9m_event*e=&w9m_events[k];uint32_t final[4],adj[3];w9m_tables(e,final);w9m_adj(e,adj);sb_printf(&resp,"%s{\"id\":%u,\"handler_instructions\":%llu,\"entry_seen\":%d,\"resumed_same_context\":%d,\"other_user_context_seen\":%d,\"origin\":",k?",":"",k,(unsigned long long)e->insns,e->entry_seen,e->resumed,e->other_seen);w9m_array(e->origin,64);sb_printf(&resp,",\"entry\":");w9m_array(e->entry,64);sb_printf(&resp,",\"resume\":");w9m_array(e->resume,64);sb_printf(&resp,",\"other\":");w9m_array(e->other,64);sb_printf(&resp,",\"IDT14_gate\":");w9m_array(e->gate,2);sb_printf(&resp,",\"entry_frame\":");w9m_array(e->frame,6);sb_printf(&resp,",\"entry_tables\":");w9m_array(e->entry_tables,4);sb_printf(&resp,",\"resume_tables\":");w9m_array(e->resume_tables,4);sb_printf(&resp,",\"other_tables\":");w9m_array(e->other_tables,4);sb_printf(&resp,",\"final_tables\":");w9m_array(final,4);sb_printf(&resp,",\"adjacent_before\":");w9m_array(e->adj_before,3);sb_printf(&resp,",\"adjacent_after\":");w9m_array(e->adj_after,3);sb_printf(&resp,",\"adjacent_final\":");w9m_array(adj,3);sb_printf(&resp,"}");}sb_printf(&resp,"]}");
      }else if(argc==4 && !strcmp(argv[1],"changes")){
        unsigned start=strtoul(argv[2],NULL,0),n=strtoul(argv[3],NULL,0);if(n>256)n=256;sb_printf(&resp,"{\"ok\":true,\"total\":%u,\"changes\":[",w9m_changed);for(unsigned k=start;k<w9m_changed&&k<start+n;k++){w9m_change*c=&w9m_changes[k];sb_printf(&resp,"%s{\"kind\":%u,\"cell\":%u,\"old\":%u,\"new\":%u,\"role\":%u,\"PF_event\":%u,\"ms\":%u,\"serial\":%u,\"previous\":",k==start?"":",",c->kind,c->cell,c->oldv,c->newv,c->role,c->event_id,c->ms,c->serial);w9m_array(c->previous,24);sb_printf(&resp,",\"current\":");w9m_array(c->current,64);sb_printf(&resp,"}");}sb_printf(&resp,"]}");
      }else if(argc==5 && !strcmp(argv[1],"trace")){
        unsigned which=strtoul(argv[2],NULL,0),start=strtoul(argv[3],NULL,0),n=strtoul(argv[4],NULL,0);if(which>1)respond_error("trace index");else{if(n>512)n=512;sb_printf(&resp,"{\"ok\":true,\"event\":%d,\"retained\":%u,\"total\":%u,\"records\":[",w9m_trace_event[which],w9m_trace_used[which],w9m_trace_total[which]);for(unsigned k=start;k<w9m_trace_used[which]&&k<start+n;k++){if(k!=start)sb_printf(&resp,",");w9m_array(w9m_trace[which][k],64);}sb_printf(&resp,"]}");}
      }else if(argc==2 && !strcmp(argv[1],"cache")){
        sb_printf(&resp,"{\"ok\":true,\"captured\":%d,\"predicted_base\":%u,\"file_start\":%u,\"file_length\":%u,\"samples\":[",w9m_cache_captured,w9m_cache_base,w9m_fast_start,w9m_fast_len);for(int k=0;k<3;k++){if(k)sb_printf(&resp,",");w9m_array(w9m_cache[k],16);}sb_printf(&resp,"]}");
      }else respond_error("w9m config | brief | events | changes start count | trace index start count | cache");
    }else '''
s=(old/'automation.c').read_text(encoding='utf-8');needle='static uint32_t w9b_before';assert needle in s;s=s.replace(needle,extra+'\n'+needle,1)
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s;s=s.replace(needle,needle+'\n w9m_pre(off,pref);',1)
needle=' w9f_insn *last=&w9f_ring[(w9f_pos-1)&7]; unsigned j;';assert needle in s;s=s.replace(needle,needle+'\n w9m_fault(vector,error,last->off,last->prefix);',1)
needle='    if(!strcmp(argv[0],"w9b"))';assert needle in s;s=s.replace(needle,command+needle.lstrip(),1)
source=root/'automation.c';source.write_text(s,encoding='utf-8');meta=json.loads((O/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH'];q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
rsp=(old/'link.rsp').read_text(encoding='utf-8').replace(str(old/'automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';shutil.copytree(old/'app',app,dirs_exist_ok=True);exe=app/'86Box-win9x-profiler.exe';q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
save('emulator-memory/build.json',{'sha256':sha(exe),'source_sha256':sha(source),'same_native_CPU_objects':True,'guest_CPU_or_page_tables_modified_by_observer':False,'raw_RAM_reads_no_MMIO_or_AD_mutation':True,'watch_PTE_physical_range':['0x0101D680','0x0101D880'],'watch_PDE_cell':'0x006B7800','PTE_role':'Physical RAM changes before the active PDE selects this page are untyped evidence, not automatically page-table writes.','writer_scope':'A change is observed at an instruction boundary, after current instruction fetch. Previous-instruction attribution needs decoding; A/D-only changes can be hardware or software.','PF_trace_capacity_per_window':8192,'PF_event_capacity':256,'change_capacity':16384});print('Built read-only memory/PF observer',sha(exe),flush=True)
