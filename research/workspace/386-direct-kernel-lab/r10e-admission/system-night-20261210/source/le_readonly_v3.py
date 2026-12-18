"""Revision3: obey native LE2Ch partial-page count; reject invalid pages. V1/V2 retained."""
"""Revision2: physical-FPT indexing grounded in LE-native-page-order-proof.json; original reader retained."""
"""Bounded LE/W3 reader. No loader, executable writer or imported-address inference.

Fixup parsing follows the project's preserved win9x-indirect-le.py model, with
bounds, additive fields and source lists retained explicitly and fail-closed.
"""
import struct,hashlib
def u16(b,p):return struct.unpack_from('<H',b,p)[0]
def u32(b,p):return struct.unpack_from('<I',b,p)[0]
class LE:
 def __init__(self,b,h=None):
  self.raw=b;self.h=u32(b,60) if h is None else h;h=self.h
  assert b[h:h+2]==b'LE'
  self.u=lambda off:u32(b,h+off)
  self.page_size=self.u(0x28);assert 0<self.page_size<=65536
  self.physical_page_count=self.u(0x14);self.last_physical_page_bytes=self.u(0x2c)
  assert 0<=self.last_physical_page_bytes<=self.page_size
  self.objects=[];self.buffers={};self.page_provenance={}
  ot=h+self.u(0x40);pt=h+self.u(0x48);dp=self.u(0x80)
  for j in range(self.u(0x44)):
   size,base,flags,page,np,res=struct.unpack_from('<6I',b,ot+24*j)
   meta={'object':j+1,'size':size,'base':base,'flags':flags,'page':page,'pages':np};self.objects.append(meta)
   data=bytearray()
   for k in range(np):
    pos=pt+4*(page-1+k);number=int.from_bytes(b[pos:pos+3],'big');kind=b[pos+3]
    n=min(self.page_size,max(0,size-k*self.page_size))
    if kind==0:
     assert 0<number<=self.physical_page_count
     declared=self.last_physical_page_bytes if number==self.physical_page_count else self.page_size
     take=min(n,declared);start=dp+(number-1)*self.page_size
     chunk=b[start:start+take];assert len(chunk)==take
     # Native loader reads the declared prefix, then zero-fills object remainder.
     # Never import a nonresident/debug trailer into virtual BSS.
     chunk+=bytes(n-take)
    elif kind==3:chunk=bytes(n);take=0;start=None;declared=0
    elif kind==2:raise ValueError(('invalid LE page requires an unmapped/fault model, not zero-filled RAM',j,k))
    else:raise ValueError(('unsupported LE page type',kind,j,k))
    self.page_provenance[j+1,k]={'kind':kind,'physical_page':number,'virtual_bytes':n,'file_start':start,
      'declared_physical_bytes':declared,'file_backed_bytes':take,'zero_tail_bytes':n-take}
    data.extend(chunk)
   # Virtual/BSS tail is zero-filled; never claim file-backed provenance for it.
   assert len(data)<=size
   data.extend(bytes(size-len(data)));self.buffers[j+1]=bytes(data)
  self.fixups={};self.records=[];self.fields={}
  pcount=self.u(0x14);fpt=struct.unpack_from('<'+'I'*(pcount+1),b,h+self.u(0x68));record_base=h+self.u(0x6c)
  for pg in range(pcount):
   at=record_base+fpt[pg];end=record_base+fpt[pg+1];assert at<=end<=len(b)
   while at<end:
    record_at=at;st,fl=b[at:at+2];at+=2
    if st&0x20:count=b[at];at+=1;srcs=[]
    else:count=0;srcs=[struct.unpack_from('<h',b,at)[0]];at+=2
    n=2 if fl&0x40 else 1;ordinal=int.from_bytes(b[at:at+n],'little');at+=n
    typ=fl&3;target=None;external=None
    if typ==0:
     offset=0
     if st&15!=2:
      n=4 if fl&0x10 else 2;offset=int.from_bytes(b[at:at+n],'little');at+=n
     target=(ordinal,offset)
    elif typ in [1,2]:
     n=1 if typ==1 and fl&0x80 else 4 if fl&0x10 else 2
     value=int.from_bytes(b[at:at+n],'little');at+=n
     external={'type':typ,'module_ordinal':ordinal,'value':value}
    else:raise ValueError(('entry-ordinal fixup target unsupported',record_at))
    additive=None
    if fl&4:
     n=4 if fl&0x20 else 2;additive=int.from_bytes(b[at:at+n],'little');at+=n
    if count:srcs=list(struct.unpack_from('<'+'h'*count,b,at));at+=2*count
    assert at<=end
    width={0:1,2:2,3:4,5:2,6:6,7:4,8:4}.get(st&15)
    if width is None:raise ValueError(('unsupported fixup source',st))
    for src in srcs:
     owners=[]
     for o in self.objects:
      for logical in range(o['pages']):
       pm=pt+4*(o['page']-1+logical)
       number=int.from_bytes(b[pm:pm+3],'big');kind=b[pm+3]
       if kind!=0 or number!=pg+1:continue
       offset=logical*self.page_size+src
       if 0<=offset and offset+width<=o['size']:
        owners.append((o['object'],offset))
     # A negative cross-page source is resolved only to its owning object.
     if len(owners)!=1:raise ValueError(('ambiguous/outside fixup source',pg,src,owners))
     source=owners[0]
     r={'record_file_offset':record_at,'source':source,'source_type':st&15,'flags':fl,
        'target':target,'external':external,'additive':additive,'width':width}
     if source in self.fixups:
      prior=self.fixups[source]
      keys=['source_type','flags','target','external','additive','width']
      if any(prior[k]!=r[k] for k in keys):raise ValueError(('conflicting duplicate source fixup',source))
      # A field straddling a page can be represented in both page records.
      prior.setdefault('equivalent_page_record_offsets',[prior['record_file_offset']]).append(record_at)
      continue
     self.fixups[source]=r;self.records.append(r)
     for byte in range(source[1],source[1]+width):self.fields[source[0],byte]=r
   assert at==end
  ep=h+self.u(0x5c);self.ddb=None
  if b[ep] and b[ep+1]==3:self.ddb=(u16(b,ep+2),u32(b,ep+5))
 def target(self,obj,off):
  r=self.fixups.get((obj,off))
  if not r:return None
  if r['additive'] is not None:raise ValueError(('additive pointer requires separate proof',r))
  return r['target']
 def at(self,obj,off,n):
  assert 0<=off and off+n<=len(self.buffers[obj]);return self.buffers[obj][off:off+n]
 def ddb_info(self):
  if self.ddb is None:return None
  o,a=self.ddb;b=self.at(o,a,0x3c)
  return {'object':o,'offset':a,'SDK':hex(u16(b,4)),'device_ID':hex(u16(b,6)),
   'name':b[12:20].decode('ascii','replace').rstrip(' \0'),
   'control':self.target(o,a+0x18),'V86_API':self.target(o,a+0x1c),'PM_API':self.target(o,a+0x20),
   'service_table':self.target(o,a+0x30),'service_count':u32(b,0x34),
   'Win32_service_table':self.target(o,a+0x38)}
def modules(b):
 h=u32(b,60);sig=b[h:h+2]
 if sig==b'LE':return [('standalone',h)]
 assert sig==b'W3';out=[]
 for j in range(u16(b,h+4)):
  at=h+16+16*j;name=b[at:at+8].rstrip(b'\0 ').decode('ascii');le=u32(b,at+8)
  assert b[le:le+2]==b'LE';out.append((name,le))
 return out
