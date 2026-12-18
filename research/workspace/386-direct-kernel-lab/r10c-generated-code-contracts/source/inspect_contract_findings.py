from pathlib import Path
import json,collections
O=Path(__file__).resolve().parent.parent;r=json.loads((O/'runtime-buffer-contract-analysis.json').read_text());case=O/'windows/original-am386';s=json.loads((case/'buffer-rep-stores.json').read_text())['stores'];byid={x['index']:x for x in s}
print('FIRST WRITER SITES',collections.Counter((x['writer_owner']['module'],x['writer_owner'].get('segment'),hex(x['previous_instruction']['offset']),x['previous_instruction']['instruction']) for x in r['first_writers']))
print('BULK STORE SITES',collections.Counter((x['owner']['module'],x['owner'].get('segment'),hex(x['instruction']['offset']),x['instruction']['instruction']) for x in r['bulk_store_interpretation']))
used=collections.Counter(x['covering_completed_store_after_generation'] for x in r['write_before_read']);print('COVERING STORE IDs',len(used),'opcodes',collections.Counter(hex(byid[k]['opcode']) for k in used if k is not None))
for k,n in used.most_common(5):
    v=byid[k];print('STORE',k,'covers',n,'instruction',next(x for x in r['bulk_store_interpretation'] if x['index']==k),'before',v['before'][:34],'after',v['after'][:34])
print('PFERRORS',collections.Counter(x['error'] for x in r['generated_page_faults']))
for x in r['generated_page_faults'][:4]:print('PF',x)
print('FIRSTWRITER',r['first_writers'][0])
