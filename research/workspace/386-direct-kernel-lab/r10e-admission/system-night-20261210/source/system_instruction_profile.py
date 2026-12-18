"""Exact bound USE32 instruction counts. No return-stack assumptions for sites."""
import struct,collections
def prepare(reader,cr3,kernel,vwin,rpc):
 sites=[]
 def add(label,address,expected,api=None):
  actual,walk=reader.read(cr3,address,4);assert actual==expected[:4] and len(actual)==4
  sites.append({'id':len(sites),'label':label,'linear':address,'expected_flat_CS_base':0,
   'prefix_bytes':actual.hex(),'prefix_DWORD':int.from_bytes(actual,'little'),'live_walk':walk,'API_id':api})
 for w in vwin['accepted']['workers']:add('VWIN32 '+hex(w['ordinal']),w['function'],bytes.fromhex(w['bytes']))
 compare=vwin['accepted']['workers'][1];raw=bytes.fromhex(compare['bytes']);assert raw[20:26]==bytes.fromhex('75048bc1891e')
 for label,off in [('redundant match MOV',22),('matched target store',24),('Client EAX store',26)]:add(label,compare['function']+off,raw[off:])
 for f,api in zip(kernel['functions'],[0,1,2,3,5]):add('public '+f['name'],f['entry'],bytes.fromhex(f['code']),api)
 for f in kernel['functions']:
  if 'slow_entry_bytes' in f:add('stock slow '+f['name'],kernel['image_base']+{'Increment':0x4326,'Decrement':0x434d,'CompareExchange':0x4389,'ExchangeAdd':0x43b6}[f['name']],bytes.fromhex(f['slow_entry_bytes']))
 f=kernel['functions'][3];add('native-entry CompareExchange',kernel['image_base']+0x4377,bytes.fromhex(f['native_entry_bytes']))
 assert len(sites)==16
 rpc('w9p reset')
 for t in sites:rpc(f"w9p watch {t['id']} {t['linear']} {t['prefix_DWORD']} 4294967295")
 rpc('w9p on');return sites
def key(b):return (b['id'],b['cs'],b['cs_base'],b['cr3'])
def delta(before,after):
 previous={key(b):b for b in before['buckets']};out=[]
 for b in after['buckets']:
  a=previous.get(key(b),{});r=b['retired_entries']-a.get('retired_entries',0);f=b['aborted_opcode_attempts']-a.get('aborted_opcode_attempts',0)
  assert r>=0 and f>=0,'counter reset or wrap not supported'
  if r or f:out.append({**b,'retired_entries':r,'aborted_opcode_attempts':f})
 return {'start_guest_ms':before['ms'],'end_guest_ms':after['ms'],'overflow_before':before['overflow'],
  'overflow_after':after['overflow'],'valid_no_capacity_loss':not(before['overflow'] or after['overflow']),
  'all_buckets_flat_CS':all(b['cs_base']==0 for b in out),'buckets':out,
  'counts_are_instruction_retirements_and_aborts_not_exclusive_cycles':True}
def compare_public_api(counts,rows,sites):
 mapping={t['API_id']:t['id'] for t in sites if t['API_id'] is not None}
 expected=collections.Counter()
 for r in rows:
  if r['id'] in mapping:expected[(mapping[r['id']],r['before'][0],r['before'][1],r['cr3'])]+=1
 actual=collections.Counter({key(b):b['retired_entries']+b['aborted_opcode_attempts'] for b in counts['buckets'] if b['id'] in mapping.values()})
 return {'public_API_entry_attempts_equal_instruction_attempts':actual==expected,
  'API_counts':[{'key':list(k),'count':v} for k,v in sorted(expected.items())],
  'instruction_counts':[{'key':list(k),'count':v} for k,v in sorted(actual.items())],
  'requires_uncensored_API_interval_and_no_instruction_fetch_debug_fault':True}
