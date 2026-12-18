"""Observe code-source copies and real unsupported-instruction execution only."""
from lab import *
import subprocess,shutil,os
old=O/'emulator-template';root=O/'emulator-recipes';root.mkdir(exist_ok=True)
s=(old/'automation.c').read_text(encoding='utf-8')
# The earlier provenance run already proved the writer. Avoid rescanning its
# generated-code bytes on every later instruction in the frequency experiment.
s=s.replace('if(w9t_watchbase){uint32_t now[16];','if(w9t_watchbase && !w9t_post_seen[1]){uint32_t now[16];',1)
extra=r'''
#define W9J_RECORDS 4096
typedef struct {uint32_t context[64],after[64],source,length,destination_base,destination_offset,phase,completed,bytes_match,descriptor_offset;uint64_t recipe_mask;uint8_t payload[64];} w9j_copy;
typedef struct {uint32_t base,off,len,record;uint64_t mask;int valid;} w9j_map;
static w9j_copy w9j_copies[W9J_RECORDS];static unsigned w9j_used,w9j_dropped;static int w9j_pending=-1;static unsigned w9j_phase;
static w9j_map w9j_maps[512];static unsigned w9j_map_next;
static uint64_t w9j_copy_count[9][42],w9j_exec_count[9][42],w9j_ambiguous_copies,w9j_other_copies;
static uint64_t w9j_bswap_generated,w9j_bswap_source,w9j_bswap_UD,w9j_UD_resumed,w9j_UD_mismatch;
static uint32_t w9j_ud_before[64],w9j_ud_after[64];static int w9j_ud_pending,w9j_ud_reg;
static uint32_t w9j_origin_pc,w9j_origin_csbase,w9j_origin_cs;
static uint64_t w9j_recipe_mask(uint32_t source,uint32_t len,uint32_t off,uint32_t*descriptor){uint64_t mask=0;*descriptor=0xffffffff;for(int j=0;j<42;j++){uint32_t a=0x35b7+4*j,t=w9m_read_with_cr3(cr3,w9t_bases[4]+a);if((t&65535)==source && (t>>16)==len)mask|=1ULL<<j;}uint32_t probes[3]={EDX,EDX+4*EBX,EDX+4*(EBX&65535)};for(int k=0;k<3;k++){uint32_t a=probes[k];if(a>=0x35b7 && a<0x365f && !((a-0x35b7)&3)){uint32_t j=(a-0x35b7)/4;if(mask&(1ULL<<j)){*descriptor=a;return 1ULL<<j;}}}return mask;}
static void w9j_pre(uint32_t off,uint32_t pref){
 if(w9j_ud_pending && CS==w9j_origin_cs && cs==w9j_origin_csbase && off==w9j_origin_pc+2){w9c_fill(w9j_ud_after,off,pref);int equal=1;for(int j=0;j<8;j++){uint32_t v=w9j_ud_before[22+j];if(j==w9j_ud_reg)v=((v&255)<<24)|((v&0xff00)<<8)|((v>>8)&0xff00)|(v>>24);if(w9j_ud_after[22+j]!=v)equal=0;}w9j_UD_resumed++;if(!equal)w9j_UD_mismatch++;w9j_ud_pending=0;}
 if(w9j_pending>=0){w9j_copy*c=&w9j_copies[w9j_pending];uint32_t oldpc=c->context[5],oldbase=c->context[1];if(CS==c->context[0] && cs==oldbase && off!=oldpc){w9c_fill(c->after,off,pref);c->completed=1;c->bytes_match=1;for(uint32_t j=0;j<c->length && j<64;j++){uint8_t v=0xff;if(!w9g_byte(c->destination_base+c->destination_offset+j,&v)||v!=c->payload[j])c->bytes_match=0;}if(c->length>64)c->bytes_match=0;for(int j=0;j<512;j++)if(w9j_maps[j].valid && w9j_maps[j].base==c->destination_base && c->destination_offset<w9j_maps[j].off+w9j_maps[j].len && w9j_maps[j].off<c->destination_offset+c->length)w9j_maps[j].valid=0;w9j_map*m=&w9j_maps[w9j_map_next++&511];m->base=c->destination_base;m->off=c->destination_offset;m->len=c->length;m->record=w9j_pending;m->mask=c->recipe_mask;m->valid=c->bytes_match && c->recipe_mask;w9j_pending=-1;}}
 if(w9t_watchbase && cs==w9t_watchbase && (pref&0xf8ff)==0xc80f)w9j_bswap_generated++;
 if(w9t_bases[4] && cs==w9t_bases[4] && off>=0x3300 && off<0x35b7 && (pref&0xf8ff)==0xc80f)w9j_bswap_source++;
 if(w9t_watchbase && cs==w9t_watchbase){for(int k=0;k<512;k++){w9j_map*m=&w9j_maps[k];if(!m->valid || m->base!=cs || m->off!=off)continue;w9j_copy*c=&w9j_copies[m->record];int equal=1;for(uint32_t j=0;j<m->len && j<64;j++){uint8_t v=0xff;if(!w9g_byte(cs+off+j,&v)||v!=c->payload[j])equal=0;}if(equal && m->mask && !(m->mask&(m->mask-1))){for(int j=0;j<42;j++)if(m->mask==(1ULL<<j))w9j_exec_count[w9j_phase][j]++;}break;}}
 if(!w9t_bases[4] || (cpu_state.flags&0x400))return;
 uint8_t op[4];memcpy(op,&pref,4);unsigned p=0;int repeat=0,addr16=!(cpu_state.seg_cs.ar_high&0x40),op16=addr16;uint32_t sourcebase=cpu_state.seg_ds.base;
 while(p<4){unsigned b=op[p];if(b==0xf3){repeat=1;p++;}else if(b==0x67){addr16=!addr16;p++;}else if(b==0x66){op16=!op16;p++;}else if(b==0x2e){sourcebase=cs;p++;}else if(b==0x36){sourcebase=cpu_state.seg_ss.base;p++;}else if(b==0x26){sourcebase=cpu_state.seg_es.base;p++;}else if(b==0x3e){sourcebase=cpu_state.seg_ds.base;p++;}else break;}
 if(!repeat || p>=4 || (op[p]!=0xa4 && op[p]!=0xa5) || sourcebase!=w9t_bases[4])return;
 uint32_t source=addr16?(ESI&65535):ESI,count=addr16?(ECX&65535):ECX,unit=op[p]==0xa4?1:(op16?2:4);uint64_t len=(uint64_t)count*unit;
 if(!len || len>256 || source+len>w9g_seglen[4])return;uint32_t descriptor;uint64_t mask=w9j_recipe_mask(source,len,off,&descriptor);
 if(mask && !(mask&(mask-1))){for(int j=0;j<42;j++)if(mask==(1ULL<<j))w9j_copy_count[w9j_phase][j]++;}else if(mask)w9j_ambiguous_copies++;else w9j_other_copies++;
 if(w9j_used==W9J_RECORDS){w9j_dropped++;return;}unsigned index=w9j_used++;w9j_copy*c=&w9j_copies[index];w9c_fill(c->context,off,pref);c->source=source;c->length=len;c->destination_base=cpu_state.seg_es.base;c->destination_offset=addr16?(EDI&65535):EDI;c->phase=w9j_phase;c->recipe_mask=mask;c->descriptor_offset=descriptor;for(uint32_t j=0;j<len&&j<64;j++){c->payload[j]=0xff;w9g_byte(sourcebase+source+j,&c->payload[j]);}w9j_pending=index;
}
static void w9j_fault(int vector,uint32_t error,uint32_t off,uint32_t pref){if(vector==6 && w9t_watchbase && cs==w9t_watchbase && (pref&0xf8ff)==0xc80f){w9j_bswap_UD++;w9c_fill(w9j_ud_before,off,pref);w9j_ud_pending=1;w9j_ud_reg=(pref>>8)&7;w9j_origin_pc=off;w9j_origin_csbase=cs;w9j_origin_cs=CS;}}
'''
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s;s=s.replace(needle,extra+'\n'+needle,1)
needle=' w9t_pre(off,pref);';assert needle in s;s=s.replace(needle,needle+'\n w9j_pre(off,pref);',1)
needle=' w9t_fault(vector,error,last->off,last->prefix);';assert needle in s;s=s.replace(needle,needle+'\n w9j_fault(vector,error,last->off,last->prefix);',1)
cmd=r'''
    if(!strcmp(argv[0],"w9j")){
      resp.len=0;
      if(argc==3&&!strcmp(argv[1],"phase")){unsigned n=strtoul(argv[2],NULL,0);if(n>8)respond_error("phase range");else{w9j_phase=n;sb_printf(&resp,"{\"ok\":true}");}}
      else if(argc==2&&!strcmp(argv[1],"metadata")){sb_printf(&resp,"{\"ok\":true,\"records\":%u,\"records_dropped\":%u,\"ambiguous_copies\":%llu,\"other_code_copies\":%llu,\"BSWAP_generated_fetches\":%llu,\"BSWAP_source_fetches\":%llu,\"BSWAP_generated_UD\":%llu,\"UD_resumed\":%llu,\"UD_GPR_mismatches\":%llu,\"copy_by_phase\":[",w9j_used,w9j_dropped,(unsigned long long)w9j_ambiguous_copies,(unsigned long long)w9j_other_copies,(unsigned long long)w9j_bswap_generated,(unsigned long long)w9j_bswap_source,(unsigned long long)w9j_bswap_UD,(unsigned long long)w9j_UD_resumed,(unsigned long long)w9j_UD_mismatch);for(int p=0;p<9;p++){sb_printf(&resp,"%s[",p?",":"");for(int j=0;j<42;j++)sb_printf(&resp,"%s%llu",j?",":"",(unsigned long long)w9j_copy_count[p][j]);sb_printf(&resp,"]");}sb_printf(&resp,"],\"execution_by_phase\":[");for(int p=0;p<9;p++){sb_printf(&resp,"%s[",p?",":"");for(int j=0;j<42;j++)sb_printf(&resp,"%s%llu",j?",":"",(unsigned long long)w9j_exec_count[p][j]);sb_printf(&resp,"]");}sb_printf(&resp,"]}");}
      else if(argc==4&&!strcmp(argv[1],"copies")){unsigned at=strtoul(argv[2],NULL,0),n=strtoul(argv[3],NULL,0);if(n>64)n=64;sb_printf(&resp,"{\"ok\":true,\"records\":[");for(unsigned k=at;k<w9j_used&&k<at+n;k++){w9j_copy*c=&w9j_copies[k];sb_printf(&resp,"%s{\"index\":%u,\"source\":%u,\"length\":%u,\"destination_base\":%u,\"destination_offset\":%u,\"phase\":%u,\"completed\":%u,\"bytes_match\":%u,\"descriptor_offset\":%u,\"recipe_mask\":%llu,\"context\":",k==at?"":",",k,c->source,c->length,c->destination_base,c->destination_offset,c->phase,c->completed,c->bytes_match,c->descriptor_offset,(unsigned long long)c->recipe_mask);w9m_array(c->context,64);sb_printf(&resp,",\"after\":");w9m_array(c->after,64);sb_printf(&resp,",\"payload\":\"");for(unsigned j=0;j<c->length&&j<64;j++)sb_printf(&resp,"%02x",c->payload[j]);sb_printf(&resp,"\"}");}sb_printf(&resp,"]}");}
      else respond_error("w9j phase n | metadata | copies start count");
    }else '''
needle='    if(!strcmp(argv[0],"w9t"))';assert needle in s;s=s.replace(needle,cmd+needle.lstrip(),1)
source=root/'automation.c';source.write_text(s,encoding='utf-8');meta=json.loads((O/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH'];q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-3000:]
rsp=(old/'link.rsp').read_text(encoding='utf-8').replace(str(old/'automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';shutil.copytree(old/'app',app,dirs_exist_ok=True);exe=app/'86Box-win9x-profiler.exe';q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-3000:]
save('emulator-recipes/build.json',{'sha256':sha(exe),'source_sha256':sha(source),'same_CPU_exception_objects':True,'guest_memory_modified_by_observer':False,'scope':'Raw code-copy references, qualified recipe execution and actual generatedBSWAP/#UD observation. No unsupported instruction is emulated by this tool.','copy_record_capacity':4096});print('Built recipe-copy/execution observer',sha(exe),flush=True)
