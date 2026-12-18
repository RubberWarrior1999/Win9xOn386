from lab import *
import subprocess,shutil,os
old=O/'emulator-generated-blocks-r2';root=O/'emulator-generated-frequency';root.mkdir(exist_ok=True)
s=(old/'automation.c').read_text()
s=s.replace('uint64_t entries,external_entries,returns,fetches,mismatches,outside;','uint64_t entries,external_entries,returns,fetches,mismatches,outside;uint32_t frequency[W9U_BYTES],frequency_overflow;')
s=s.replace('b->fetches++;int same=1;','b->fetches++;if(b->frequency[off]!=0xffffffff)b->frequency[off]++;else b->frequency_overflow=1;int same=1;',1)
needle='      else if(argc==3&&!strcmp(argv[1],"executed"))'
extra=r'''      else if(argc==3&&!strcmp(argv[1],"frequencies")){unsigned k=strtoul(argv[2],NULL,0);if(k>=w9u_used)respond_error("block index");else{w9u_block*b=&w9u_blocks[k];sb_printf(&resp,"{\"ok\":true,\"overflow\":%u,\"sites\":[",b->frequency_overflow);int first=1;for(unsigned j=0;j<b->length;j++)if(b->frequency[j]){sb_printf(&resp,"%s[%u,%u]",first?"":",",j,b->frequency[j]);first=0;}sb_printf(&resp,"]}");}}
'''
assert needle in s;s=s.replace(needle,extra+needle,1)
s=s.replace('descriptor_offset,address_mask,resume_pc;','descriptor_offset,address_mask,resume_pc,source_segment;')
needle='static void w9j_pre(uint32_t off,uint32_t pref){'
extra='static uint64_t w9j_backward[32],w9j_unbounded[32];\n'
assert needle in s;s=s.replace(needle,extra+needle,1)
s=s.replace('if(!w9t_bases[4] || (cpu_state.flags&0x400))return;','if(!w9t_bases[4])return;',1)
needle='if(!repeat || p>=4 || (op[p]!=0xa4 && op[p]!=0xa5) || sourcebase!=w9t_bases[4])return;'
replace='if(!repeat || p>=4 || (op[p]!=0xa4 && op[p]!=0xa5))return;int source_segment=-1;for(int j=0;j<32;j++)if(w9t_bases[j] && sourcebase==w9t_bases[j]){source_segment=j;break;}if(source_segment<0)return;if(cpu_state.flags&0x400){w9j_backward[source_segment]++;return;}'
assert needle in s;s=s.replace(needle,replace,1)
needle='if(!len || len>65536 || source+len>w9g_seglen[4])return;uint32_t descriptor;uint64_t mask=w9j_recipe_mask(source,len,off,&descriptor);'
replace='if(!len)return;if(len>65536 || source+len>w9t_lengths[source_segment]){w9j_unbounded[source_segment]++;return;}uint32_t descriptor=0xffffffff;uint64_t mask=source_segment==4?w9j_recipe_mask(source,len,off,&descriptor):0;'
assert needle in s;s=s.replace(needle,replace,1)
s=s.replace('c->source=source;c->length=len;','c->source=source;c->source_segment=source_segment+1;c->length=len;',1)
needle=r'\"source\":%u,\"length\":%u'
assert needle in s;s=s.replace(needle,r'\"source\":%u,\"source_segment\":%u,\"length\":%u',1)
needle='k,c->source,c->length,c->destination_base'
assert needle in s;s=s.replace(needle,'k,c->source,c->source_segment,c->length,c->destination_base',1)
needle='      else if(argc==4&&!strcmp(argv[1],"copies"))'
extra=r'''      else if(argc==2&&!strcmp(argv[1],"coverage")){sb_printf(&resp,"{\"ok\":true,\"segments\":[");for(unsigned j=0;j<32;j++){if(j)sb_printf(&resp,",");sb_printf(&resp,"{\"segment\":%u,\"base\":%u,\"length\":%u,\"backward_attempts\":%llu,\"unbounded_attempts\":%llu}",j+1,w9t_bases[j],w9t_lengths[j],(unsigned long long)w9j_backward[j],(unsigned long long)w9j_unbounded[j]);}sb_printf(&resp,"]}");}
'''
assert needle in s;s=s.replace(needle,extra+needle,1)
tail=(O/'source/build_recipe_profiler.py').read_text().split("source=root/'automation.c';",1)[1];tail="source=root/'automation.c';"+tail;tail=tail[:tail.index("save('emulator-recipes/build.json'")];exec(compile(tail,'private-generated-frequency-build','exec'))
save('emulator-generated-frequency/build.json',{'sha256':sha(exe),'same_CPU_exception_objects':True,'guest_memory_modified':False,'per_instruction_versioned_counts':True,'all_loaded_DIBENG_segment_forward_copy_sources':True,'untraced_backward_or_wrapping_attempts_force_whole_source_segment_protection':True,'code_vs_data_origin_classification_is_separate':True})
print('Built all-segment copy/per-instruction observer',sha(exe),flush=True)
