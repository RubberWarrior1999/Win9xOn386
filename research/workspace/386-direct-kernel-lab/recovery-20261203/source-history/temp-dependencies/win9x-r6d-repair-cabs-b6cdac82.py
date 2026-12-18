from pathlib import Path
import json,struct,os,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media-d';definitions={};builder=(O/'build_cabinets.py').read_text();exec(builder.split('manifest=json.loads')[0],definitions);parse=definitions['parse'];extract=definitions['extract'];node=definitions['node'];sha=definitions['sha'];attempts=[]
def verify(chain,folder,base):
 errors=[]
 for name,idx in chain['chain']:
  row=parse(base/name);names=[e['name']for e in row['entries']if node(row,e)==(name,idx)]
  result=extract(base/name,folder,names)
  if not result['Microsoft_FDICopy_success']or result['callback_errors']:errors.append({'cab':name,'ERF':result['ERF'],'callback_errors':result['callback_errors']})
 for member in chain['members']:
  path=folder/member['name']
  if not path.exists()or sha(path.read_bytes())!=member['expected_sha256']:errors.append({'member':member['name'],'reason':'missing or incorrect extracted bytes'})
 return errors
def repair(system):
 root=O/'baseline-main'/system;work=O/'cabs'/system;cache=json.loads((work/'build.json').read_text());validation=work/'validation'
 for index,chain in enumerate(cache['chains']):
  probe=work/('current-check-'+str(index));probe.mkdir(exist_ok=True)
  if not verify(chain,probe,validation):continue
  assert len(chain['chain'])==2,'Only two-cabinet frame-cut repair is implemented'
  single=parse(work/f'single-{index}.cab');at=single['folders'][0]['offset'];blocks=[]
  for block in single['folders'][0]['blocks']:
   cd=block['compressed'];blocks.append((single['data'][at+8:at+8+cd],block['uncompressed']));at+=8+cd
  first,fi=chain['chain'][0];original=parse(root/first);prefix=sum(v['uncompressed']for v in original['folders'][fi]['blocks']);members=[]
  for name,idx in chain['chain']:
   row=parse(root/name)
   for e in row['entries']:
    if node(row,e)==(name,idx)and not any(a['offset']==e['offset']and a['name'].lower()==e['name'].lower()for a in members):members.append(e)
  change={m['name'].lower():m['output_size']-m['original_size']for m in chain['members']};base=(prefix+sum(change[e['name'].lower()]for e in members if e['offset']+e['size']<=prefix))//32768;passed=False
  for cut in dict.fromkeys([base,base-1,base+1,base-2,base+2,base-3,base+3,base-4,base+4]):
   if not 0<=cut<len(blocks):continue
   case=work/f'cut-probe-{index}-{cut}';suffix=1
   while case.exists():case=work/f'cut-probe-{index}-{cut}-retry{suffix}';suffix+=1
   cabdir=case/'cabs';cabdir.mkdir(parents=True);target=case/'files'
   for f in validation.glob('*.CAB'):os.link(f,cabdir/f.name)
   streams=[[],[]]
   for n,(payload,cu)in enumerate(blocks):
    if n<cut:streams[0].append(struct.pack('<IHH',0,len(payload),cu)+payload)
    elif n>cut:streams[1].append(struct.pack('<IHH',0,len(payload),cu)+payload)
    else:
     split=len(payload)//2;assert split;streams[0].append(struct.pack('<IHH',0,split,0)+payload[:split]);streams[1].append(struct.pack('<IHH',0,len(payload)-split,cu)+payload[split:])
   for owner,(name,idx)in enumerate(chain['chain']):
    row=parse(work/name);raw=row['data'];out=bytearray(raw[:min(f['offset']for f in row['folders'])])
    for i,folder in enumerate(row['folders']):
     data=b''.join(streams[owner])if i==idx else folder['stream'];count=len(streams[owner])if i==idx else len(folder['blocks']);typ=1 if i==idx else folder['type'];struct.pack_into('<IHH',out,row['folder_table']+i*8,len(out),count,typ);out.extend(data)
    struct.pack_into('<I',out,8,len(out));dest=cabdir/name;assert dest.parent.resolve()==cabdir.resolve();dest.unlink();dest.write_bytes(out)
   errors=verify(chain,target,cabdir);attempts.append({'system':system,'chain':index,'cut_frame':cut,'case':str(case),'errors':errors});(O/'cut-repair-attempts.json').write_text(json.dumps(attempts,indent=2));print(system,'chain',index,'cut',cut,'errors',len(errors),flush=True)
   if errors:continue
   for name,idx in chain['chain']:
    payload=(cabdir/name).read_bytes();(work/name).write_bytes(payload);dest=validation/name;assert dest.parent.resolve()==validation.resolve();dest.unlink();dest.write_bytes(payload)
    for r in cache['builds']:
     if r['cab']==name:r['output_sha256']=sha(payload)
   chain['corrected_cut_frame']=cut;(work/'build.json').write_text(json.dumps(cache,indent=2));passed=True;break
  assert passed,(system,index,'No nearby cut passed full member extraction')
for attempt in range(4):
 ns={'__name__':'R6d_CAB_build_retry'}
 try:exec(compile(builder,'R6d-verified-chain-build','exec'),ns)
 except Exception as exc:
  system=ns.get('system');assert system in ['98fe','98se','me']and(O/'cabs'/system/'build.json').exists(),exc;repair(system)
 else:break
else:raise RuntimeError('CAB build did not complete')
print('R6d CAB chain reconstruction verified',flush=True)
