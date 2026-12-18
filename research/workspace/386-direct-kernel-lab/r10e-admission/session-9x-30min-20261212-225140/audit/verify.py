"""Evidence-only verification, no replay, no writes."""
from pathlib import Path
import json,hashlib
A=Path(__file__).resolve().parent
def read(name):return json.loads((A/name).read_bytes())
for f in ['checkpoint-01.json','checkpoint-final.json']:
 cp=read(f)
 for name,digest in cp['hashes'].items():
  assert hashlib.sha256((A/name).read_bytes()).hexdigest()==digest,name
 print(f,len(cp['hashes']),'SHA256 OK')
summary=read('summary.json')
assert len(summary)==3 and sum(i['total'] for i in summary)==75
assert sum(sum(i['raw5'].values()) for i in summary)==114
assert sum(len(i['LE16_entries']) for i in summary)==21
assert sum(i['USE16_executable_objects'] for i in summary)==29
for r in summary:
 s=r['system']
 assert read(s+'-realmode.json')['tests']==140
 assert read(s+'-guard-tests.json')['no_cpuid_composed_including_two_input_carries']==256
 assert len(read(s+'-dispatch.json')['controls'])==24
 assert sum(k['result']=='unsat' for k in read(s+'-producer.json')['tests'])==5
 bound=read(s+'-bound.json')
 assert sum(k['bytes_identical'] and k['fields_equal'] for k in bound['windows'])==11
 assert bound['CPU_store_dominates_init'] and bound['init_dominates_direct_consumer_call']
 if s!='me':assert read(s+'-retry.json')['controls']['stock_returned']==48
assert read('me-selector.json')['tests']==128
print('Audit aggregates OK')

