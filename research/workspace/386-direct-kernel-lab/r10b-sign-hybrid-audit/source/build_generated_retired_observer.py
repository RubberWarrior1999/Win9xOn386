"""Use the existing CPU post-op callback, separating retirement from #PF retries."""
from lab import *
import subprocess,shutil,os
old=O/'emulator-generated-frequency';root=O/'emulator-generated-retired';root.mkdir(exist_ok=True)
s=(old/'automation.c').read_text()
needle='void w9p_tick(uint32_t linear, uint16_t selector, uint32_t off, uint32_t prefix, uint32_t address_space, int mode, int ok)\n{'
assert needle in s
s=s.replace(needle,'static void w9u_result(uint32_t,uint16_t,uint32_t,uint32_t,int,int);\n'+needle+'\n    w9u_result(linear,selector,off,prefix,mode,ok);',1)
needle='if(b->frequency[off]!=0xffffffff)b->frequency[off]++;else b->frequency_overflow=1;'
assert needle in s;s=s.replace(needle,'',1)
s=s.replace('uint32_t frequency[W9U_BYTES],frequency_overflow;','uint32_t frequency[W9U_BYTES],frequency_overflow;uint64_t retired,aborted,partial_REP;',1)
extra=r'''
static void w9u_result(uint32_t linear,uint16_t selector,uint32_t off,uint32_t pref,int mode,int ok){
 if(mode!=32 || w9u_active<0)return;w9u_block*b=&w9u_blocks[w9u_active];if(linear-off!=b->base || off>=b->length)return;
 if(!ok){b->aborted++;return;}int repeat=0,addr16=0;unsigned p=0;uint32_t bytes=pref;while(p<4){unsigned op=(bytes>>(8*p))&255;if(op==0xf3||op==0xf2){repeat=1;p++;}else if(op==0x67){addr16=!addr16;p++;}else if(op==0x66||op==0x26||op==0x2e||op==0x36||op==0x3e||op==0x64||op==0x65){p++;}else break;}
 unsigned op=p<4?(bytes>>(8*p))&255:0;
 if(repeat && (op==0xa4||op==0xa5||op==0xaa||op==0xab) && (ECX&(addr16?65535:0xffffffff))){b->partial_REP++;return;}
 b->retired++;if(b->frequency[off]!=0xffffffff)b->frequency[off]++;else b->frequency_overflow=1;
}
'''
needle='static void w9c_pre(uint32_t off,uint32_t pref){';assert needle in s;s=s.replace(needle,extra+'\n'+needle,1)
needle='      else if(argc==3&&!strcmp(argv[1],"frequencies"))'
extra=r'''      else if(argc==3&&!strcmp(argv[1],"retirement")){unsigned k=strtoul(argv[2],NULL,0);if(k>=w9u_used)respond_error("block index");else{w9u_block*b=&w9u_blocks[k];sb_printf(&resp,"{\"ok\":true,\"counter_kind\":\"retired_nonstrings_and_completed_REP_MOVS_STOS\",\"retired\":%llu,\"aborted\":%llu,\"partial_REP\":%llu,\"pre_instruction_fetches\":%llu,\"overflow\":%u}",(unsigned long long)b->retired,(unsigned long long)b->aborted,(unsigned long long)b->partial_REP,(unsigned long long)b->fetches,b->frequency_overflow);}}
'''
assert needle in s;s=s.replace(needle,extra+needle,1)
tail=(O/'source/build_recipe_profiler.py').read_text().split("source=root/'automation.c';",1)[1];tail="source=root/'automation.c';"+tail;tail=tail[:tail.index("save('emulator-recipes/build.json'")];exec(compile(tail,'post-op-frequency-build','exec'))
save('emulator-generated-retired/build.json',{'sha256':sha(exe),'same_CPU_exception_objects':True,'CPU_callback_provenance':'Existing386.c and386_dynarec.c w9p_tick after opcode handler, using saved original CS/base/PC/prefix/mode and !abrt&&!reset.','guest_memory_modified':False,'per_instruction_counts_are_retirement_not_fetches':True,'REP_partial_chunks_counted_separately':True})
print('Built retirement-qualified generated-code profiler',sha(exe),flush=True)
