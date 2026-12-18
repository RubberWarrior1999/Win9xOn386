"""Preserve the split LZX chain as sysdm.old and add complete patched members.

No original compressed data block is recompressed. Independent MSZIP folders
are placed between first and last folders to retain continuation semantics.
"""
from pathlib import Path
import json,struct,subprocess,hashlib,os,shutil
R=Path(__file__).resolve().parent;O=R/'cpu-detection';D=O/'cabinets';D.mkdir(exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def folders(b):
 flags=struct.unpack_from('<H',b,30)[0];assert flags&~3==0
 at=36
 for _ in range(2*bool(flags&1)+2*bool(flags&2)):at=b.index(0,at)+1
 return at
def entries(b):
 at=struct.unpack_from('<I',b,16)[0];out=[]
 for _ in range(struct.unpack_from('<H',b,28)[0]):
  values=struct.unpack_from('<II4H',b,at);end=b.index(0,at+16)
  out.append({'at':at,'fields':values,'name':b[at+16:end].decode('cp1252'),'end':end+1});at=end+1
 return out
def streams(b):
 p=folders(b);out=[]
 for n in range(struct.unpack_from('<H',b,26)[0]):
  off,count,typ=struct.unpack_from('<IHH',b,p+n*8);at=off
  for _ in range(count):_,cd,cu=struct.unpack_from('<IHH',b,at);at+=8+cd
  out.append({'offset':off,'count':count,'type':typ,'bytes':b[off:at]})
 return out
single=O/'SYSDM.single.CAB'
r=subprocess.run(['C:/Windows/System32/makecab.exe','/D','CompressionType=MSZIP',str(O/'patched/SYSDM.CPL'),str(single)],capture_output=True,text=True);assert r.returncode==0,(r.stdout,r.stderr)
one=streams(single.read_bytes())[0];assert one['type']==1
reports=[]
for name in ['WIN98_25.CAB','WIN98_26.CAB']:
 b=(R/'original/WIN98'/name).read_bytes();es=entries(b);original=streams(b);p=folders(b);nf=len(original);assert nf>=2
 selected=[e for e in es if e['name'].lower()=='sysdm.cpl'];assert len(selected)==1
 e=selected[0];size,off,idx,date,time,attr=e['fields'];assert idx in [0xfffd,0xfffe] and size==387072
 full=struct.pack('<II4H',size,0,1,date,time,attr)+b'sysdm.cpl\0';shift=8+len(full)
 insertion=p+8;new=bytearray(b[:insertion]+bytes(8)+b[insertion:]);fileend=es[-1]['end']+8
 new[fileend:fileend]=full
 for n,s in enumerate(original):
  i=n if n<1 else n+1;struct.pack_into('<I',new,p+i*8,s['offset']+shift)
 for row in es:
  at=row['at']+8;oldidx=row['fields'][2]
  if 1<=oldidx<0xfffd:struct.pack_into('<H',new,at+8,oldidx+1)
  if row is e:
   assert new[at+16:row['end']+7]==b'sysdm.cpl';new[at+16:row['end']+7]=b'sysdm.old'
 newoffset=len(new);new.extend(one['bytes']);struct.pack_into('<IHH',new,insertion,newoffset,one['count'],one['type'])
 struct.pack_into('<I',new,8,len(new));struct.pack_into('<I',new,16,struct.unpack_from('<I',b,16)[0]+8);struct.pack_into('<H',new,26,nf+1);struct.pack_into('<H',new,28,len(es)+1)
 after=streams(new)
 for n,s in enumerate(original):assert s['bytes']==after[n if n<1 else n+1]['bytes']
 newes=entries(new);assert len(newes)==len(es)+1
 for old,newrow in zip(es,newes):
  expected=list(old['fields']);expected[2]+=1 if 1<=expected[2]<0xfffd else 0
  assert tuple(expected)==newrow['fields'];assert newrow['name']==('sysdm.old' if old is e else old['name'])
 assert newes[-1]['name']=='sysdm.cpl' and newes[-1]['fields']==(size,0,1,date,time,attr)
 assert new[32:p]==b[32:p]
 target=D/name;target.write_bytes(new)
 reports.append({'iso_path':'/WIN98/'+name,'original_cab':str(R/'original/WIN98'/name),'patched_cab':str(target),'original_cab_sha256':sha(b),'patched_cab_sha256':sha(new),'member':'sysdm.cpl','patched_member_sha256':sha((O/'patched/SYSDM.CPL').read_bytes()),'original_bytes':len(b),'patched_bytes':len(new),'original_folders':nf,'new_folder':1,'original_CFData_unchanged':True,'neighbor_links_setID_index_unchanged':True,'split_original_retained_as':'sysdm.old','new_full_member_added':True,'other_member_metadata_and_streams_preserved':True})
 print(name,len(b),'->',len(new),'original CFDATA preserved')
(O/'cabinet-build.json').write_text(json.dumps(reports,indent=2))
# A local chain for native validation: hardlinks are never opened for writes.
chain=O/'validation-chain';chain.mkdir(exist_ok=True)
for p in (R/'original/WIN98').glob('*.CAB'):
 dest=chain/p.name
 if dest.exists():continue
 if p.name in ['WIN98_25.CAB','WIN98_26.CAB']:shutil.copyfile(D/p.name,dest)
 else:os.link(p,dest)
