"""Recompress whole selected folder chains while retaining original CFFILEs.

Unlike the retired added-member CAB scheme, file names, offsets, folder
indices, split-file markers, cabinet links and folder counts stay identical.
"""
from pathlib import Path
import json,struct,subprocess,sys,hashlib,os
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-media';D=O/'cabinets';D.mkdir(exist_ok=True)
sys.path.insert(0,str(R.parent/'386-cpu-identification-audit/iso-update'))
from microsoft_fdi import extract
sha=lambda b:hashlib.sha256(b).hexdigest()
inventory=json.loads((O/'original-cab-inventory.json').read_text());cabs={x['cab']:x for x in inventory}
members=json.loads((O/'target-members.json').read_text())
patches={Path(x['file']).name.lower():Path(x['patched_file'])for x in json.loads((R/'reports/se-runtime-complete-audit/runtime-patch-manifest.json').read_text())}
patches.update({'sysdm.cpl':R/'cpu-detection/patched/SYSDM.CPL','msxml.dll':R/'reports/se-msxml-load-error/runtime-patch/MSXML-386.DLL','msjava.dll':R/'reports/se-msxml-load-error/runtime-patch/MSJAVA-386.DLL'})
assert len(patches)==10 and all(p.is_file()for p in patches.values())
def node(row,e):
 i=e['folder']
 if i==0xfffd:i=0
 elif i==0xfffe:i=len(row['folders'])-1
 elif i==0xffff:
  assert len(row['folders'])==1;i=0
 return row['cab'],i
previous={};following={}
for row in inventory:
 if any(e['folder']in[0xfffe,0xffff]for e in row['entries']):
  nxt=row['links'][-2];other=cabs[nxt];assert any(e['folder']in[0xfffd,0xffff]for e in other['entries'])
  a=(row['cab'],len(row['folders'])-1);b=(nxt,0);following[a]=b;previous[b]=a
chains=[];seen=set()
for member in members:
 a=node(cabs[member['cab']],member)
 while a in previous:a=previous[a]
 if a in seen:continue
 chain=[a]
 while chain[-1]in following:chain.append(following[chain[-1]])
 assert not seen.intersection(chain);seen.update(chain);chains.append(chain)
newstreams={};chain_reports=[]
for number,chain in enumerate(chains):
 entries={};blocks=[]
 for name,i in chain:
  row=cabs[name];folder=row['folders'][i];blocks += [(name,i,b)for b in folder['blocks']]
  for e in row['entries']:
   if node(row,e)!=(name,i):continue
   key=(e['offset'],e['name'].lower())
   if key in entries:assert entries[key]['size']==e['size']
   else:entries[key]={**e,'cab':name}
 entries=sorted(entries.values(),key=lambda e:e['offset'])
 raw=bytearray();originals={};sources=O/('original-chain-'+str(number));sources.mkdir(exist_ok=True)
 for cabname in dict.fromkeys(e['cab']for e in entries):
  names=[e['name']for e in entries if e['cab']==cabname]
  result=extract(R/'original/WIN98'/cabname,sources,names)
  assert result['Microsoft_FDICopy_success'] and not result['callback_errors'],result
 for e in entries:
  assert e['offset']==len(raw),(chain,e,len(raw))
  original=(sources/e['name']).read_bytes();assert len(original)==e['size'];originals[e['name']]=sha(original)
  replacement=patches.get(e['name'].lower());payload=replacement.read_bytes()if replacement else original
  assert len(payload)==len(original)
  if replacement:
   if e['name'].lower()=='sysdm.cpl':expected=(R/'cpu-detection/original/sysdm.cpl').read_bytes()
   elif e['name'].lower()in['msxml.dll','msjava.dll']:
    expected=(R/'reports/se-msxml-load-error'/e['name'].upper()).read_bytes();assert original==expected
   else:
    item=next(x for x in json.loads((R/'reports/se-runtime-complete-audit/runtime-patch-manifest.json').read_text())if Path(x['file']).name.lower()==e['name'].lower());assert sha(original)==item['source_sha256'];expected=original
   assert original==expected
  raw.extend(payload)
 assert len(raw)==sum(b['uncompressed']for _,_,b in blocks),(chain,len(raw))
 rawpath=O/('chain-'+str(number)+'.bin');rawpath.write_bytes(raw);single=O/('chain-'+str(number)+'.cab')
 run=subprocess.run(['C:/Windows/System32/makecab.exe','/D','CompressionType=MSZIP',str(rawpath),str(single)],capture_output=True,text=True);assert run.returncode==0
 b=single.read_bytes();assert struct.unpack_from('<H',b,26)[0]==1
 off,count,typ=struct.unpack_from('<IHH',b,36);assert typ==1
 compressed=[]
 for j in range(count):
  ck,cd,cu=struct.unpack_from('<IHH',b,off);compressed.append((b[off+8:off+8+cd],cu));off+=8+cd
 assert [cu for _,cu in compressed]==[v['uncompressed']for _,_,v in blocks if v['uncompressed']],chain
 # Reproduce split CFDATA boundaries: zero cbUncomp fragments precede the
 # terminating fragment carrying the block's full cbUncomp. Checksum zero
 # means checksum omitted. Host FDI and original DOS EXTRACT verify output.
 at=0
 for payload,cu in compressed:
  group=[]
  while True:
   dest=blocks[at];group.append(dest);at+=1
   if dest[2]['uncompressed']:break
  assert group[-1][2]['uncompressed']==cu and len(payload)>=len(group)
  pos=0;total=sum(d[2]['compressed']for d in group)
  for k,(name,i,old)in enumerate(group):
   n=len(payload)-pos if k==len(group)-1 else max(1,min(len(payload)-pos-(len(group)-k-1),len(payload)*old['compressed']//total))
   fragment=payload[pos:pos+n];pos+=n
   newstreams.setdefault((name,i),bytearray()).extend(struct.pack('<IHH',0,n,old['uncompressed'])+fragment)
  assert pos==len(payload)
 assert at==len(blocks)
 chain_reports.append({'chain':[list(n)for n in chain],'members':[{**e,'original_sha256':originals[e['name']],'expected_sha256':sha(patches[e['name'].lower()].read_bytes())if e['name'].lower()in patches else originals[e['name']],'patched':e['name'].lower()in patches}for e in entries],'raw_bytes':len(raw),'CFDATA_uncompressed_boundaries_preserved':True,'CFDATA_fragment_count_preserved':True})
 print('Built chain',number,chain,'members',len(entries),'bytes',len(raw),flush=True)
reports=[]
for name in sorted({a for a,_ in newstreams}):
 row=cabs[name];b=(R/'original/WIN98'/name).read_bytes();first=min(f['blocks'][0]['offset']for f in row['folders']);new=bytearray(b[:first]);p=36
 for _ in range(len(row['links'])):p=b.index(0,p)+1
 for i,folder in enumerate(row['folders']):
  start=folder['blocks'][0]['offset'];last=folder['blocks'][-1];end=last['offset']+8+last['compressed']
  payload=newstreams.get((name,i),b[start:end]);typ=1 if(name,i)in newstreams else folder['type']
  struct.pack_into('<IHH',new,p+i*8,len(new),len(folder['blocks']),typ);new.extend(payload)
 struct.pack_into('<I',new,8,len(new));filesoff=struct.unpack_from('<I',b,16)[0]
 assert new[filesoff:first]==b[filesoff:first] and new[16:p]==b[16:p] and new[32:36]==b[32:36]
 dest=D/name
 if dest.exists():assert dest.read_bytes()==new,'Existing candidate differs; preserve it'
 else:dest.write_bytes(new)
 reports.append({'cab':name,'original_sha256':sha(b),'patched_sha256':sha(new),'patched_cab':str(dest),'bytes':len(new),'CFFILE_table_byte_identical':True,'folder_count_and_indices_identical':True,'cabinet_links_setID_and_index_identical':True,'modified_folders':[i for a,i in newstreams if a==name]})
chain=D/'validation-chain';chain.mkdir(exist_ok=True)
for p in (R/'original/WIN98').glob('*.CAB'):
 dest=chain/p.name
 if dest.exists():continue
 if(D/p.name).exists():dest.write_bytes((D/p.name).read_bytes())
 else:os.link(p,dest)
(O/'cabinet-build.json').write_text(json.dumps({'strategy':'Preserve original file tables and continuation boundaries; recompress only selected complete folder chains as MSZIP','cabinets':reports,'chains':chain_reports},indent=2))
print('Prepared',len(reports),'CAB replacements,',len(chains),'folder chains')
