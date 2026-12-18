from pathlib import Path
import json,gzip,collections
O=Path(__file__).resolve().parent.parent
case=O/'generated-block-retired/original-am386'
meta=json.loads((case/'generated-objects.json').read_text())
print('object sample',str(meta['objects'][0])[:1200])
rows=[]
for line in gzip.open(case/'code-copy-references.jsonl.gz','rt'):
    c=json.loads(line)
    if c.get('source_segment',5) in (2,19):rows.append(c)
for seg in (2,19):
    part=[r for r in rows if r.get('source_segment',5)==seg]
    counts=collections.Counter((r['context'][0],r['context'][5],r['destination_base']) for r in part)
    print('SOURCE',seg,'count',len(part),'consumers',counts.most_common(8))
    for r in part[:3]:print(json.dumps(r)[:1600])
p=O/'recipe-superopt/generated-retired-analysis.json'
a=json.loads(p.read_text());print('analysis keys',list(a));print('analysis summary',str(a.get('summary'))[:3500])
for k,v in a.items():
    if isinstance(v,list) and v:print('list',k,'len',len(v),'sample',str(v[0])[:2500])
