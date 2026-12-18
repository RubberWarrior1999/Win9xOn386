"""Separate spatial overlap with a generated object from observed code-byte reads."""
from pathlib import Path
import json,gzip,collections,hashlib
O=Path(__file__).resolve().parent.parent
case=O/'generated-block-retired/original-am386'
objects=json.loads((case/'generated-objects.json').read_text())['objects']
copies=[json.loads(x) for x in gzip.open(case/'code-copy-references.jsonl.gz','rt')]
rows=[]
for c in copies:
    if c.get('source_segment',5)!=19:continue
    prior=[b for b in objects if b['base']==c['context'][13] and b['last_copy']<=c['index']]
    b=prior[-1] if prior else None
    sample=bytes.fromhex(c['payload']);lo=c['source'];body=(case/'objects'/f"object-{b['index']:04}.bin").read_bytes() if b else b''
    match=bool(b and sample and body[lo:lo+len(sample)]==sample)
    rows.append({'copy':c['index'],'phase':c['phase'],'source_start':lo,'length':c['length'],'source_base':c['context'][13],'consumer_selector':c['context'][0],'consumer_base':c['context'][1],'consumer_IP':c['context'][5],'destination_base':c['destination_base'],'latest_preceding_object':b['index'] if b else None,'sample_length':len(sample),'sample_matches_latest_code_snapshot':match,'sample_all_zero':bool(sample) and not any(sample),'completed':bool(c['completed'])})
counter=collections.Counter((r['consumer_selector'],r['consumer_base'],r['consumer_IP'],r['destination_base']) for r in rows)
result={'run':str(case),'source_segment':19,'copy_records':len(rows),'consumer_sites':[{'CS':a,'CSbase':b,'IP':c,'destination_base':d,'copies':n} for (a,b,c,d),n in counter.items()],'latest_snapshot_matching_prefixes':sum(r['sample_matches_latest_code_snapshot'] for r in rows),'zero_prefixes':sum(r['sample_all_zero'] for r in rows),'rows':rows,'interpretation':'A source address within the mutable generated-code allocation is a spatial ownership reference. It does not prove code-byte observation at that time. Payloads are compared to the latest preceding generation snapshot; nonmatching prefixes do not certify semantic roles or alias closure. Keep protection until epoch/consumer contracts are closed.','code_bytes_read_proved_by_address_alone':False,'all_consumers_semantically_classified':False}
(O/'generated-copy-epoch-classification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print({k:v for k,v in result.items() if k not in ('rows','interpretation')},flush=True)
