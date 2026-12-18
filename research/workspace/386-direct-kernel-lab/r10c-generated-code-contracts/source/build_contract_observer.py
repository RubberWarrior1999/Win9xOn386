"""Private passive code-buffer lifetime and generated #PF observer; CPU objects unchanged."""
from pathlib import Path
import sys,json,hashlib,subprocess,shutil,os
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';root=O/'emulator-contracts';root.mkdir(exist_ok=True)
old=B/'emulator-generated-retired';s=(old/'automation.c').read_text(encoding='utf-8')
needle='static void w9u_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);'
assert needle in s;s=s.replace(needle,needle+'\nstatic void w9e_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);',1)
needle='    w9u_result(linear,selector,off,prefix,mode,ok);';assert needle in s;s=s.replace(needle,needle+'\n    w9e_result(linear,selector,off,prefix,mode,ok);',1)
extra=r'''
#define W9E_CHANGES 256
#define W9E_PF 1024
typedef struct {uint32_t object,kind,previous[64],current[64],oldphys,newphys,previous_ok;uint8_t oldbytes[64],newbytes[64];} w9e_change;
typedef struct {uint32_t off,page,error,object,origin[64],last_origin[64],resume[64];uint64_t count,resumes,retry_ok,retry_aborted;} w9e_pf;
static w9e_change w9e_changes[W9E_CHANGES];static unsigned w9e_used,w9e_dropped;
static w9e_pf w9e_pfs[W9E_PF];static unsigned w9e_pf_used,w9e_pf_dropped;static uint64_t w9e_pf_total,w9e_pending_replaced;
static int w9e_object=-1,w9e_armed,w9e_prev_valid,w9e_prev_ok,w9e_pending_pf=-1,w9e_retry=-1;
static uint32_t w9e_previous[64],w9e_physical,w9e_linear;static uint8_t w9e_expected[64];
static void w9e_pre(uint32_t off,uint32_t pref){
 if(w9e_pending_pf>=0){w9e_pf*f=&w9e_pfs[w9e_pending_pf];if(CS==f->last_origin[0]&&cs==f->last_origin[1]&&off==f->off&&cr3==f->last_origin[11]){w9c_fill(f->resume,off,pref);f->resumes++;w9e_retry=w9e_pending_pf;w9e_pending_pf=-1;}}
 if(w9j_phase!=7 || w9u_active<0)return;w9u_block*b=&w9u_blocks[w9u_active];
 if(w9e_object!=w9u_active){w9e_object=w9u_active;w9e_armed=1;w9e_prev_valid=0;w9e_linear=b->base+b->entry;w9e_physical=w9c_translate(w9e_linear);memcpy(w9e_expected,b->bytes+b->entry,64);}
 if(!w9e_armed)return;uint32_t phys=w9c_translate(w9e_linear);
 if(phys==0xffffffff || (phys&4095)>4096-64 || (uint64_t)phys+64>((uint64_t)mem_size<<10)){w9e_armed=0;w9e_dropped++;return;}
 if(phys!=w9e_physical || memcmp(ram+phys,w9e_expected,64)){
  if(w9e_used==W9E_CHANGES)w9e_dropped++;else{w9e_change*c=&w9e_changes[w9e_used++];c->object=w9u_active;c->kind=phys!=w9e_physical?2:1;c->oldphys=w9e_physical;c->newphys=phys;c->previous_ok=w9e_prev_ok;if(w9e_prev_valid)memcpy(c->previous,w9e_previous,256);w9c_fill(c->current,off,pref);memcpy(c->oldbytes,w9e_expected,64);memcpy(c->newbytes,ram+phys,64);}w9e_armed=0;
 }
 w9c_fill(w9e_previous,off,pref);w9e_prev_valid=1;w9e_prev_ok=0;
}
static void w9e_result(uint32_t linear,uint16_t selector,uint32_t off,uint32_t pref,int mode,int ok){
 if(w9e_prev_valid&&linear==w9e_previous[1]+w9e_previous[5]&&selector==w9e_previous[0])w9e_prev_ok=ok;
 if(w9e_retry>=0){w9e_pf*f=&w9e_pfs[w9e_retry];if(linear==f->last_origin[1]+f->off && selector==f->last_origin[0]){if(ok)f->retry_ok++;else f->retry_aborted++;w9e_retry=-1;}}
}
static void w9e_fault(int vector,uint32_t error,uint32_t off,uint32_t pref){
 if(vector!=14 || w9u_active<0 || cs!=w9u_blocks[w9u_active].base)return;w9e_pf_total++;unsigned k;
 for(k=0;k<w9e_pf_used;k++)if(w9e_pfs[k].off==off&&w9e_pfs[k].page==(cr2&0xfffff000)&&w9e_pfs[k].error==error)break;
 if(k==w9e_pf_used){if(k==W9E_PF){w9e_pf_dropped++;return;}w9e_pf_used++;w9e_pf*f=&w9e_pfs[k];f->off=off;f->page=cr2&0xfffff000;f->error=error;f->object=w9u_active;w9c_fill(f->origin,off,pref);}
 w9e_pfs[k].count++;w9c_fill(w9e_pfs[k].last_origin,off,pref);if(w9e_pending_pf>=0)w9e_pending_replaced++;w9e_pending_pf=k;
}
'''
store_extra=r'''
#define W9E_STORES 4096
typedef struct {uint32_t before[64],after[64],start,length,unit,mask,resume,opcode,DF,completed,object;} w9e_store;
static w9e_store w9e_stores[W9E_STORES];static unsigned w9e_store_used,w9e_store_dropped;static int w9e_store_pending=-1;
static void w9e_store_pre(uint32_t off,uint32_t pref){
 if(w9e_store_pending>=0){w9e_store*r=&w9e_stores[w9e_store_pending];if(CS==r->before[0]&&cs==r->before[1]){if(off==r->before[5])return;w9c_fill(r->after,off,pref);uint32_t end=r->DF?(r->start-r->length)&r->mask:(r->start+r->length)&r->mask;r->completed=off==r->resume && !(ECX&r->mask) && (EDI&r->mask)==end;w9e_store_pending=-1;}}
 if(w9j_phase!=7 || !w9t_watchbase || cpu_state.seg_es.base!=w9t_watchbase)return;
 unsigned p=0,repeat=0,addr16=!(cpu_state.seg_cs.ar_high&0x40),op16=addr16,op=0;
 while(p<4){op=(pref>>(8*p))&255;if(op==0xf3||op==0xf2){repeat=1;p++;}else if(op==0x67){addr16=!addr16;p++;}else if(op==0x66){op16=!op16;p++;}else if(op==0x26||op==0x2e||op==0x36||op==0x3e||op==0x64||op==0x65)p++;else break;}
 if(!repeat||p>=4||(op!=0xa4&&op!=0xa5&&op!=0xaa&&op!=0xab))return;
 uint32_t mask=addr16?65535:0xffffffff,count=ECX&mask,unit=(op==0xa4||op==0xaa)?1:op16?2:4;uint64_t length=(uint64_t)count*unit;if(!length)return;
 if(length>65536||w9e_store_used==W9E_STORES){w9e_store_dropped++;return;}w9e_store*r=&w9e_stores[w9e_store_used];w9c_fill(r->before,off,pref);r->start=EDI&mask;r->length=length;r->unit=unit;r->mask=mask;r->resume=off+p+1;r->opcode=op;r->DF=!!(cpu_state.flags&0x400);r->object=w9u_active<0?0xffffffff:w9u_active;w9e_store_pending=w9e_store_used++;
}
'''
extra=extra.replace('static void w9e_pre(uint32_t off,uint32_t pref){',store_extra+'\nstatic void w9e_pre(uint32_t off,uint32_t pref){\n w9e_store_pre(off,pref);',1)
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s;s=s.replace(needle,extra+'\n'+needle,1)
needle=' w9u_pre(off,pref);';assert needle in s;s=s.replace(needle,needle+'\n w9e_pre(off,pref);',1)
needle=' w9j_fault(vector,error,last->off,last->prefix);';assert needle in s;s=s.replace(needle,needle+'\n w9e_fault(vector,error,last->off,last->prefix);',1)
command=r'''
    if(!strcmp(argv[0],"w9e")){
      resp.len=0;sb_printf(&resp,"{\"ok\":true,\"passive_raw_RAM_reads_only\":true,\"changes_dropped\":%u,\"PF_buckets_dropped\":%u,\"PF_total\":%llu,\"PF_pending_replaced\":%llu,\"pending_PF\":%d,\"buffer_changes\":[",w9e_dropped,w9e_pf_dropped,(unsigned long long)w9e_pf_total,(unsigned long long)w9e_pending_replaced,w9e_pending_pf);
      for(unsigned k=0;k<w9e_used;k++){w9e_change*c=&w9e_changes[k];sb_printf(&resp,"%s{\"object\":%u,\"kind\":%u,\"old_physical\":%u,\"new_physical\":%u,\"previous_opcode_completed\":%u,\"previous\":",k?",":"",c->object,c->kind,c->oldphys,c->newphys,c->previous_ok);w9m_array(c->previous,64);sb_printf(&resp,",\"current\":");w9m_array(c->current,64);sb_printf(&resp,",\"old_bytes\":\"");for(int j=0;j<64;j++)sb_printf(&resp,"%02x",c->oldbytes[j]);sb_printf(&resp,"\",\"new_bytes\":\"");for(int j=0;j<64;j++)sb_printf(&resp,"%02x",c->newbytes[j]);sb_printf(&resp,"\"}");}
      sb_printf(&resp,"],\"PF_buckets\":[");for(unsigned k=0;k<w9e_pf_used;k++){w9e_pf*f=&w9e_pfs[k];sb_printf(&resp,"%s{\"off\":%u,\"page\":%u,\"error\":%u,\"first_object\":%u,\"fault_count\":%llu,\"retry_entries\":%llu,\"retry_completed\":%llu,\"retry_aborted\":%llu,\"origin\":",k?",":"",f->off,f->page,f->error,f->object,(unsigned long long)f->count,(unsigned long long)f->resumes,(unsigned long long)f->retry_ok,(unsigned long long)f->retry_aborted);w9m_array(f->origin,64);sb_printf(&resp,",\"last_resume\":");w9m_array(f->resume,64);sb_printf(&resp,"}");}sb_printf(&resp,"]}");
    }else '''
store_command=r'''
    if(!strcmp(argv[0],"w9estore")){
      resp.len=0;sb_printf(&resp,"{\"ok\":true,\"records_dropped\":%u,\"pending\":%d,\"scope\":\"phase7 REP MOVS/STOS to the linear-base alias of DIBENG object19; no non-REP or physical-alias closure\",\"stores\":[",w9e_store_dropped,w9e_store_pending);
      for(unsigned k=0;k<w9e_store_used;k++){w9e_store*r=&w9e_stores[k];sb_printf(&resp,"%s{\"index\":%u,\"object\":%u,\"start\":%u,\"length\":%u,\"unit\":%u,\"address_mask\":%u,\"opcode\":%u,\"DF\":%u,\"completed\":%u,\"before\":",k?",":"",k,r->object,r->start,r->length,r->unit,r->mask,r->opcode,r->DF,r->completed);w9m_array(r->before,64);sb_printf(&resp,",\"after\":");w9m_array(r->after,64);sb_printf(&resp,"}");}sb_printf(&resp,"]}");
    }else '''
command=store_command+command.lstrip()
command=command.replace('w9m_array(f->origin,64)','w9m_array(f->last_origin,64)')
needle='    if(!strcmp(argv[0],"w9u"))';assert needle in s;s=s.replace(needle,command+needle.lstrip(),1)
source=root/'automation.c';source.write_text(s,encoding='utf-8');meta=json.loads((B/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH'];q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-5000:]
rsp=(old/'link.rsp').read_text().replace(str(old/'automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';shutil.copytree(old/'app',app,dirs_exist_ok=True);exe=app/'86Box-win9x-profiler.exe'
q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-5000:]
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
report={'private_executable':str(exe),'sha256':sha(exe),'source_sha256':sha(source),'baseline_sha256':sha(P.parent/'86box-eisa-master-local/app/86Box-EISA-master.exe'),'CPU_and_exception_objects_unchanged':True,'guest_instruction_cycle_model_unchanged':True,'guest_memory_writes_by_observer':False,'buffer_watch_scope':'First64 code-entry bytes until first change per generated object, phase7 only; passive translation/raw RAM reads; no change is a global no-write proof.','PF_scope':'Generated-object #PF buckets by instruction offset, CR2 page and error; actual retry entry and post-op completion counted.','single_pending_PF_slot_replacement_count_explicit':True}
(root/'build.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print('Built passive contract observer',report['sha256'],flush=True)
