from pathlib import Path
import importlib.util,json,struct,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r3'
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());reports=[]
for row in rows:
 if row.get('format')!='LE':continue
 sites=[s for s in row['sites']if s['instruction'].startswith('bswap')and s['mode']==32]
 if not sites:continue
 try:
  b=Path(row['path']).read_bytes();h=struct.unpack_from('<I',b,60)[0];u=lambda a:struct.unpack_from('<I',b,h+a)[0]
  objs=[lab.LEObject(b,h,j)for j in range(u(0x44))];buffers={j+1:o.read(0,min(o.size,o.npages*o.pagesize))for j,o in enumerate(objs)if o.npages}
  fpt=struct.unpack_from('<'+'I'*(u(0x14)+1),b,h+u(0x68));fix={}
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
    else:raise ValueError('entry-ordinal target needs separate parsing')
    if fl&4:at+=4 if fl&0x20 else 2
    if count:srcs=list(struct.unpack_from('<'+'h'*count,b,at));at+=2*count
    if target:
     for src in srcs:
      for j,o in enumerate(objs):
       offset=(pg-(o.page-1))*4096+src
       if 0<=offset<o.size:fix[(j+1,offset)]=target;break
   assert at==end
  seeds=set();ddb=None;ep=h+u(0x5c)
  if b[ep]and b[ep+1]==3:ddb=(int.from_bytes(b[ep+2:ep+4],'little'),int.from_bytes(b[ep+5:ep+9],'little'))
  if ddb:
   for at in [0x18,0x1c,0x20]:
    if(ddb[0],ddb[1]+at)in fix:seeds.add(fix[(ddb[0],ddb[1]+at)])
   table=fix.get((ddb[0],ddb[1]+0x30));db=buffers.get(ddb[0],b'')
   if table and ddb[1]+0x38<=len(db):
    count=struct.unpack_from('<I',db,ddb[1]+0x34)[0]
    if count<4096:
     for k in range(count):
      if(table[0],table[1]+4*k)in fix:seeds.add(fix[(table[0],table[1]+4*k)])
  if u(0x18):seeds.add((u(0x18),u(0x1c)))
  seen={};work=list(seeds)
  while work and len(seen)<200000:
   obj,at=work.pop();buf=buffers.get(obj,b'')
   if not 1<=obj<=len(objs)or not objs[obj-1].flags&4 or not objs[obj-1].flags&0x2000:continue
   while 0<=at<len(buf)and(obj,at)not in seen:
    if buf[at:at+2]==b'\xcd\x20':seen[(obj,at)]='VxDCall';at+=6;continue
    try:i=next(lab.MD.disasm(buf[at:at+15],at))
    except StopIteration:break
    seen[(obj,at)]=i.mnemonic
    if i.group(lab.capstone.CS_GRP_RET)or i.mnemonic in ['int3','iretd','iret','ud2']:break
    if i.group(lab.capstone.CS_GRP_JUMP)or i.group(lab.capstone.CS_GRP_CALL):
     references=[v for(k,off),v in fix.items()if k==obj and at<=off<at+i.size]
     if references:work.extend(references)
     elif i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_IMM:work.append((obj,i.operands[0].imm))
     if i.mnemonic in ['jmp','ljmp']:break
    at+=i.size
  ss=[]
  for s in sites:
   obj=int(s['block'].split('object')[-1]);at=int(s['address'],0)
   ss.append({'object':obj,'offset':s['address'],'instruction':s['instruction'],'reachable_BSWAP':seen.get((obj,at))=='bswap'})
  reports.append({'system':row['system'],'file':row['name'],'sha256':row['sha256'],'DDB':ddb,'seeds':sorted(seeds),'decoded_nodes':len(seen),'sites':ss,
                  'scope':'DDB control/API/service entries, declared entry and direct calls/branches with internal fixups resolved; inline VxDCall services skipped. Indirect callbacks remain incomplete.'})
  print(row['system'],row['name'],'reachable BSWAP',sum(x['reachable_BSWAP']for x in ss),'/',len(ss),flush=True)
 except Exception as e:reports.append({'system':row['system'],'file':row['name'],'error':repr(e)})
(O/'VxD-control-flow.json').write_text(json.dumps(reports,indent=2));print('VxD flow review complete',flush=True)
