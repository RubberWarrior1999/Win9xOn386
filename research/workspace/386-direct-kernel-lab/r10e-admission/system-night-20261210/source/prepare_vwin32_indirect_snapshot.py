"""Prepare small stock/Me11 VWIN32 initial-pointer witnesses; no VM/disk writes."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;sys.path.insert(0,str(N/'source'))
from le_readonly_v3 import LE
m=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text())['modules'][-1];raw=Path(m['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==m['source_sha256'];le=LE(raw);ddb=le.ddb_info()
assert ddb['PM_API']==(5,0x19c)
identity=json.loads((N/'Me11-installed-VWIN32-identity.json').read_text());assert identity['all_object_payloads_byte_equal']
window=le.at(5,0x19c,16);fix=[]
for r in le.records:
 if r['source'][0]==5 and 0x19c<=r['source'][1]<0x1ac:
  assert r['source_type']==7 and r['width']==4 and r['additive'] is None
  fix.append({'offset':r['source'][1]-0x19c,'target':r['target']})
assert fix==[{'offset':12,'target':(6,0x5bc)}]
switch=json.loads((N/'VWIN32-bounded-switch-expansion.json').read_text())['modules'][-1];assert switch['table']==[6,0x5bc]
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stock_source_SHA256':m['source_sha256'],
 'Me11_payload_identity_reference':'Me11-installed-VWIN32-identity.json','Me11_payload_identity_reference_SHA256':hashlib.sha256((N/'Me11-installed-VWIN32-identity.json').read_bytes()).hexdigest(),
 'DDB_offset':ddb['offset'],'PM_API':ddb['PM_API'],'PM_API_bytes':window.hex(),'PM_API_HIGHLOW_fields':fix,
 'Win32_table':m['Win32_registration']['table'],'switch_table':switch['table'],'initial_switch_entries':switch['initial_table_entries'],
 'bounded_pointer_windows':[{'object':6,'offset':a,'length':16,'not_a_certified_array_length':True} for a in [0x614,0x654,0x770]],
 'object_sizes':{o['object']:o['size'] for o in le.objects},'compare_worker':[1,0x1b20],'Windows_or_ISO_modified':False}
p=N/'Me11-VWIN32-indirect-byte-contract.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8');print('Prepared16code bytes,22switch targets,3bounded pointer windows; no VM')
