from pathlib import Path
import bisect,collections,importlib.util,json,struct
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'indirect-review';O.mkdir(exist_ok=True)
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());reports=[]
for row in rows:
 if row.get('format')!='LE':continue
 sites=[s for s in row['sites']if s['mode']==32 and any(k in s['instruction']for k in ['bswap','cmpxchg','xadd'])]
 if not sites:continue
 try:
  b=Path(row['path']).read_bytes();h=struct.unpack_from('<I',b,60)[0];u=lambda a:struct.unpack_from('<I',b,h+a)[0]
  objs=[lab.LEObject(b,h,j)for j in range(u(0x44))];buffers={j+1:o.read(0,min(o.size,o.npages*o.pagesize))for j,o in enumerate(objs)if o.npages}
  fpt=struct.unpack_from('<'+'I'*(u(0x14)+1),b,h+u(0x68));fix={};fields={}
  for pg in range(u(0x14)):
   at=h+u(0x6c)+fpt[pg];end=h+u(0x6c)+fpt[pg+1]
   while at<end:
    st,fl=b[at:at+2];at+=2
    if st&0x20:count=b[at];at+=1;srcs=[]
    else:srcs=[struct.unpack_from('<h',b,at)[0]];at+=2;count=0
    typ=fl&3;ordinal=int.from_bytes(b[at:at+(2 if fl&0x40 else 1)],'little');at+=2 if fl&0x40 else 1;target=None
    if typ==0:
     offset=0
     if st&15!=2:n=4 if fl&0x10 else 2;offset=int.from_bytes(b[at:at+n],'little');at+=n
     target=(ordinal,offset)
    elif typ in [1,2]:at+=1 if typ==1 and fl&0x80 else 4 if fl&0x10 else 2
    else:raise ValueError('entry-ordinal fixup target not implemented')
    if fl&4:at+=4 if fl&0x20 else 2
    if count:srcs=list(struct.unpack_from('<'+'h'*count,b,at));at+=2*count
    for src in srcs:
     for j,o in enumerate(objs):
      offset=(pg-(o.page-1))*o.pagesize+src
      if 0<=offset<o.size:
       key=(j+1,offset);width={0:1,2:2,3:4,5:2,6:6,7:4,8:4}.get(st&15,1)
       for byte in range(offset,min(offset+width,o.size)):fields[(j+1,byte)]={'source_type':st&15,'source':key,'target':target,'flags':fl}
       if target:fix[key]=target
       break
   assert at==end
  def valid(obj,at):return 1<=obj<=len(objs)and objs[obj-1].flags&4 and objs[obj-1].flags&0x2000 and 0<=at<len(buffers.get(obj,b''))
  seeds={};ddb=None;ep=h+u(0x5c)
  if b[ep]and b[ep+1]==3:ddb=(int.from_bytes(b[ep+2:ep+4],'little'),int.from_bytes(b[ep+5:ep+9],'little'))
  if ddb:
   for at in [0x18,0x1c,0x20]:
    if(ddb[0],ddb[1]+at)in fix:seeds[fix[(ddb[0],ddb[1]+at)]]='DDB entry'
   table=fix.get((ddb[0],ddb[1]+0x30));db=buffers.get(ddb[0],b'')
   if table and ddb[1]+0x38<=len(db):
    count=struct.unpack_from('<I',db,ddb[1]+0x34)[0]
    if count<4096:
     for k in range(count):
      if(table[0],table[1]+4*k)in fix:seeds[fix[(table[0],table[1]+4*k)]]='DDB service table'
  if u(0x18):seeds[(u(0x18),u(0x1c))]='declared entry'
  seen={};tiers={};parents={};indirect=[];service=[]
  def walk(starts,tier):
   work=[(o,a,why,None)for(o,a),why in starts.items()if valid(o,a)]
   while work and len(seen)<1000000:
    obj,at,why,parent=work.pop();buf=buffers[obj]
    while valid(obj,at)and(obj,at)not in seen:
     key=(obj,at)
     if buf[at:at+2]==b'\xcd\x20'and at+6<=len(buf):
      seen[key]=(6,'VxDCall',hex(struct.unpack_from('<I',buf,at+2)[0]));tiers[key]=tier;parents[key]=(parent,why);service.append({'object':obj,'offset':hex(at),'service':seen[key][2],'tier':tier});parent=key;why='fallthrough after inline service DWORD';at+=6;continue
     i=next(lab.MD.disasm(buf[at:at+15],at),None)
     if not i:break
     seen[key]=(i.size,i.mnemonic,i.op_str);tiers[key]=tier;parents[key]=(parent,why)
     if i.group(lab.capstone.CS_GRP_RET)or i.mnemonic in ['int3','iretd','iret','ud2','hlt']:break
     if i.group(lab.capstone.CS_GRP_JUMP)or i.group(lab.capstone.CS_GRP_CALL):
      refs=[fix[(obj,o)]for o in range(at+1,at+i.size)if(obj,o)in fix];targets=[];evidence='unresolved indirect transfer'
      if i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_MEM:
       for cell in refs:
        if cell in fix:targets.append(fix[cell]);evidence='memory-indirect cell and internal pointer fixup'
       m=i.operands[0].mem
       if m.index:
        for cell in refs:
         for k in range(256):
          target=fix.get((cell[0],cell[1]+4*k))
          if not target or not valid(*target):break
          targets.append(target);evidence='indexed internal pointer table; bound unproved'
      elif refs:targets=refs;evidence='direct operand internal fixup'
      elif i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_IMM:targets=[(obj,i.operands[0].imm)];evidence='direct relative transfer'
      if evidence!='direct relative transfer':indirect.append({'object':obj,'offset':hex(at),'instruction':i.mnemonic+' '+i.op_str,'targets':targets,'evidence':evidence,'tier':tier})
      for o,a in targets:
       if valid(o,a):work.append((o,a,evidence,key))
      if i.mnemonic in ['jmp','ljmp']:break
     parent=key;why='fallthrough';at+=i.size
  walk(seeds,'DDB/entry and resolved internal flow')
  weak={v:'internal address-taken fixup'for v in fix.values()if valid(*v)and v not in seen};walk(weak,'address-taken candidate; runtime use unproved')
  orders={o:sorted(a for ob,a in seen if ob==o)for o in buffers};ss=[]
  for s in sites:
   obj=int(s['block'].split('object')[-1]);at=int(s['address'],0);hit=fields.get((obj,at))or fields.get((obj,at+1));key=(obj,at);found=seen.get(key)
   if hit:result={'status':'opcode overlaps declared LE fixup field','fixup':hit}
   elif found and any(k in found[1]for k in ['bswap','cmpxchg','xadd']):
    witness=[];cur=key
    for k in range(12):
     size,mn,op=seen[cur];parent,why=parents[cur];witness.append({'object':cur[0],'offset':hex(cur[1]),'instruction':mn+' '+op,'via':why})
     if parent is None or parent not in seen:break
     cur=parent
    result={'status':'decoded candidate instruction','tier':tiers[key],'witness_reverse':witness}
   else:
    order=orders.get(obj,[]);idx=bisect.bisect_right(order,at)-1
    if idx>=0 and order[idx]<at<order[idx]+seen[(obj,order[idx])][0]:
     a=order[idx];result={'status':'opcode inside decoded instruction or inline VxD service data','tier':tiers[(obj,a)],'covering_offset':hex(a),'covering_instruction':seen[(obj,a)][1]+' '+seen[(obj,a)][2]}
    else:result={'status':'unresolved; no rewrite'}
   ss.append({'object':obj,'offset':s['address'],'instruction':s['instruction'],**result})
  reports.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],'DDB':ddb,'pointer_targets':len(weak),'decoded_nodes':len(seen),'budget_exhausted':len(seen)>=1000000,'indirect_transfers':indirect,'inline_services':service,'sites':ss})
  print(row['system'],row['name'],dict(collections.Counter(s['status']for s in ss)),flush=True)
 except Exception as e:reports.append({'system':row['system'],'file':row['name'],'error':repr(e)})
(O/'LE-indirect.json').write_text(json.dumps(reports,indent=2));print('LE modules',len(reports),flush=True)
