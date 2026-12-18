"""Independent replay of Me R3 host counters and application journal. No RAW access."""
from pathlib import Path
from collections import Counter
import zlib,struct,json,hashlib
D=Path(__file__).resolve().parent;E=D.parent;S=E/'system-session-20261210-185350';C=E/'windows/me-system-12b'
J=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
build=J(S/'guest-system-r3/build.json');uid=build['UID'];target=build['symbols']['_counter']
def unpack(name):
 isapi=name.startswith('API')
 cert=J(C/(name+('-certificate' if isapi else '')+'.json'));assert cert['UID']==uid
 packed=(C/(name+('.json' if isapi else '')+'.zlib')).read_bytes()
 assert sha(packed)==cert['compressed_SHA256']
 raw=zlib.decompress(packed)
 assert sha(raw)==cert[('raw_' if isapi else '')+'SHA256']
 if isapi:
  a=json.loads(raw);assert a['UID']==uid and len(a['records'])==cert['records'] and a['metadata']['dropped']==0
  return a
 assert len(raw)==32768 and raw[16:32].hex()==uid
 magic,v,n,err=struct.unpack_from('<4I',raw)
 assert (magic,v,n,err)==(0x10e512ab,1,cert['used_records'],cert['errors'])
 return [struct.unpack_from('<8I',raw,256+i*32) for i in range(n)]
j=unpack('journal-before-reboot');j2=unpack('journal-second-boot')
api=unpack('API-first-boot');fin=unpack('API-final')
assert [(q['id'],q['index'],q['entry_event']) for q in api['records']]==[(q['id'],q['index'],q['entry_event']) for q in fin['records'][:len(api['records'])]]
assert [(r[1],r[3]) for r in j if r[0]==2]==[(p,int(p>=6)) for p in range(1,14)]
assert any(r[:2]==(100,1) for r in j2)
assert J(C/'results.json')['native_shutdown_verified']
for name in ('first-boot','after-native-reboot'):
 a=J(C/('initializer-'+name+'.json'));assert a['UID']==uid and a['observation']['accepted'][0]['observation']['return_EAX']==4
for name in ('first-boot','before-native-reboot','after-native-reboot'):
 a=J(C/('VWIN32-'+name+'-indirect.json'));assert a['UID']==uid and a['snapshot']['initial_switch_table_unchanged_at_snapshot']
r=lambda id:next(x for x in j if x[0]==id)
assert r(20)[:4]==(20,320,0,target) and r(22)==(22,256,0,0,0,0,0,0)
assert r(80)[1:6]==(1,0,0xffffffff,80,1) and r(80)[7]==1 and r(81)[1:4]==(0xbff64389,2,1) and r(81)[1]==r(81)[5]
assert r(61)[1:4]==(64,0,1)
apps=[]
for i,name in enumerate(['Notepad','Calc','MSPaint']):
 p,q=[row for row in j if row[0] in (50,51) and row[1]==i]
 assert p[2]==1
 apps.append(dict(name=name,pid=p[4],tid=p[5],wait=q[2],exit_sample=q[3],matched_windows=q[4]))
assert [a['wait'] for a in apps]==[0,0,258] and apps[2]['exit_sample']==259
parent=J(C/'runtime-binding.json')['parent']['accepted'];fs=parent['FS_self_pointer']
intervals={i['phase']:i for i in api['intervals']}
def records(p):
 a=intervals[p];return [x for x in api['records'] if a['first_entry_index']<=x['index']<a['next_entry_index']]
pub={0:'Increment',1:'Decrement',2:'Exchange',3:'CompareExchange',5:'ExchangeAdd'}
ss=[q for q in records(2) if q['fs_base']==fs and q['cr3']==parent['CR3'] and q['id'] in pub]
vals=[0,1,0xffffffff,0x7fffffff,0x80000000,0x12345678,0xffff0000,0xff];a=0
for x in vals:
 for t,d in enumerate(vals):
  for k,ret,args in ((0,x+1,[]),(1,x-1,[]),(2,x,[d]),(3,x,[d,x if t%2 else (~x&0xffffffff)]),(5,x,[d])):
   q=ss[a];a+=1
   assert q['id']==k and q['args'][:len(args)+1]==[target]+args and q['returned'] and q['retval']==ret&0xffffffff,(a,k)
assert len(ss)==a==320
ww=[r for r in records(3) if r['id']==5 and r['args'][:2]==[target,1] and r['cr3']==parent['CR3']]
def check_history(w):
 assert len(w)==256 and sorted(q['retval'] for q in w)==list(range(256))
 threads=Counter(q['fs_base'] for q in w)
 assert sorted(threads.values())==[128,128] and fs not in threads
 assert len(set(q['retpc'] for q in w))==1
 for q in w:assert q['returned'] and q['entry_event']<q['return_event'] and not q['unreadable']
 lin=sorted(w,key=lambda q:q['retval']);last=-1
 for q in lin:
  last=max(last,q['entry_event']);assert last<=q['return_event'],'return order impossible'
 overlap=sum(q['entry_event']<p['return_event'] and p['entry_event']<q['return_event'] for i,q in enumerate(w) for p in w[:i])
 switches=sum(a['fs_base']!=b['fs_base'] for a,b in zip(lin,lin[1:]))
 return dict(threads=dict(threads),cross_call_overlaps=overlap,thread_changes_in_return_value_order=switches,linearizable_history=True)
history=check_history(ww)
negatives=[]
for key,idx,val in [('retval',0,ww[1]['retval']),('returned',2,0),('entry_event',3,ww[3]['return_event']),('fs_base',5,fs),('unreadable',9,1)]:
 mutated=[dict(r) for r in ww];mutated[idx][key]=val
 try:check_history(mutated)
 except AssertionError:negatives.append(key)
 else:raise ValueError(key)
mutated=sorted((dict(q) for q in ww),key=lambda r:r['retval'])
mutated[0]['retval'],mutated[-1]['retval']=255,0
try:check_history(mutated)
except AssertionError:negatives.append('unique but reversed non-overlapping returns')
else:raise ValueError('bad order accepted')
sites=J(C/'instruction-counter-binding.json')['sites'];tot=Counter();ab=Counter();per=[]
for p in range(2,14):
 cnt=J(C/f'instruction-counts-phase{p}.json')['counts'];assert cnt['valid_no_capacity_loss'] and cnt['all_buckets_flat_CS']
 retired=Counter();failed=Counter();rc=Counter(q['id'] for q in records(p))
 for row in cnt['buckets']:
  retired[row['id']]+=row['retired_entries'];failed[row['id']]+=row['aborted_opcode_attempts']
 for site in sites:
  if site['API_id'] is not None:assert rc[site['API_id']]==retired[site['id']]+failed[site['id']],(p,site)
 assert retired[3]==retired[4]<=retired[1]
 per.append(dict(phase=p,calls={pub[i]:rc[i] for i in pub},matched=retired[3],mismatched=retired[1]-retired[3],aborts=dict(failed)))
 tot.update(retired);ab.update(failed)
out=dict(uid=uid,records=len(api['records']),final_records=len(fin['records']),native_shutdown=True,reboot=True,init_eax=[4,4],VWIN32_switch_snapshots=3,serial_calls_verified=a,workers=history,negative_controls_rejected=negatives,apps=apps,RO_diagnostic=[r(80),r(81)],first_boot_errors=1,phases=per,counts={s['label']:[tot[s['id']],ab[s['id']]] for s in sites},counter_format='retired, aborted',status='Partial. Return order consistency for this trace only. PID re-use between app lifetimes is possible. No global atomicity or Windows performance claim.')
(D/'me-r3-recheck.json').open('x').write(json.dumps(out,indent=2))
print(history,negatives,out['counts'])
