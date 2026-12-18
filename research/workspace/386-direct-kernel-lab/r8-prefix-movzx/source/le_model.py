from pathlib import Path
import sys,struct,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone
C=capstone.x86
MD={m:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if m==32 else capstone.CS_MODE_16)for m in[16,32]}
for m in MD.values():m.detail=True
class LE:
 def __init__(self,data):
  self.data=data;self.h=int.from_bytes(data[60:64],'little');assert data[self.h:self.h+2]==b'LE';self.u=lambda a:int.from_bytes(data[self.h+a:self.h+a+4],'little');self.objects={};self.fix={};self.fields={};self.records=[]
  for index in range(self.u(0x44)):
   pos=self.h+self.u(0x40)+24*index;size,base,flags,page,npages,reserved=struct.unpack_from('<6I',data,pos);obj={'index':index+1,'record_offset':pos,'size':size,'base':base,'flags':flags,'page':page,'npages':npages,'mode':32 if flags&0x2000 else 16};buf=bytearray()
   for n in range(npages):
    slot=self.h+self.u(0x48)+4*(page-1+n);pn=int.from_bytes(data[slot:slot+3],'big');typ=data[slot+3]
    if typ==3 or not pn:buf.extend(bytes(self.u(0x28)))
    else:
     assert typ==0,'Unsupported encoded LE page';start=self.u(0x80)+(pn-1)*self.u(0x28);buf.extend(data[start:start+self.u(0x28)].ljust(self.u(0x28),b'\0'))
   obj['buffer']=bytes(buf[:size]);self.objects[index+1]=obj
  count=self.u(0x14);page_table=struct.unpack_from('<'+'I'*(count+1),data,self.h+self.u(0x68))
  for pg in range(count):
   at=self.h+self.u(0x6c)+page_table[pg];end=self.h+self.u(0x6c)+page_table[pg+1]
   while at<end:
    start=at;st,fl=data[at:at+2];at+=2;assert not fl&8,'Internal chain fixup not supported';assert fl&3!=3,'Entry-ordinal fixup requires separate proof'
    if st&0x20:n=data[at];at+=1;srcs=[]
    else:n=0;srcs=[struct.unpack_from('<h',data,at)[0]];at+=2
    width=2 if fl&0x40 else 1;ordinal=int.from_bytes(data[at:at+width],'little');at+=width;target=None;target_field=None;target_width=None
    if fl&3==0:
     offset=0
     if st&15!=2:target_width=4 if fl&0x10 else 2;target_field=at;offset=int.from_bytes(data[at:at+target_width],'little');at+=target_width
     target=(ordinal,offset)
    else:at+=1 if fl&3==1 and fl&0x80 else 4 if fl&0x10 else 2
    if fl&4:at+=4 if fl&0x20 else 2
    if n:srcs=list(struct.unpack_from('<'+'h'*n,data,at));at+=2*n
    rec={'record_offset':start,'record_end':at,'source_type':st&15,'source_flags':st,'flags':fl,'target':target,'target_field':target_field,'target_width':target_width,'sources':[]}
    for src in srcs:
     owners=[]
     for obj,ob in self.objects.items():
      offset=(pg-(ob['page']-1))*self.u(0x28)+src
      if 0<=offset<ob['size']:owners.append((obj,offset))
     assert len(owners)==1,(pg,src,owners);key=owners[0];rec['sources'].append(key)
     width={0:1,2:2,3:4,5:2,6:6,7:4,8:4}.get(st&15);assert width,'Unsupported LE source type'
     for b in range(key[1],key[1]+width):self.fields[(key[0],b)]=rec
     if target:self.fix[key]=target
    self.records.append(rec)
   assert at==end
  self.entries={};ordinal=1;at=self.h+self.u(0x5c)
  while True:
   n,typ=data[at:at+2];at+=2
   if not n:break
   if typ==0:ordinal+=n;continue
   assert typ in[1,3],'Unsupported LE entry bundle';obj=int.from_bytes(data[at:at+2],'little');at+=2
   for _ in range(n):
    size=2 if typ==1 else 4;flags=data[at];off=int.from_bytes(data[at+1:at+1+size],'little');at+=1+size;self.entries[ordinal]=(obj,off);ordinal+=1
  self.ddb=self.entries.get(1)
 def file_offset(self,obj,offset):
  ob=self.objects[obj];assert 0<=offset<ob['npages']*self.u(0x28);page=ob['page']-1+offset//self.u(0x28);slot=self.h+self.u(0x48)+4*page;pn=int.from_bytes(self.data[slot:slot+3],'big');assert pn and self.data[slot+3]==0;return self.u(0x80)+(pn-1)*self.u(0x28)+offset%self.u(0x28)
 def executable(self,key):
  obj,at=key;ob=self.objects.get(obj);return bool(ob and ob['flags']&4 and 0<=at<len(ob['buffer']))
 def instruction(self,key):
  ob=self.objects[key[0]];a=key[1]
  if ob['buffer'][a:a+2]==b'\xcd\x20'and ob['mode']==32:return None
  return next(MD[ob['mode']].disasm(ob['buffer'][a:a+15],a),None)
 def roots(self):
  roots={t:'internal address-taken/direct fixup target'for t in self.fix.values()if self.executable(t)}
  for ordinal,t in self.entries.items():
   if self.executable(t):roots[t]='entry ordinal '+str(ordinal)
  if self.u(0x18)and self.executable((self.u(0x18),self.u(0x1c))):roots[(self.u(0x18),self.u(0x1c))]='LE start entry'
  return roots
 def walk(self):
  roots=self.roots();todo=list(roots);seen={};edges=[];indirect=[];calls=[];writes=collections.defaultdict(set);unresolved_writes=[]
  # Decode all address-taken roots, not just DDB-reachable strong roots.
  while todo:
   key=todo.pop()
   if not self.executable(key)or key in seen:continue
   obj,a=key;ob=self.objects[obj];buf=ob['buffer']
   if ob['mode']==32 and buf[a:a+2]==b'\xcd\x20'and a+6<=len(buf):
    seen[key]={'size':6,'instruction':'VxDCall','service':int.from_bytes(buf[a+2:a+6],'little')};todo.append((obj,a+6));edges.append((key,(obj,a+6),'service return'));continue
   i=self.instruction(key)
   if not i:continue
   seen[key]={'size':i.size,'instruction':i.mnemonic+' '+i.op_str,'bytes':bytes(i.bytes).hex()}
   if i.mnemonic=='mov'and len(i.operands)==2 and i.operands[0].type==C.X86_OP_MEM and not i.operands[0].mem.base and not i.operands[0].mem.index:
    cell=self.fix.get((obj,a+i.disp_offset));target=self.fix.get((obj,a+i.imm_offset))if i.operands[1].type==C.X86_OP_IMM else None
    if cell:
     if target:writes[cell].add(target)
     elif i.operands[1].type==C.X86_OP_IMM and i.operands[1].imm==0:writes[cell].add(None)
     else:unresolved_writes.append({'at':key,'cell':cell,'instruction':seen[key]['instruction']})
   if i.group(capstone.CS_GRP_RET)or i.mnemonic in['iret','iretd','int3','ud2','hlt']:continue
   control=i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_JUMP)
   targets=[];how='fallthrough'
   if control:
    refs=[self.fix[(obj,t)]for t in range(a+1,a+i.size)if(obj,t)in self.fix]
    if i.operands and i.operands[0].type==C.X86_OP_IMM:targets=refs or[(obj,i.operands[0].imm)];how='relocated/direct transfer'
    else:
     cells=refs if i.operands and i.operands[0].type==C.X86_OP_MEM else[];targets=[self.fix[c]for c in cells if c in self.fix];how='fixed pointer cell'if targets else'unresolved indirect'
     indirect.append({'at':key,'instruction':seen[key]['instruction'],'cells':cells,'targets':targets,'kind':how})
    for target in targets:
     if self.executable(target):todo.append(target);edges.append((key,target,how))
    if i.mnemonic in['jmp','ljmp']:continue
    if i.group(capstone.CS_GRP_CALL):calls.append((key,(obj,a+i.size)))
   target=(obj,a+i.size);todo.append(target);edges.append((key,target,'return continuation'if control else'fallthrough'))
  # Add every declared constant assignment to a fixed indirect cell. All such
  # targets were already included as address-taken roots above.
  for edge in indirect:
   targets=set(map(tuple,edge['targets']))
   for cell in edge['cells']:targets.update(t for t in writes.get(tuple(cell),set())if t is not None)
   edge['targets']=sorted(targets)
   for t in targets:
    if self.executable(t):edges.append((tuple(edge['at']),t,'fixed-cell initializer/store'))
  return {'roots':roots,'seen':seen,'edges':edges,'indirect':indirect,'fixed_cell_writes':dict(writes),'unresolved_fixed_writes':unresolved_writes,'calls':calls}
