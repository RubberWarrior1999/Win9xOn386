"""Private observer of complete generated objects, emission and execution separately."""
from lab import *
import subprocess,shutil,os
old=O/'emulator-recipes-r2';root=O/'emulator-generated-blocks';root.mkdir(exist_ok=True)
s=(old/'automation.c').read_text(encoding='utf-8')
# Observe longer forward copies too. Payload qualification for the42 short
# recipes stays unchanged; long copies remain protected even with prefix-only data.
s=s.replace('len>256 || source+len>w9g_seglen[4]','len>65536 || source+len>w9g_seglen[4]',1)
extra=r'''
#define W9U_MAX 2048
#define W9U_BYTES 0x3138
typedef struct {uint32_t base,length,entry,selector,phase,copies,recipe_copies,first_unmapped,first_copy,last_copy;uint32_t bridge[64],first_entry[64],last_return[64];uint64_t entries,external_entries,returns,fetches;uint8_t bytes[W9U_BYTES],executed[(W9U_BYTES+7)/8];} w9u_block;
static w9u_block w9u_blocks[W9U_MAX];static unsigned w9u_used,w9u_dropped,w9u_last_copy;static int w9u_active=-1,w9u_pending=-1;static uint32_t w9u_previous_base;
static void w9u_pre(uint32_t off,uint32_t pref){
 if(w9t_bases[4] && cs==w9t_bases[4] && off==0xe5 && (pref&65535)==0xcb66){
  if(w9u_used==W9U_MAX){w9u_dropped++;w9u_active=-1;w9u_pending=-1;}
  else {unsigned id=w9u_used++;w9u_block*b=&w9u_blocks[id];b->base=w9t_watchbase;b->length=w9t_lengths[18];if(b->length>W9U_BYTES)b->length=W9U_BYTES;uint32_t st=cpu_state.seg_ss.base+((cpu_state.seg_ss.ar_high&0x40)?ESP:(ESP&65535));uint32_t frame=w9m_read_with_cr3(cr3,st);b->entry=frame&65535;b->selector=frame>>16;b->phase=w9j_phase;b->first_copy=w9u_last_copy;b->last_copy=w9j_used;b->first_unmapped=0xffffffff;w9c_fill(b->bridge,off,pref);
   for(unsigned k=w9u_last_copy;k<w9j_used;k++){w9j_copy*c=&w9j_copies[k];if(c->destination_base==b->base){b->copies++;if(c->recipe_mask)b->recipe_copies++;}}
   for(unsigned j=0;j<b->length;j++){b->bytes[j]=0xff;if(!w9g_byte(b->base+j,&b->bytes[j])&&b->first_unmapped==0xffffffff)b->first_unmapped=j;}
   w9u_pending=id;w9u_last_copy=w9j_used;
  }
 }
 if(w9u_pending>=0){w9u_block*b=&w9u_blocks[w9u_pending];if(cs==b->base && CS==b->selector && off==b->entry){w9u_active=w9u_pending;w9u_pending=-1;}}
 if(w9u_active>=0){w9u_block*b=&w9u_blocks[w9u_active];if(cs==b->base && off<b->length){b->fetches++;b->executed[off>>3]|=1u<<(off&7);if(off==b->entry){if(!b->entries)w9c_fill(b->first_entry,off,pref);b->entries++;if(w9u_previous_base!=cs)b->external_entries++;}uint32_t op=pref&255;if(op==0x66)op=(pref>>8)&255;if(op==0xcb || op==0xc3 || op==0xc2 || op==0xca){b->returns++;w9c_fill(b->last_return,off,pref);}}}
 w9u_previous_base=cs;
}
'''
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s;s=s.replace(needle,extra+'\n'+needle,1)
needle=' w9j_pre(off,pref);';assert needle in s;s=s.replace(needle,needle+'\n w9u_pre(off,pref);',1)
cmd=r'''
    if(!strcmp(argv[0],"w9u")){
      resp.len=0;
      if(argc==2&&!strcmp(argv[1],"metadata")){sb_printf(&resp,"{\"ok\":true,\"records\":%u,\"dropped\":%u,\"objects\":[",w9u_used,w9u_dropped);for(unsigned k=0;k<w9u_used;k++){w9u_block*b=&w9u_blocks[k];sb_printf(&resp,"%s{\"index\":%u,\"base\":%u,\"length\":%u,\"entry\":%u,\"selector\":%u,\"phase\":%u,\"copy_events\":%u,\"recipe_copy_events\":%u,\"first_copy\":%u,\"last_copy\":%u,\"first_unmapped\":%u,\"entry_fetches\":%llu,\"entries_from_outside_object\":%llu,\"return_attempts\":%llu,\"instruction_fetches\":%llu,\"bridge\":",k?",":"",k,b->base,b->length,b->entry,b->selector,b->phase,b->copies,b->recipe_copies,b->first_copy,b->last_copy,b->first_unmapped,(unsigned long long)b->entries,(unsigned long long)b->external_entries,(unsigned long long)b->returns,(unsigned long long)b->fetches);w9m_array(b->bridge,64);sb_printf(&resp,",\"first_entry\":");w9m_array(b->first_entry,64);sb_printf(&resp,",\"last_return_attempt\":");w9m_array(b->last_return,64);sb_printf(&resp,"}");}sb_printf(&resp,"]}");}
      else if(argc==5&&!strcmp(argv[1],"read")){unsigned k=strtoul(argv[2],NULL,0),at=strtoul(argv[3],NULL,0),n=strtoul(argv[4],NULL,0);if(k>=w9u_used||n>8192||at+n>w9u_blocks[k].length)respond_error("block range");else{sb_printf(&resp,"{\"ok\":true,\"data\":\"");for(unsigned j=at;j<at+n;j++)sb_printf(&resp,"%02x",w9u_blocks[k].bytes[j]);sb_printf(&resp,"\"}");}}
      else if(argc==3&&!strcmp(argv[1],"executed")){unsigned k=strtoul(argv[2],NULL,0);if(k>=w9u_used)respond_error("block index");else{sb_printf(&resp,"{\"ok\":true,\"bitmap\":\"");for(unsigned j=0;j<(w9u_blocks[k].length+7)/8;j++)sb_printf(&resp,"%02x",w9u_blocks[k].executed[j]);sb_printf(&resp,"\"}");}}
      else respond_error("w9u metadata | read index offset length | executed index");
    }else '''
needle='    if(!strcmp(argv[0],"w9j"))';assert needle in s;s=s.replace(needle,cmd+needle.lstrip(),1)
# Reuse exactly the earlier compilation/link recipe, changing only this private
# automation object. CPU and exception implementation objects are unchanged.
tail=(O/'source/build_recipe_profiler.py').read_text().split("source=root/'automation.c';",1)[1]
tail="source=root/'automation.c';"+tail
tail=tail[:tail.index("save('emulator-recipes/build.json'")]
exec(compile(tail,'private-block-observer-build','exec'))
save('emulator-generated-blocks/build.json',{'sha256':sha(exe),'source_sha256':sha(source),'same_CPU_exception_objects':True,'host_only_memory_reads':True,'guest_memory_modified':False,'capacity':2048,'object_capacity':0x3138,'distinguishes_generation_from_execution':True,'long_forward_code_copy_bound':65536,'backward_and_non_REP_copy_closure':False,'instruction_costs_charged_by_observer':0})
print('Built whole-generated-object observer',sha(exe),flush=True)
