"""Bounded read-only W4/DS extraction. Never repack or change a guest image.

Format/token definitions adapted from J. Hensl, patcher9x (MIT).
See references/patcher9x/LICENSE and source-manifest.json for attribution.
"""
from common import *
from resources import require
import sys,struct
sys.path.insert(0,str(B/'source'));from vm_support import fat_class
require('bounded-VMM32-decompression',5_000_000)
f=fat_class()(D/'windows/fe-A3/disk.img')
try:raw=f.read('WINDOWS/SYSTEM/VMM32.VXD');assert raw
finally:f.close()
u16=lambda b,o:struct.unpack_from('<H',b,o)[0]
u32=lambda b,o:struct.unpack_from('<I',b,o)[0]
h=u32(raw,60);assert raw[h:h+2]==b'W4' and raw[h+8:h+10]==b'DS'
width,count=u16(raw,h+4),u16(raw,h+6);assert width==8192 and count<4096
offsets=list(struct.unpack_from('<'+'I'*count,raw,h+16))+[len(raw)]
assert h+16+4*count<=offsets[0] and all(a<b<=len(raw) for a,b in zip(offsets,offsets[1:]))
def decode(data,limit):
 bits=int.from_bytes(data,'little');pos=0;out=bytearray();tokens=0
 def get(n):
  nonlocal pos
  assert pos+n<=len(data)*8,('truncated',pos,n,len(data))
  v=(bits>>pos)&((1<<n)-1);pos+=n;return v
 while len(out)<limit:
  tokens+=1;assert tokens<limit*4
  t=get(2)
  if t in (1,2):out.append(get(7)|(128 if t==1 else 0));continue
  if t==0:
   distance=get(6)
   if not distance:return bytes(out),pos,tokens
  elif get(1)==0:distance=get(8)+64
  else:
   distance=get(12)+320
   if distance==4415:continue
  zeroes=0
  while get(1)==0:
   zeroes+=1;assert zeroes<9,'invalid count'
  length=(1<<zeroes)+get(zeroes)+1
  assert distance<=len(out) and len(out)+length<=limit,('invalid copy',distance,length,len(out))
  for _ in range(length):out.append(out[-distance])
 return bytes(out),pos,tokens
chunks=[];body=bytearray()
for i,(a,b) in enumerate(zip(offsets,offsets[1:])):
 data=raw[a:b]
 if b-a==width:out=data;used=8*width;tokens=0
 else:out,used,tokens=decode(data,width)
 assert out and (len(out)==width or i==count-1),(i,len(out))
 chunks.append({'index':i,'compressed_offset':a,'compressed_bytes':b-a,'output_bytes':len(out),'consumed_bits':used,'tokens':tokens,'sha256':hashlib.sha256(out).hexdigest()});body.extend(out)
w3=raw[:h]+body;assert w3[h:h+2]==b'W3';n=u16(w3,h+4);assert 0<n<512
directory=[]
for i in range(n):
 p=h+16+16*i;name=w3[p:p+8].rstrip(b'\0 ').decode('ascii');start,header=struct.unpack_from('<II',w3,p+8)
 assert w3[start:start+2]==b'LE' and start+header<=len(w3)
 directory.append({'name':name,'LE_header':start,'header_size':header})
v=next(x for x in directory if x['name'].upper()=='VFLATD');le=v['LE_header'];objects=u32(w3,le+0x44);ot=le+u32(w3,le+0x40);pt=le+u32(w3,le+0x48);pages=u32(w3,le+0x80);page_size=u32(w3,le+0x28);assert page_size==4096
standalone=P/'full-audit/stock/98fe/WIN98_48/vflatd.vxd';stock=standalone.read_bytes();sh=u32(stock,60);assert stock[sh:sh+2]==b'LE';sot=sh+u32(stock,sh+0x40);spt=sh+u32(stock,sh+0x48);spages=u32(stock,sh+0x80)
def object_bytes(image,table,page_table,data_pages,j):
 size,base,flags,index,np,reserved=struct.unpack_from('<6I',image,table+24*j);out=bytearray()
 for k in range(np):
  p=page_table+4*(index-1+k);number=int.from_bytes(image[p:p+3],'big');kind=image[p+3]
  assert kind==0 and number>0,(j,k,number,kind)
  start=data_pages+(number-1)*4096;out.extend(image[start:start+4096])
 assert len(out)>=size
 return bytes(out[:size]),{'size':size,'base':base,'flags':flags,'page_table_index':index,'page_count':np}
comparisons=[];payloads=[]
assert objects==u32(stock,sh+0x44)
for j in range(objects):
 a,meta=object_bytes(w3,ot,pt,pages,j);b,sm=object_bytes(stock,sot,spt,spages,j)
 comparisons.append({'object':j+1,'VMM32':meta,'stock':sm,'bytes_equal':a==b,'VMM32_sha256':hashlib.sha256(a).hexdigest(),'stock_sha256':hashlib.sha256(b).hexdigest()});payloads.append(a)
assert all(x['bytes_equal'] for x in comparisons),comparisons
out=O/'vflatd';out.mkdir(exist_ok=True)
for j,a in enumerate(payloads,1):
 p=out/f'object-{j}.zlib';p.write_bytes(zlib.compress(a,9));assert zlib.decompress(p.read_bytes())==a
result={'source_disk':str(D/'windows/fe-A3/disk.img'),'installed_VMM32_sha256':hashlib.sha256(raw).hexdigest(),'installed_bytes':len(raw),'W4_header':h,'chunk_size':width,'chunk_count':count,'chunks':chunks,'reconstructed_W3_bytes':len(w3),'reconstructed_W3_sha256':hashlib.sha256(w3).hexdigest(),'directory':directory,'VFLATD':v,'stock_reference':str(standalone),'stock_sha256':sha(standalone),'object_comparisons':comparisons,'template_object':1,'template_offset_start':0x144,'template_offset_end_exclusive':0x191,'template_bytes':payloads[0][0x144:0x191].hex(),'scope':'All W4 chunk bounds and VFLATD object payloads checked. No runtime relocation or specialization equivalence inferred solely from file equality.','guest_changes':False,'full_W3_stored':False}
write('VMM32-VFLATD-ownership.json',result);update('vflatd','running','VMM32-VFLATD-ownership.json',closed='Installed VMM32 decompressed read-only; every VFLATD object compared with stock original.')
print(json.dumps({k:v for k,v in result.items() if k not in ['chunks','directory']},indent=2),flush=True)
