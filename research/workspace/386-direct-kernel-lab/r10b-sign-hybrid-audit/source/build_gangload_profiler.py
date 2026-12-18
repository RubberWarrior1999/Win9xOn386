from lab import *
import subprocess,shutil,os
old=O/'emulator-memory-pointer';root=O/'emulator-gangload';root.mkdir(exist_ok=True)
s=(old/'automation.c').read_text(encoding='utf-8')
extra=r'''
#define W9G_RECORDS 128
#define W9G_CACHE_MAX 1048576
typedef struct {uint32_t context[64],mask,length,first_unmapped,fast_limit_match;uint8_t data[65536];} w9g_copy;
static w9g_copy w9g_copies[W9G_RECORDS];static unsigned w9g_used,w9g_dropped;
static uint32_t w9g_start,w9g_length,w9g_segpos[32],w9g_seglen[32],w9g_segfix[32];
static uint32_t w9g_cachebase[4],w9g_cachebad[4];static unsigned w9g_caches,w9g_cache_dropped;static uint8_t w9g_cachedata[4][W9G_CACHE_MAX];
static uint32_t w9g_last[4];
static int w9g_byte(uint32_t a,uint8_t*out){uint32_t pd=w9c_phys((cr3&0xfffff000)+4*(a>>22));if(!(pd&1))return 0;uint32_t pt=w9c_phys((pd&0xfffff000)+4*((a>>12)&1023));if(!(pt&1))return 0;uint32_t p=(pt&0xfffff000)+(a&4095);if(p>=((uint64_t)mem_size<<10))return 0;*out=ram[p];return 1;}
static void w9g_pre(uint32_t off,uint32_t pref){
 if(CS!=0x13f || off!=0x14f9 || !(cr0&0x80000000) || (ESI&65535) || (EDI&65535) || EAX>65536 || !EAX || ECX!=(EAX>>2))return;
 uint32_t mask=0;for(int j=0;j<32;j++)if(w9g_seglen[j]==EAX)mask|=1u<<j;if(!mask)return;
 uint32_t key[4]={cpu_state.seg_ds.base,cpu_state.seg_es.base,EAX,cr3};if(!memcmp(key,w9g_last,16))return;memcpy(w9g_last,key,16);
 if(w9g_used==W9G_RECORDS){w9g_dropped++;return;}w9g_copy*c=&w9g_copies[w9g_used++];w9c_fill(c->context,off,pref);c->mask=mask;c->length=EAX;c->first_unmapped=0xffffffff;c->fast_limit_match=w9g_length && cpu_state.seg_ds.limit==w9g_length-1;
 for(uint32_t j=0;j<c->length;j++){c->data[j]=0xff;if(!w9g_byte(cpu_state.seg_ds.base+j,c->data+j)&&c->first_unmapped==0xffffffff)c->first_unmapped=cpu_state.seg_ds.base+j;}
 if(c->fast_limit_match && w9g_seglen[0]==EAX && w9g_segpos[0]>=w9g_start && w9g_length<=W9G_CACHE_MAX){
  uint32_t base=cpu_state.seg_ds.base-(w9g_segpos[0]-w9g_start);int seen=0;for(unsigned k=0;k<w9g_caches;k++)if(w9g_cachebase[k]==base)seen=1;
  if(!seen){if(w9g_caches==4){w9g_cache_dropped++;return;}unsigned k=w9g_caches++;w9g_cachebase[k]=base;w9g_cachebad[k]=0xffffffff;for(uint32_t j=0;j<w9g_length;j++){w9g_cachedata[k][j]=0xff;if(!w9g_byte(base+j,&w9g_cachedata[k][j]) && w9g_cachebad[k]==0xffffffff)w9g_cachebad[k]=base+j;}}
 }
}
'''
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s;s=s.replace(needle,extra+'\n'+needle+'\n w9g_pre(off,pref);',1)
cmd=r'''
    if(!strcmp(argv[0],"w9g")){
      resp.len=0;
      if(argc==4&&!strcmp(argv[1],"config")){w9g_start=strtoul(argv[2],NULL,0);w9g_length=strtoul(argv[3],NULL,0);sb_printf(&resp,"{\"ok\":true}");}
      else if(argc==6&&!strcmp(argv[1],"segment")){unsigned i=strtoul(argv[2],NULL,0);if(i<1||i>32)respond_error("segment index");else{w9g_segpos[i-1]=strtoul(argv[3],NULL,0);w9g_seglen[i-1]=strtoul(argv[4],NULL,0);w9g_segfix[i-1]=strtoul(argv[5],NULL,0);sb_printf(&resp,"{\"ok\":true}");}}
      else if(argc==2&&!strcmp(argv[1],"metadata")){sb_printf(&resp,"{\"ok\":true,\"copies\":%u,\"copies_dropped\":%u,\"cache_count\":%u,\"cache_dropped\":%u,\"faststart\":%u,\"fastlength\":%u,\"records\":[",w9g_used,w9g_dropped,w9g_caches,w9g_cache_dropped,w9g_start,w9g_length);for(unsigned k=0;k<w9g_used;k++){w9g_copy*c=&w9g_copies[k];sb_printf(&resp,"%s{\"index\":%u,\"candidate_segment_mask\":%u,\"length\":%u,\"first_unmapped\":%u,\"fast_limit_match\":%u,\"context\":",k?",":"",k,c->mask,c->length,c->first_unmapped,c->fast_limit_match);w9m_array(c->context,64);sb_printf(&resp,"}");}sb_printf(&resp,"],\"caches\":[");for(unsigned k=0;k<w9g_caches;k++)sb_printf(&resp,"%s{\"index\":%u,\"base\":%u,\"length\":%u,\"first_unmapped\":%u}",k?",":"",k,w9g_cachebase[k],w9g_length,w9g_cachebad[k]);sb_printf(&resp,"]}");}
      else if(argc==6&&(!strcmp(argv[1],"copy")||!strcmp(argv[1],"cache"))){unsigned i=strtoul(argv[2],NULL,0),at=strtoul(argv[3],NULL,0),n=strtoul(argv[4],NULL,0),unused=strtoul(argv[5],NULL,0);int cache=!strcmp(argv[1],"cache");unsigned count=cache?w9g_caches:w9g_used,limit=i<count?(cache?w9g_length:w9g_copies[i].length):0;if(unused || i>=count || n>8192 || at>limit || n>limit-at)respond_error("snapshot range");else{uint8_t*p=cache?w9g_cachedata[i]:w9g_copies[i].data;sb_printf(&resp,"{\"ok\":true,\"data\":\"");for(unsigned j=0;j<n;j++)sb_printf(&resp,"%02x",p[at+j]);sb_printf(&resp,"\"}");}}
      else respond_error("w9g config start length | segment index filepos length fixups | metadata | copy/cache index offset bytes 0");
    }else '''
needle='    if(!strcmp(argv[0],"w9history"))';assert needle in s;s=s.replace(needle,cmd+needle.lstrip(),1)
source=root/'automation.c';source.write_text(s,encoding='utf-8');meta=json.loads((O/'emulator-trace/build.json').read_text());args=next(x['compile_arguments'] for x in meta['changed_private_translation_units'] if Path(x['private']).name=='automation.c')[:];obj=root/'automation.obj'
for flag,val in [('-o',str(obj)),('-c',str(source)),('-MF',str(root/'automation.d')),('-MT',str(obj))]:args[args.index(flag)+1]=val
env=os.environ.copy();env['PATH']=str(Path(args[0]).parent)+';'+env['PATH'];q=subprocess.run(args,cwd=root,env=env,capture_output=True,text=True);(root/'compile.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
rsp=(old/'link.rsp').read_text(encoding='utf-8').replace(str(old/'automation.obj').replace('\\','/'),str(obj).replace('\\','/'));response=root/'link.rsp';response.write_text(rsp,encoding='utf-8');app=root/'app';shutil.copytree(old/'app',app,dirs_exist_ok=True);exe=app/'86Box-win9x-profiler.exe';q=subprocess.run([str(Path(args[0]).with_name('g++.exe')),'-O3','-DNDEBUG','-mwindows','@'+str(response),'-o',str(exe),'-Wl,--wrap=x86_int,--wrap=x86_doabrt,--wrap=x86_doabrt_2386'],cwd=root,env=env,capture_output=True,text=True);(root/'link.log').write_text(q.stdout+q.stderr,encoding='utf-8');assert q.returncode==0,q.stderr[-2500:]
save('emulator-gangload/build.json',{'sha256':sha(exe),'source_sha256':sha(source),'same_CPU_and_exception_objects':True,'guest_memory_writes_by_observer':False,'snapshot_scope':'DIBENG-sized KRNL386 copy candidates and complete configured fastload buffers before relocation; missing pages reported, never populated.','maximum_copies':128,'maximum_caches':4,'maximum_cache_bytes':1048576})
print('Built gangload byte snapshot observer',sha(exe),flush=True)
