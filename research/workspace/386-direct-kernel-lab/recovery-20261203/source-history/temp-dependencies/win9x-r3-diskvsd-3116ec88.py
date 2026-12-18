from pathlib import Path
import importlib.util,json,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r3/native'
ns={'__file__':str(P/'r2/source/win9x-build-pe-r2.py'),'__name__':'definitions'};exec(Path(ns['__file__']).read_text().split('for row in decisions:')[0],ns)
lab=ns['lab'];bp=ns['build_pe'];swap=ns['swap']
row=next(x for x in json.loads((P/'full-audit/instruction-candidates.json').read_text())if x['system']=='me'and x['name']=='diskvsd.vxd')
raw=Path(row['path']).read_bytes();h=struct.unpack_from('<I',raw,60)[0];u=lambda at:struct.unpack_from('<I',raw,h+at)[0]
N=u(0x14);ps=u(0x28);obj=lab.LEObject(raw,h,0);assert ps==4096 and u(0x34)==u(0x3c)==u(0x7c)==0
maps=[raw[h+u(0x48)+4*i:h+u(0x48)+4*i+4]for i in range(N)];physical=max(int.from_bytes(x[:3],'big')for x in maps)
index=obj.page-1+obj.npages;fpt=list(struct.unpack_from('<'+'I'*(N+1),raw,h+u(0x68)))
# Preserve all original fixup records and inspect their source locations.
fixups=set();source_types={0:1,2:2,3:4,5:2,6:6,7:4,8:4}
for pg in range(N):
 at=h+u(0x6c)+fpt[pg];end=h+u(0x6c)+fpt[pg+1]
 while at<end:
  st,fl=raw[at:at+2];at+=2
  if st&0x20:count=raw[at];at+=1;srcs=[]
  else:srcs=[struct.unpack_from('<h',raw,at)[0]];at+=2;count=0
  assert fl&3==0,('not an internal fixup',hex(fl))
  at+=2 if fl&0x40 else 1
  if st&15!=2:at+=4 if fl&0x10 else 2
  if fl&4:at+=4 if fl&0x20 else 2
  if count:srcs=list(struct.unpack_from('<'+'h'*count,raw,at));at+=count*2
  for src in srcs:
   pos=pg*ps+src-(obj.page-1)*ps
   fixups.update(range(pos,pos+source_types[st&15]))
 assert at==end

# Insert a logical page and matching empty fixup-page entry, append a physical
# page, and relocate absolute file-offset metadata (including VxD version info).
dataend=u(0x80)+(physical-1)*ps+(u(0x2c)or ps)
inserts=[(h+u(0x48)+index*4,(physical+1).to_bytes(3,'big')+b'\0'),
         (h+u(0x68)+index*4,struct.pack('<I',fpt[index])),
         (u(0x80),bytes((-8)%512)),
         (dataend,bytes((ps-(u(0x2c)or ps))%ps+ps))]
inserts.sort();b=bytearray();cursor=0
for at,blob in inserts:b.extend(raw[cursor:at]);b.extend(blob);cursor=at
b.extend(raw[cursor:])
def shifted(at):return at+sum(len(blob)for where,blob in inserts if where<=at)
for at in [0x40,0x48,0x4c,0x50,0x58,0x5c,0x60,0x68,0x6c,0x70,0x78,0x7c]:
 if u(at):struct.pack_into('<I',b,h+at,shifted(h+u(at))-h)
for at in [0x80,0x88,0x98,0xb8]:
 if u(at):struct.pack_into('<I',b,h+at,shifted(u(at)))
struct.pack_into('<I',b,h+0x14,N+1);struct.pack_into('<I',b,h+0x2c,ps)
struct.pack_into('<I',b,h+0x30,u(0x30)+4);struct.pack_into('<I',b,h+0x38,u(0x38)+4)
if u(0x84)>=index:struct.pack_into('<I',b,h+0x84,u(0x84)+1)
ot=h+struct.unpack_from('<I',b,h+0x40)[0]
for j in range(u(0x44)):
 rec=ot+24*j;size,base,flags,page,np,res=struct.unpack_from('<6I',b,rec)
 if j==0:struct.pack_into('<I',b,rec+16,np+1)
 elif page>index:struct.pack_into('<I',b,rec+12,page+1)
grown=bytes(b);newobj=lab.LEObject(grown,h,0)
def loaded(data,j):
 uu=lambda at:struct.unpack_from('<I',data,h+at)[0]
 ob=lab.LEObject(data,h,j);mp=data[h+uu(0x48):h+uu(0x48)+4*uu(0x14)]
 last=max(int.from_bytes(mp[k:k+3],'big')for k in range(0,len(mp),4));out=b''
 for k in range(ob.npages):
  entry=mp[(ob.page-1+k)*4:(ob.page+k)*4];pn=int.from_bytes(entry[:3],'big')
  if not pn or entry[3]==3:out+=bytes(ps);continue
  assert entry[3]==0
  start=uu(0x80)+(pn-1)*ps;count=(uu(0x2c)or ps)if pn==last else ps
  out+=data[start:start+count].ljust(ps,b'\0')
 return out[:ob.size].ljust(ob.size,b'\0')
for j in range(u(0x44)):
 assert loaded(grown,j)==loaded(raw,j)
nf=h+struct.unpack_from('<I',b,h+0x6c)[0]
assert b[nf:nf+fpt[-1]]==raw[h+u(0x6c):h+u(0x6c)+fpt[-1]]
for at,length in [(0x88,u(0x8c)),(0xb8,u(0xbc))]:
 if u(at)and length:assert b[struct.unpack_from('<I',b,h+at)[0]:struct.unpack_from('<I',b,h+at)[0]+length]==raw[u(at):u(at)+length]
capacity=obj.npages*ps;where=capacity;records=[]
buf=obj.read(0,obj.size)
for start,src in [(0x28e,0x294),(0x296,0x29e),(0x6b8,0x6be),(0x6c0,0x6c6)]:
 # Last site is located from the inventory, avoiding an assumed offset.
 if src==0x6c6:
  src=next(int(s['address'],0)for s in row['sites']if s['instruction'].startswith('bswap')and int(s['address'],0)>0x6be)
  start=src-6
 block=buf[start:src+2];ins=list(lab.MD.disasm(block,start))
 assert ins[-1].address==src and ins[-1].mnemonic=='bswap'and sum(i.size for i in ins)==len(block)
 assert not any(start<=f<src+2 for f in fixups),('fixup in stolen span',hex(start))
 native=where+128;nc,rel=bp.relocate(ins,native,src+2,set());assert not rel;fallback=native+len(nc);fc=b''
 for i in ins:fc+=lab.asm(swap(i.op_str),fallback+len(fc))if i.mnemonic=='bswap'else bytes(i.bytes)
 fc+=lab.jump(fallback+len(fc),src+2);gc=bp.guard(where,native,fallback);blob=gc.ljust(128,b'\x90')+nc+fc
 assert where+len(blob)<newobj.npages*ps
 newobj.write(b,where,blob);newobj.write(b,start,lab.jump(start,where).ljust(len(block),b'\x90'))
 records.append({'entry_rva':start,'guard_rva':where,'native_rva':native,'fallback_rva':fallback,'resume_rva':src+2,'original_span':block.hex(),'guard_hex':gc.hex(),'native_hex':nc.hex(),'fallback_hex':fc.hex(),'BSWAPs':1})
 where=(where+len(blob)+3)&~3
struct.pack_into('<I',b,ot,where);dest=O/'me/diskvsd.vxd';dest.parent.mkdir(exist_ok=True);dest.write_bytes(b)
reports=json.loads((O/'build.json').read_text());reports=[r for r in reports if r['file'].lower()!='diskvsd.vxd']
reports.append({'system':'me','file':'diskvsd.vxd','format':'LE','source':row['path'],'original_sha256':row['sha256'],'output':str(dest),'output_sha256':lab.sha(b),
 'segments':[{'object':1,'original_size':obj.size,'new_size':where,'sites':records}],
 'original_object_bytes_verified_before_patching':True,'original_fixup_records_exact':True,'version_and_nonresident_names_preserved':True,'one_logical_and_physical_page_added':True})
(O/'build.json').write_text(json.dumps(reports,indent=2));print(json.dumps({'output':str(dest),'BSWAPs':4,'bytes':len(b)}),flush=True)
