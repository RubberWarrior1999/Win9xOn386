from pathlib import Path
import struct,json
from ne_fastload import parse,audit,finalize,sha
O=Path(__file__).resolve().parent.parent;P=O.parent
stock=next((P/'full-audit/stock/98fe').rglob('dibeng.dll')).read_bytes()
bad=(P/'r3/native/98fe/dibeng.dll').read_bytes();h=parse(bad)['NE_offset'];tests=[]
def check(name,condition):
    assert condition,name;tests.append({'test':name,'passed':True})
check('original_DIBENG_coherent',not audit(stock)['issues'])
check('displaced_preload_segment5_rejected','segment_5_body_or_fixups_outside_fastload' in audit(bad)['issues'])
rebuilt,r=finalize(bad);plain,q=finalize(bad,'conventional')
check('reconstructed_all_preload_spans_inside',all(s['inside_fastload'] for s in parse(rebuilt)['segments'] if s['preload'] and s['file_start']))
check('reconstructed_whole_file_extent_backed',parse(rebuilt)['fastload_end']==len(rebuilt))
check('conventional_flag_and_both_words_cleared',plain[h+0x37]&8==0 and plain[h+0x38:h+0x3c]==bytes(4))
for policy,out in [('reconstructed',rebuilt),('conventional',plain)]:
    a=parse(bad);b=parse(out)
    check(policy+'_all_bodies_exact',all(x['body_sha256']==y['body_sha256'] for x,y in zip(a['segments'],b['segments'])))
    check(policy+'_all_fixup_tables_exact',all(x['fixups_sha256']==y['fixups_sha256'] for x,y in zip(a['segments'],b['segments'])))
    check(policy+'_ordinals_flags_sizes_allocations_preserved',all(all(x[k]==y[k] for k in ['index','flags','size_field','minimum_allocation_field']) for x,y in zip(a['segments'],b['segments'])))
z=bytearray(stock);struct.pack_into('<H',z,h+0x3a,65535)
check('fastload_past_EOF_rejected','fastload_extends_beyond_EOF' in audit(z)['issues'])
z=bytearray(stock);struct.pack_into('<H',z,h+0x3a,0)
check('enabled_zero_length_rejected','enabled_zero_length' in audit(z)['issues'])
z=bytearray(stock);a=parse(stock);s=a['segments'][4];struct.pack_into('<H',z,h+0x3a,(s['file_start']+s['file_body_size']-a['fastload_start'])>>a['alignment_shift_effective'])
check('body_inside_but_fixups_outside_rejected','segment_5_body_or_fixups_outside_fastload' in audit(z)['issues'])
z=bytearray(stock);z[h+0x36]=1
try:finalize(z);ok=False
except ValueError:ok=True
check('OS2_thunk_fields_not_reinterpreted',ok)
z=bytearray(stock);z[h+0x37]&=~8
check('disabled_stale_fields_reported_as_warning_not_active_fastload',not audit(z)['issues'] and bool(audit(z)['warnings']))
check('source_bytearrays_not_mutated',sha(bad)==sha((P/'r3/native/98fe/dibeng.dll').read_bytes()))
check('DIBENG_sector_units_are_16_bytes_not_disk_sectors',parse(stock)['logical_sector_bytes']==16 and parse(stock)['fastload_start']==0x620 and parse(stock)['fastload_end']==0x20fa0)
z=bytearray(stock);s=parse(stock)['segments'][0];at=s['file_start']+s['file_body_size']+2
kind,flags,src=struct.unpack_from('<BBH',z,at)
assert not flags&4 and src+2<=s['file_body_size']
struct.pack_into('<H',z,s['file_start']+src,src)
check('cyclic_fixup_source_chain_rejected','segment_1_fixup_chain_invalid_or_unsupported' in audit(z)['issues'])
(O/'fastload-regressions.json').write_text(json.dumps({'passed':True,'tests':tests,'count':len(tests),'originals_modified':False},indent=2),encoding='utf-8')
for system in ['98fe','98se','me']:
    source=P/'r3/native'/system/'dibeng.dll';raw=source.read_bytes()
    for policy in ['reconstruct','conventional']:
        out,report=finalize(raw,policy);dest=O/'fastload-reconstruction'/system/policy;dest.mkdir(parents=True,exist_ok=True)
        (dest/'dibeng.dll').write_bytes(out);(dest/'audit.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(len(tests),'fastload regressions passed; six private module variants built',flush=True)
