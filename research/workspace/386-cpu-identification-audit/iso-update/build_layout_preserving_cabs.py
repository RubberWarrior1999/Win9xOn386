"""Recompress only the complete, non-spanning target folder in-place.

Preserve CFFILE table verbatim: names, sizes, offsets, folder indices and DOS
metadata. Preserve folder count and cabinet links. Other streams are exact.
"""
from pathlib import Path
import json,struct,hashlib,subprocess
O=Path(__file__).resolve().parent;D=O/'layout-preserving-v2';D.mkdir(exist_ok=True)
rows=json.loads((O/'cab-targets.json').read_text());built=json.loads((O/'cabinet-build.json').read_text());reports=[]
def folder_start(b):
 flags=struct.unpack_from('<H',b,30)[0];assert flags&~3==0;p=36
 for _ in range(2*bool(flags&1)+2*bool(flags&2)):p=b.index(0,p)+1
 return p
def streams(b):
 p=folder_start(b);out=[]
 for i in range(struct.unpack_from('<H',b,26)[0]):
  off,count,typ=struct.unpack_from('<IHH',b,p+i*8);at=off
  for _ in range(count):_,n,_=struct.unpack_from('<IHH',b,at);at+=8+n
  out.append({'offset':off,'count':count,'type':typ,'data':b[off:at]})
 return out
for r in built:
 row=next(x for x in rows if x['system']==r['system'] and x['iso_path']==r['iso_path']);target=next(x for x in row['entries'] if x['name']==r['member']);idx=target['folder']
 b=Path(r['original_cab']).read_bytes();oldstreams=streams(b)
 assert not (idx==0 and any(e['folder'] in (0xfffd,0xffff) for e in row['entries'])),'Target continues from previous cabinet.'
 assert not (idx==len(oldstreams)-1 and any(e['folder'] in (0xfffe,0xffff) for e in row['entries'])),'Target continues into next cabinet.'
 entries=sorted((x for x in row['entries'] if x['folder']==idx),key=lambda x:x['offset']);raw=bytearray();original_dir=Path(r['original_cab']).parent/Path(r['iso_path']).stem
 for e in entries:
  assert e['offset']==len(raw)
  payload=Path(r['patched_member_source']).read_bytes() if e['name']==r['member'] else (original_dir/e['name']).read_bytes();assert len(payload)==e['size'];raw.extend(payload)
 prefix=r['system']+'-'+Path(r['iso_path']).stem;rawfile=D/(prefix+'.folder.bin');rawfile.write_bytes(raw);single=D/(prefix+'.single.cab')
 run=subprocess.run(['C:/Windows/System32/makecab.exe','/D','CompressionType=MSZIP',str(rawfile),str(single)],capture_output=True,text=True);assert run.returncode==0,(run.stdout,run.stderr)
 one=streams(single.read_bytes());assert len(one)==1 and one[0]['type']==1
 first=min(s['offset'] for s in oldstreams);new=bytearray(b[:first]);p=folder_start(b)
 for i,s in enumerate(oldstreams):
  chosen=one[0] if i==idx else s;struct.pack_into('<IHH',new,p+i*8,len(new),chosen['count'],chosen['type']);new.extend(chosen['data'])
 struct.pack_into('<I',new,8,len(new))
 after=streams(new);filesoff=struct.unpack_from('<I',b,16)[0]
 assert new[filesoff:first]==b[filesoff:first]
 assert new[16:p]==b[16:p] and new[32:36]==b[32:36]
 for i,s in enumerate(oldstreams):
  if i!=idx:assert after[i]['data']==s['data'] and after[i]['type']==s['type'] and after[i]['count']==s['count']
 dest=D/(prefix+'.CAB')
 if dest.exists():assert dest.read_bytes()==new,'Preserve different existing output.'
 else:dest.write_bytes(new)
 reports.append({**r,'revision':2,'patched_cab':str(dest),'patched_cab_sha256':hashlib.sha256(new).hexdigest(),'patched_cab_bytes':len(new),'original_folders':len(oldstreams),'new_folders':0,'recompressed_folder_index':idx,'target_folder_members':len(entries),'target_folder_uncompressed_bytes':len(raw),'CFFILE_table_byte_identical':True,'folder_count_unchanged':True,'all_other_CFData_streams_byte_identical':True,'setID_index_links_unchanged':True,'member_binary_patch_unchanged':True})
 print(prefix,'folder',idx,'files',len(entries),'CAB bytes',len(new),flush=True)
(D/'cabinet-build-v2.json').write_text(json.dumps(reports,indent=2))
