"""Instruction-level evidence for complete generated objects, excluding data tails."""
from recipe_superopt import *
from graphics_template_inventory import decode_graph,C
import gzip,collections
analysis=json.loads((F/'generated-retired-analysis.json').read_text());bad={'bswap','xadd','cmpxchg','cmpxchg8b','invlpg','cpuid','invd','wbinvd','rdtsc','rdmsr','wrmsr'};summary=collections.defaultdict(collections.Counter);features=[]
with gzip.open(F/'generated-instruction-map.jsonl.gz','wt',encoding='utf-8') as output:
    for r in analysis['objects']:
        tag=r['case'];case=O/'generated-block-retired/original-am386' if tag.startswith('retired-') else O/'generated-block-controls/original-dlc';body=(case/'objects'/f"object-{r['record']:04}.bin").read_bytes();graph,scope=decode_graph(body,C.CS_MODE_32,0,[r['entry']]);bits=(case/'objects'/f"executed-{r['record']:04}.bin").read_bytes();freq=dict(r.get('retired_instruction_counts',[]));instructions=[]
        for at,i in sorted(graph.items()):
            observed=bool(bits[at>>3]>>(at&7)&1);groups=[i.group_name(g) for g in i.groups];post386=i.mnemonic in bad or i.mnemonic.startswith('cmov') or bool(set(groups)&{'mmx','sse1','sse2','sse3','ssse3','sse41','sse42','avx','avx2','avx512'})
            instructions.append({'offset':at,'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str,'observed_fetch':observed,'retired_count':freq.get(at,0) if tag.startswith('retired-') else None,'EFLAGS_metadata':hex(i.eflags)})
            if observed and post386:features.append({'case':tag,'object':r['record'],'offset':at,'instruction':i.mnemonic+' '+i.op_str,'bytes':i.bytes.hex(),'retired_count':freq.get(at)})
        code_key=hashlib.sha256(b''.join(struct.pack('<I',i['offset'])+bytes.fromhex(i['bytes']) for i in instructions)).hexdigest();summary[tag]['objects']+=1
        output.write(json.dumps({'case':tag,'object':r['record'],'entry':r['entry'],'full_object_sha256':r['object_sha256'],'code_only_sha256':code_key,'CFG':scope,'instructions':instructions})+'\n')
assert not any(f['case'].startswith('retired-') for f in features),features[:5]
(F/'generated-ISA-audit.json').write_text(json.dumps({'profiles':{k:dict(v) for k,v in summary.items()},'targeted_post386_mnemonics':sorted(bad),'observed_post386_features':features,'Am386_no_targeted_post386_instructions_observed':True,'scope':'Actual generated-entry CFG and observed instruction starts, not linear decoding of stale code/data. Targeted integer/modern feature audit, not an all-ISA formal certificate.','historical_XBTS_probe_is_outside_generated_object_and_unchanged':True},indent=2),encoding='utf-8')
# Same-linear-object copy overlaps: never substitute snapshot/memmove semantics
# for the actual sequential REP behavior when destination follows the source.
ledger=json.loads((O/'all-segment-copy-observers.json').read_text());overlaps=[]
for r in ledger['references']:
    if r['segment']!=19:continue
    for w in r['witnesses']:
        if not w.get('case') or 'destination_offset' not in w:continue
        case=O/w['case']/'original-am386';coverage=json.loads((case/'copy-coverage.json').read_text());base=next(s['base'] for s in coverage['segments'] if s['segment']==19)
        lo=w['destination_offset'];hi=lo+r['end']-r['start']
        if w['destination_base']==base and lo<r['end'] and r['start']<hi:
            overlaps.append({'case':w['case'],'copy_record':w['record'],'source_start':r['start'],'source_end':r['end'],'destination_start':lo,'destination_end':hi,'consumer_IP':w['consumer_IP'],'forward_destination_after_source':lo>r['start'],'pre_copy_prefix_equality_is_not_a_correctness_test_for_this_shape':True})
(O/'generated-self-copy-overlaps.json').write_text(json.dumps({'observations':overlaps,'count':len(overlaps),'same_linear_object_scope':True,'must_model_REP_in_actual_unit_order':True,'not_a_memmove_snapshot_copy_contract':True,'known_reference_bytes_are_not_reusable_padding':True},indent=2),encoding='utf-8')
print('Published full generated instruction map; targeted ISA audit passed on Am386;',len(overlaps),'overlapping code-object copies',flush=True)
