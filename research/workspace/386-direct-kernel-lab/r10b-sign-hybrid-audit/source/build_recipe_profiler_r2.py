"""Strict REP completion checks; retain the first observer revision unchanged."""
from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/build_recipe_profiler.py').read_text(encoding='utf-8').replace("root=O/'emulator-recipes'","root=O/'emulator-recipes-r2'").replace("'emulator-recipes/build.json'","'emulator-recipes-r2/build.json'")
s=s.replace('#define W9J_RECORDS 4096','#define W9J_RECORDS 16384')
s=s.replace('phase,completed,bytes_match,descriptor_offset;','phase,completed,bytes_match,descriptor_offset,address_mask,resume_pc;')
needle='uint32_t oldpc=c->context[5],oldbase=c->context[1];if(CS==c->context[0]'
assert needle in s;s=s.replace(needle,'uint32_t oldpc=c->context[5],oldbase=c->context[1];if(CS==c->context[0] && cs==oldbase && off==oldpc)return;if(CS==c->context[0]',1)
needle='w9c_fill(c->after,off,pref);c->completed=1;c->bytes_match=1;'
assert needle in s;s=s.replace(needle,'w9c_fill(c->after,off,pref);c->completed=off==c->resume_pc && !(ECX&c->address_mask) && (ESI&c->address_mask)==((c->source+c->length)&c->address_mask) && (EDI&c->address_mask)==((c->destination_offset+c->length)&c->address_mask);c->bytes_match=c->completed;',1)
s=s.replace('if(w9j_used==W9J_RECORDS){w9j_dropped++;return;}','if(w9j_used==W9J_RECORDS){w9j_dropped++;for(int j=0;j<512;j++)w9j_maps[j].valid=0;return;}',1)
needle='c->phase=w9j_phase;c->recipe_mask=mask;'
assert needle in s;s=s.replace(needle,'c->phase=w9j_phase;c->address_mask=addr16?65535:0xffffffff;c->resume_pc=off+p+1;c->recipe_mask=mask;',1)
s=s.replace("'copy_record_capacity':4096","'copy_record_capacity':16384,'strict_REP_completion_checks':True,'execution_after_record_overflow':'disabled; counters are lower bounds'")
exec(compile(s,'recipe-observer-r2','exec'),dict(__name__='__main__',__file__=__file__))
