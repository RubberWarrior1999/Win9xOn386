from pathlib import Path
import json,struct,sys
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r3'
ns={'__file__':str(O/'build_cabinets.py'),'__name__':'cab_definitions'}
exec((O/'build_cabinets.py').read_text().split('manifest=json.loads')[0],ns)
parse=ns['parse'];extract=ns['extract'];sha=ns['sha']
system='98fe';folder=O/'cabs'/system;j=json.loads((folder/'build.json').read_text());index=3;chain=j['chains'][index]['chain'];one=parse(folder/f'single-{index}.cab');raw=one['data'];pos=one['folders'][0]['offset'];blocks=[]
for block in one['folders'][0]['blocks']:
 blocks.append((raw[pos+8:pos+8+block['compressed']],block['uncompressed']));pos+=8+block['compressed']
assert len(chain)==2
for cut in [45,44,46,47]:
 streams=[[],[]]
 for n,(payload,cu)in enumerate(blocks):
  if n<cut:streams[0].append(struct.pack('<IHH',0,len(payload),cu)+payload)
  elif n>cut:streams[1].append(struct.pack('<IHH',0,len(payload),cu)+payload)
  else:
   at=len(payload)//2;streams[0].append(struct.pack('<IHH',0,at,0)+payload[:at]);streams[1].append(struct.pack('<IHH',0,len(payload)-at,cu)+payload[at:])
 for owner,(name,fi)in enumerate(chain):
  p=folder/name;row=parse(p);b=row['data'];out=bytearray(b[:min(x['offset']for x in row['folders'])])
  for k,f in enumerate(row['folders']):
   data=b''.join(streams[owner])if k==fi else f['stream'];num=len(streams[owner])if k==fi else len(f['blocks']);typ=1 if k==fi else f['type']
   struct.pack_into('<IHH',out,row['folder_table']+8*k,len(out),num,typ);out.extend(data)
  struct.pack_into('<I',out,8,len(out));p.write_bytes(out)
  dest=folder/'validation'/name;assert dest.parent.resolve()==(folder/'validation').resolve();dest.unlink(missing_ok=True);dest.write_bytes(out)
 target=folder/f'cut-test-{cut}';target.mkdir(exist_ok=True);ok=True
 for name,fi in chain:
  row=parse(folder/'validation'/name);names=[e['name']for e in row['entries']if ns['node'](row,e)==(name,fi)]
  res=extract(folder/'validation'/name,target,names)
  if not res['Microsoft_FDICopy_success']or res['callback_errors']:
   print('cut',cut,'failed',name,res['ERF'],res['callback_errors'][:2],flush=True);ok=False;break
 if ok:
  for m in j['chains'][index]['members']:
   if sha((target/m['name']).read_bytes())!=m['expected_sha256']:ok=False;break
 if ok:
  for build in j['builds']:
   if build['cab']in {x[0]for x in chain}:build['output_sha256']=sha((folder/build['cab']).read_bytes())
  j['chains'][index]['corrected_cut_frame']=cut;(folder/'build.json').write_text(json.dumps(j,indent=2));print('Verified repaired chain with cut',cut,flush=True);break
else:raise SystemExit('No cut verified')
