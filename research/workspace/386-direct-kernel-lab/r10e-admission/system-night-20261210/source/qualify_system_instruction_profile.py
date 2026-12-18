"""New 16-site setup and count-correlation controls using existing RAM fixture."""
from pathlib import Path
import sys,json,datetime
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from system_instruction_profile import prepare,delta,compare_public_api
s=(N/'source/qualify_system_runtime_binding.py').read_text();s=s[:s.index('\ntests=[')]
ns={'__file__':str(__file__),'__name__':'reused_RAM_fixture_only'};exec(compile(s,'RAM-fixture-for-new-site-counters','exec'),ns)
commands=[];rpc=lambda text:commands.append(text)
sites=prepare(ns['reader'],ns['A'],ns['kbound'],ns['vbound'],rpc)
assert len(sites)==16 and len(commands)==18 and commands[0]=='w9p reset' and commands[-1]=='w9p on'
assert len({s['linear'] for s in sites})==16
assert [s['API_id'] for s in sites[6:11]]==[0,1,2,3,5]
assert sites[3]['prefix_bytes']=='8bc1891e' and sites[4]['prefix_bytes']=='891e8942'
tests=['16 distinct live byte-bound sites and18host commands','public API map matches actual target IDs','match MOV/store exact bytes']
pa,_=ns['reader'].translate(ns['A'],sites[3]['linear']);ns['r'].data[pa]^=1;commands.clear()
try:prepare(ns['reader'],ns['A'],ns['kbound'],ns['vbound'],rpc)
except AssertionError:assert not commands;tests.append('altered interior code rejected before arming')
else:raise AssertionError('changed interior accepted')
ns['r'].data[pa]^=1
before={'ms':10,'overflow':0,'buckets':[{'id':6,'cs':0x137,'cs_base':0,'cr3':0x10000,'retired_entries':3,'aborted_opcode_attempts':1}]}
after={'ms':20,'overflow':0,'buckets':[{'id':6,'cs':0x137,'cs_base':0,'cr3':0x10000,'retired_entries':5,'aborted_opcode_attempts':2},
 {'id':7,'cs':0x137,'cs_base':0,'cr3':0x20000,'retired_entries':1,'aborted_opcode_attempts':0}]}
d=delta(before,after);assert d['buckets'][0]['retired_entries']==2 and d['buckets'][0]['aborted_opcode_attempts']==1;tests.append('monotone delta and new CR3 bucket')
rows=[{'id':0,'before':[0x137,0],'cr3':0x10000} for _ in range(3)]+[{'id':1,'before':[0x137,0],'cr3':0x20000}]
assert compare_public_api(d,rows,sites)['public_API_entry_attempts_equal_instruction_attempts'];tests.append('independent API attempts equal retired plus aborted')
assert not compare_public_api(d,rows[:-1],sites)['public_API_entry_attempts_equal_instruction_attempts'];tests.append('missing API record counterexample detected')
bad={**after,'overflow':1};assert not delta(before,bad)['valid_no_capacity_loss'];tests.append('overflow invalidates counts')
bad={**after,'buckets':[{**after['buckets'][0],'cs_base':0x1000}]};assert not delta(before,bad)['all_buckets_flat_CS'];tests.append('unexpected nonflat alias reported')
try:delta(after,before)
except AssertionError:tests.append('counter reset regression rejected')
else:raise AssertionError('nonmonotone accepted')
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'passed':len(tests),'controls':tests,'sites':sites,
 'VM_started':False,'RAM_saved':False,'native_counter_qualification_still_required':True}
(N/'system-instruction-profile-qualification.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'passed':len(tests),'sites':len(sites),'VM_started':False}))
