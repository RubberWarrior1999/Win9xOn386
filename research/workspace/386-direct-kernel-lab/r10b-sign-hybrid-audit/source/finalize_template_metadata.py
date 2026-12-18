from pathlib import Path
import json,hashlib,csv
from ne_fastload import parse
O=Path(__file__).resolve().parent.parent
for system in ['98fe','98se','me']:
    path=O/'template-maps'/f'{system}-DIBENG.json';m=json.loads(path.read_text());binary=O/'build-template-safe-ne/native'/system/'dibeng.dll';raw=binary.read_bytes();a=parse(raw);s=a['segments'][4]
    m['canonical_private_binary']={'path':str(binary),'sha256':hashlib.sha256(raw).hexdigest(),'segment5_file_start':s['file_start'],'segment5_length':s['file_body_size'],'fastload_start':a['fastload_start'],'fastload_length':a['fastload_length'],'reference_ISO_modified':False}
    m['proof_scope']='Hash-bound ownership map of42 descriptor records and observed byte-read/copy spans. Runtime destinations/entry coverage remain explicit. This is not a semantic certificate authorizing a generator rewrite, and raw disassembly does not establish executable code.'
    m['table']['canonical_private_file_start']=s['file_start']+m['table']['start']
    for r in m['recipes']:r['canonical_private_file_offset']=s['file_start']+r['source_offset']
    path.write_text(json.dumps(m,indent=2),encoding='utf-8')
    with path.with_suffix('.csv').open('w',newline='',encoding='utf-8-sig') as f:
        fields=['recipe','table_offset','source_offset','length','physical_source_file_offset','canonical_private_file_offset','source_hex','overlaps','runtime_execution_observed'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:json.dumps(r[k]) if isinstance(r[k],list) else r[k] for k in fields} for r in m['recipes'])
print('Added canonical and original physical offsets to all three42-recipe maps',flush=True)
