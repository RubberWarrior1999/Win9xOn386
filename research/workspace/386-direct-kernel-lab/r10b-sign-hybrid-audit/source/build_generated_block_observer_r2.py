from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/build_generated_block_observer.py').read_text()
s=s.replace("root=O/'emulator-generated-blocks'","root=O/'emulator-generated-blocks-r2'").replace("save('emulator-generated-blocks/build.json'","save('emulator-generated-blocks-r2/build.json'")
s=s.replace('uint64_t entries,external_entries,returns,fetches;','uint64_t entries,external_entries,returns,fetches,mismatches,outside;')
needle='if(cs==b->base && off<b->length){b->fetches++;'
replacement='if(cs==b->base && off>=b->length)b->outside++;if(cs==b->base && off<b->length){b->fetches++;int same=1;for(unsigned j=0;j<15 && off+j<b->length;j++){uint8_t value;if(!w9g_byte(cs+off+j,&value)||value!=b->bytes[off+j])same=0;}if(!same)b->mismatches++;'
assert needle in s;s=s.replace(needle,replacement,1)
needle=r'\"instruction_fetches\":%llu,\"bridge\":'
assert needle in s;s=s.replace(needle,r'\"instruction_fetches\":%llu,\"fetch_windows_mismatched\":%llu,\"fetches_outside_snapshot\":%llu,\"bridge\":',1)
needle='(unsigned long long)b->fetches);w9m_array'
assert needle in s;s=s.replace(needle,'(unsigned long long)b->fetches,(unsigned long long)b->mismatches,(unsigned long long)b->outside);w9m_array',1)
exec(compile(s,'whole-generated-object-observer-r2','exec'),dict(__file__=__file__,__name__='__main__'))
