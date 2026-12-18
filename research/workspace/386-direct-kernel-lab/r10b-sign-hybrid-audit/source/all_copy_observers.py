"""All observed DIBENG segment copy sources, not only42 short instruction recipes."""
from pathlib import Path
import json,gzip,collections
from ne_fastload import parse
O=Path(__file__).resolve().parent.parent
def main():
    reference=json.loads((O/'template-safe-modules/98fe/repair.json').read_text());raw=Path(reference['original']).read_bytes();ne=parse(raw);groups=collections.defaultdict(list);coverage=[]
    for folder in ['generated-block-frequency','generated-block-retired']:
        case=O/folder/'original-am386'
        if not (case/'results.json').exists():continue
        uid=json.loads((case/'results.json').read_text())['run_id'];meta=json.loads((case/'generated-objects.json').read_text());bases={b['base'] for b in meta['objects']}
        for line in gzip.open(case/'code-copy-references.jsonl.gz','rt'):
            c=json.loads(line);segment=c.get('source_segment',5);lo=c['source'];hi=lo+c['length'];pool=c['destination_base'] in bases
            groups[(segment,lo,hi,pool)].append({'case':folder,'run_id':uid,'record':c['index'],'phase':c['phase'],'consumer_CS':c['context'][0],'consumer_IP':c['context'][5],'destination_base':c['destination_base'],'destination_offset':c['destination_offset'],'completed':bool(c['completed']),'full_destination_bytes_verified':bool(c['bytes_match']),'payload_prefix':c['payload']})
        cov=json.loads((case/'copy-coverage.json').read_text());coverage.append({'case':folder,'segments':cov['segments']})
        for r in cov['segments']:
            if r['backward_attempts'] or r['unbounded_attempts']:
                groups[(r['segment'],0,r['length'],False)].append({'case':folder,'run_id':uid,'untraced_shape_requires_whole_segment_protection':True,'backward_attempts':r['backward_attempts'],'unbounded_attempts':r['unbounded_attempts']})
    references=[]
    for (seg,lo,hi,pool),witnesses in sorted(groups.items()):
        source=ne['segments'][seg-1];references.append({'type':'copy_source','segment':seg,'start':lo,'end':hi,'source_section_kind':'data' if source['flags']&1 else 'code','physical_file_offset':source['file_start']+lo if source['file_start'] else None,'observed_into_generated_object':pool,'protected':True,'witnesses':witnesses,'payload_prefix_is_not_a_full_large_copy_certificate':True,'runtime_mutable_source':seg==19})
    totals=collections.Counter()
    for r in references:totals[r['segment']]+=1
    result={'system_observed':'98fe','original_module_sha256':json.loads((O/'template-safe-modules/98fe/read-certificate.json').read_text())['original_module_sha256'],'references':references,'distinct_source_ranges_by_segment':dict(totals),'coverage':coverage,'scope':'REP MOVS source segments with known loaded DIBENG identities; all lengths up to65536 with in-bounds forward spans. Backward/wrapping/oversize attempts force complete source-segment protection. Non-REP/scatter-read closure remains separate.','other_system_runtime_coverage':False}
    (O/'all-segment-copy-observers.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    for system in ['98fe','98se','me']:
        r=json.loads((O/'template-safe-modules'/system/'repair.json').read_text());b=Path(r['original']).read_bytes();n=parse(b);refs=[];held=[]
        for item in references:
            seg=item['segment'];old=ne['segments'][seg-1];new=n['segments'][seg-1]
            equal=old['body_sha256']==new['body_sha256'] and old['fixups_sha256']==new['fixups_sha256']
            if system=='98fe' or equal:
                refs.append({**{k:v for k,v in item.items() if k!='witnesses'},'local_runtime_observed':system=='98fe','same_original_segment_and_fixup_table':equal,'evidence':'all-segment-copy-observers.json'})
            else:held.append({'segment':seg,'start':item['start'],'end':item['end'],'reason':'Different original segment or fixup table; FE runtime offsets are not an authorization for this binary.'})
        (O/f'all-copy-observers-{system}.json').write_text(json.dumps({'system':system,'references':refs,'untransferred_FE_observations':held,'runtime_observed':system=='98fe'},indent=2),encoding='utf-8')
    print('All observed copy source ranges by segment',dict(totals),flush=True)
if __name__=='__main__':main()
