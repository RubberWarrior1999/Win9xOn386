"""Add one independent MSZIP folder while retaining every original CFDATA stream.

Insert between first/last folders so cabinet-chain continuation remains valid.
The selected CFFILE points to the new folder; all other streams are untouched.
"""
from pathlib import Path
import struct,json,subprocess,hashlib,shutil
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1];AUDIT=OUT.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=json.loads((OUT/'cab-targets.json').read_text());reports=[]
targets={('98fe','sysdm.cpl'):AUDIT/'98fe/automatic-family-patch/SYSDM-automatic-family.CPL',('me','sysdm.cpl'):AUDIT/'me/post-ac-diagnostics/SYSDM-legacy-family.CPL',('me','vmm32.vxd'):OUT/'me/VMM32-ac-media.VXD'}
def folder_table(b):
 flags=struct.unpack_from('<H',b,30)[0];assert flags&~3==0
 at=36
 for _ in range(2*bool(flags&1)+2*bool(flags&2)):at=b.index(0,at)+1
 return at
def streams(b):
 p=folder_table(b);nf=struct.unpack_from('<H',b,26)[0];result=[]
 for n in range(nf):
  off,count,typ=struct.unpack_from('<IHH',b,p+8*n);at=off
  for _ in range(count):_,cd,cu=struct.unpack_from('<IHH',b,at);at+=8+cd
  result.append({'offset':off,'count':count,'type':typ,'bytes':b[off:at]})
 return result
for row in rows:
 item=next((e for e in row['targets'] if (row['system'],e['name'].lower()) in targets),None)
 if item is None:continue
 src=OUT/row['system']/Path(row['iso_path']).name;b=src.read_bytes();target=targets[row['system'],item['name'].lower()];newfile=target.read_bytes()
 extracted=OUT/row['system']/Path(row['iso_path']).stem/item['name'];oldfile=extracted.read_bytes();assert len(newfile)==len(oldfile)==item['size']
 changed=sum(x!=y for x,y in zip(oldfile,newfile));assert changed==(4 if row['system']=='98fe' else 2 if item['name'].lower()=='sysdm.cpl' else 44)
 standalone=OUT/row['system']/(item['name']+'.single.CAB')
 result=subprocess.run([str(Path('C:/Windows/System32/makecab.exe')),'/D','CompressionType=MSZIP',str(target),str(standalone)],capture_output=True,text=True)
 assert result.returncode==0,(result.stdout,result.stderr)
 single=standalone.read_bytes();assert struct.unpack_from('<HHH',single,26)==(1,1,0)
 one=streams(single)[0];assert one['type']==1
 p=folder_table(b);nf=struct.unpack_from('<H',b,26)[0];assert nf>=2
 original_streams=streams(b);insert=p+8;new=bytearray(b[:insert]+bytes(8)+b[insert:])
 for n,s in enumerate(original_streams):
  idx=n if n<1 else n+1
  struct.pack_into('<I',new,p+idx*8,s['offset']+8)
 new_offset=len(new);new.extend(one['bytes']);struct.pack_into('<IHH',new,insert,new_offset,one['count'],1)
 struct.pack_into('<I',new,8,len(new));struct.pack_into('<H',new,26,nf+1)
 oldfiles=struct.unpack_from('<I',b,16)[0];struct.pack_into('<I',new,16,oldfiles+8)
 at=oldfiles+8;seen=[]
 for e in row['entries']:
  size,off,idx,date,time,attr=struct.unpack_from('<II4H',new,at)
  end=new.index(0,at+16);name=new[at+16:end].decode('cp1252');assert name==e['name']
  if name.lower()==item['name'].lower():struct.pack_into('<IH',new,at+4,0,1);seen.append(name)
  elif idx<0xfffd and idx>=1:struct.pack_into('<H',new,at+8,idx+1)
  at=end+1
 assert seen==[item['name']]
 final_streams=streams(new)
 for n,s in enumerate(original_streams):assert final_streams[n if n<1 else n+1]['bytes']==s['bytes']
 assert new[32:36]==b[32:36] and new[36:p]==b[36:p]
 # Verify every CFFILE keeps its resolved old stream, offset, size and metadata.
 at=oldfiles+8
 for e in row['entries']:
  fields=struct.unpack_from('<II4H',new,at);end=new.index(0,at+16)
  expected_idx=1 if e['name']==item['name'] else e['folder']+(1 if 1<=e['folder']<0xfffd else 0)
  assert fields==(e['size'],0 if e['name']==item['name'] else e['offset'],expected_idx,e['date'],e['time'],e['attrs'])
  at=end+1
 dest=src.with_name(src.stem+'-automatic.CAB');dest.write_bytes(new)
 reports.append({'system':row['system'],'iso_path':row['iso_path'],'original_cab':str(src),'patched_cab':str(dest),'original_cab_sha256':sha(b),'patched_cab_sha256':sha(new),'original_cab_bytes':len(b),'patched_cab_bytes':len(new),'member':item['name'],'member_bytes':len(newfile),'original_member_sha256':sha(oldfile),'patched_member_sha256':sha(newfile),'member_changed_bytes':changed,'patched_member_source':str(target),'original_CFData_streams_retained_byte_for_byte':True,'other_file_resolved_stream_offsets_and_metadata_preserved':True,'cabinet_set_id_index_and_neighbor_links_preserved':True,'original_folders':nf,'new_folder':1,'compression':'MSZIP (Microsoft makecab.exe)','original_member_kept_as_unreferenced_bytes_in_original_stream':True})
 print(row['iso_path'],item['name'],'changed member bytes',changed,'CAB',len(b),'->',len(new))
(OUT/'cabinet-build.json').write_text(json.dumps(reports,indent=2))
