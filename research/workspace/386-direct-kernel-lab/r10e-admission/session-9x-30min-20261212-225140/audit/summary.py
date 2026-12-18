from core import *
from boot import family
def report():
 records=[]
 for s in ['98fe','98se','me']:
  data=[json.loads(p.read_bytes()) for p in sorted(A.glob(s+'-*-roots.json'))]
  assert len(data)==15
  q=collections.Counter();raw=collections.Counter();items=[];executable16=0;stops=collections.Counter();hit16=0;roots16=[]
  for r in data:
   t=next(t for t in idx if t['system']==s and t['name']==r['module']);prior,_=inputs(t)
   assert prior['source_sha256']==r['sha256']
   assert not r['missed_prior'] and not r['new_vs_DDB']
   for o in prior['objects']:
    if (o['flags']&0x2004)==4:executable16+=1
   if 'LE-EIP' in r['root_groups'] and r['module']!='VMM':
    rawbin=Path(r['source']).read_bytes();h=struct.unpack_from('<I',rawbin,60)[0]
    obj,eip=struct.unpack_from('<II',rawbin,h+0x18);flags=prior['objects'][obj-1]['flags'];assert (flags&0x2004)==4
    roots16.append([r['module'],obj,hex(eip),r['root_groups']['LE-EIP']['nodes']])
   for i in r['matches']:
    mode=i['mode']
    assert not i['overlaps'] and not i['relocations']
    b=bytes.fromhex(i['bytes'])
    d=next(md[mode].disasm(b,int(i['site'].split(':')[1],16)));assert render(d)==i['asm'] and d.size==len(b) and family(d.mnemonic,d.op_str)==i['op']
    if mode==16:hit16+=1
    assert set(i['roots'])-{'USE16-hypothesis'}
    q[i['op']]+=1;items.append([r['module'],i['site'],i['bytes'],i['asm'],mode,list(i['roots'])])
   for group in r['root_groups'].values():stops.update(group['stops'])
   raw.update(r['raw_counts'])
  vmm=next(r for r in data if r['module']=='VMM')
  records.append(dict(system=s,verified_LE=len(data),nodes_incl_hypotheses=sum(r['unique_nodes'] for r in data),VMM_LE_only_nodes=vmm['boot_exclusive'],VMM_LE_graph=vmm['root_groups']['LE-EIP'],LE16_entries=roots16,USE16_executable_objects=executable16,USE16_matches=hit16,raw5=dict(raw),rooted_classes=dict(q),total=len(items),items=items,stops_including_duplicates=dict(stops)))
 save('summary.json',records)
 for a in records:print(a['system'],a['USE16_executable_objects'],a['LE16_entries'],a['total'],a['raw5'])
if __name__=='__main__':report()

