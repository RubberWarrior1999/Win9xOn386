from pathlib import Path
import bisect,collections,json,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'indirect-review';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());raw=json.loads((P/'user-cas-review/NE-review.json').read_text())['candidate_modules'];out=[]
widths={0:1,2:2,3:4,5:2,11:6,13:4}
for old in raw:
 if '--win87-table-pass'in sys.argv and old['file'].upper()!='WIN87EM.DLL':continue
 row=next(r for r in rows if(r['system'],r['sha256'])==(old['system'],old['sha256']));b=Path(row['path']).read_bytes();h=struct.unpack_from('<I',b,60)[0];u=lambda n:struct.unpack_from('<H',b,h+n)[0]
 table=h+u(0x22);shift=u(0x32);segments={};fix={};covered=collections.defaultdict(dict);warnings=[]
 for j in range(u(0x1c)):
  off,size,flags,alloc=struct.unpack_from('<4H',b,table+8*j);off<<=shift;size=size or 65536
  if off:segments[j+1]={'buffer':b[off:off+size],'flags':flags,'file_offset':off,'size':size,'mode':32 if flags&0x2000 else 16}
 entries={};ordinal=1;pos=h+u(4);end=pos+u(6)
 while pos+2<=end:
  count,seg=b[pos:pos+2];pos+=2
  if not count:break
  if not seg:ordinal+=count;continue
  for k in range(count):
   if seg==255:s=b[pos+3];at=struct.unpack_from('<H',b,pos+4)[0];pos+=6
   else:s=seg;at=struct.unpack_from('<H',b,pos+1)[0];pos+=3
   entries[ordinal]=(s,at);ordinal+=1
 strong={v:'NE entry ordinal '+str(k)for k,v in entries.items()};strong[(u(0x16),u(0x14))]='initial CS:IP'
 pointers={}
 for seg,rec in segments.items():
  if not rec['flags']&0x100:continue
  pos=rec['file_offset']+rec['size'];count=struct.unpack_from('<H',b,pos)[0];pos+=2
  for k in range(count):
   typ,fl,src,target,ofs=struct.unpack_from('<BBHHH',b,pos+8*k);kind=typ&0x7f;targetpair=None
   if fl&3==0:
    if target&255==255:targetpair=entries.get(ofs)
    else:targetpair=(target&255,ofs)
   walked=set()
   while src!=65535 and src<rec['size']and src not in walked:
    walked.add(src);record={'source_type':kind,'flags':fl,'source_segment':seg,'source_offset':src,'target':targetpair,'target_ordinal':ofs if target&255==255 else None}
    fix[(seg,src)]=record
    for byte in range(src,min(src+widths.get(kind,1),rec['size'])):covered[seg][byte]=record
    if targetpair and kind in [3,5,11,13]:pointers.setdefault(targetpair,[]).append((seg,src))
    if targetpair and kind==2 and src>=2:
     # A selector-only fixup does not replace the adjacent offset word.
     offset=struct.unpack_from('<H',rec['buffer'],src-2)[0]
     adjacent=(targetpair[0],offset)
     if adjacent[0]in segments and not segments[adjacent[0]]['flags']&1 and offset<len(segments[adjacent[0]]['buffer']):pointers.setdefault(adjacent,[]).append((seg,src-2))
    if fl&4:break
    if src+2>len(rec['buffer']):warnings.append('truncated relocation chain');break
    src=struct.unpack_from('<H',rec['buffer'],src)[0]
 seen={};tiers={};parents={};indirect=[];tables=[];budget=False
 def valid(seg,at):return seg in segments and not segments[seg]['flags']&9 and 0<=at<len(segments[seg]['buffer'])
 def bounded_table(seg,key,i,decoder):
  m=i.operands[0].mem
  if i.reg_name(m.segment)!='cs'or m.index or not m.base or i.operands[0].size!=2:return None
  cursor=key;history=[]
  for k in range(24):
   prev,why=parents.get(cursor,(None,None))
   if prev is None or prev[0]!=seg or prev not in seen:break
   size,mn,op=seen[prev]
   if prev[1]+size!=cursor[1]or mn in ['call','lcall','jmp','ljmp']:break
   history.append(next(decoder.disasm(segments[seg]['buffer'][prev[1]:prev[1]+size],prev[1])));cursor=prev
  history.reverse();bounds={};lastcmp=None;proof=[]
  for ins in history:
   ops=ins.operands;mn=ins.mnemonic;changed={ins.reg_name(r)for r in ins.regs_access()[1]}
   if mn=='cmp'and len(ops)==2 and ops[0].type==capstone.x86.X86_OP_REG and ops[1].type==capstone.x86.X86_OP_IMM:
    lastcmp=(ins.reg_name(ops[0].reg),ops[1].imm,ins.address+ins.size);continue
   if mn in ['ja','jae']and lastcmp and lastcmp[2]==ins.address and ops[0].type==capstone.x86.X86_OP_IMM:
    reg,n,_=lastcmp;n-=1 if mn=='jae'else 0
    if 0<=n<=255 and not history[0].address<=ops[0].imm<i.address:
     bounds[reg]=(n,1);proof.append(hex(ins.address)+': unsigned upper-bound guard')
    lastcmp=None;continue
   lastcmp=None
   saved=None;dest=ins.reg_name(ops[0].reg)if ops and ops[0].type==capstone.x86.X86_OP_REG else None
   if dest and len(ops)==2:
    a=ops[1]
    if mn=='and'and a.type==capstone.x86.X86_OP_IMM and 0<=a.imm<=255:saved=(a.imm,1);proof.append(hex(ins.address)+': mask bound')
    elif mn=='mov'and a.type==capstone.x86.X86_OP_REG:saved=bounds.get(ins.reg_name(a.reg))
    elif mn=='shl'and a.type==capstone.x86.X86_OP_IMM and a.imm==1 and dest in bounds:
     n,step=bounds[dest]
     if n*2<65536:saved=(n*2,step*2);proof.append(hex(ins.address)+': doubled word index')
   for reg in changed:
    bounds.pop(reg,None)
    # Invalidate aliases of the index as well.
    if reg.startswith('e')and reg[1:]in bounds:bounds.pop(reg[1:],None)
   if dest and saved is not None:bounds[dest]=saved
  index=i.reg_name(m.base)
  if index not in bounds:return None
  maximum,step=bounds[index]
  if step!=2 or maximum>510:return None
  start=m.disp;buf=segments[seg]['buffer'];end=start+maximum+2
  if not 0<=start<end<=len(buf):return None
  targets=[(seg,int.from_bytes(buf[cell:cell+2],'little'))for cell in range(start,end,2)]
  if not all(valid(*t)for t in targets):return None
  record={'segment':seg,'transfer_offset':hex(i.address),'table_start':hex(start),'table_end_exclusive':hex(end),'entries':len(targets),'index':index,'proof':proof,'targets':targets};tables.append(record)
  return targets
 def walk(seeds,tier):
  global budget
  work=[(s,a,why,None)for(s,a),why in seeds.items()if valid(s,a)]
  while work:
   seg,at,why,parent=work.pop();rec=segments[seg];buf=rec['buffer'];decoder=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if rec['mode']==32 else capstone.CS_MODE_16);decoder.detail=True
   while valid(seg,at)and(seg,at)not in seen:
    if len(seen)>1200000:budget=True;break
    i=next(decoder.disasm(buf[at:at+15],at),None)
    if not i:break
    key=(seg,at);seen[key]=(i.size,i.mnemonic,i.op_str);tiers[key]=tier;parents[key]=(parent,why)
    if i.group(capstone.CS_GRP_RET)or i.mnemonic in ['int3','iret','iretd','ud2','hlt']:break
    if i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_JUMP):
     targets=[];source='unresolved indirect transfer';refs=[fix[(seg,a)]for a in range(at+1,at+i.size)if(seg,a)in fix and fix[(seg,a)]['target']]
     if i.mnemonic in ['lcall','ljmp']and refs:
      for r in refs:
       if r['source_type']==2 and len(i.operands)>1 and i.operands[1].type==capstone.x86.X86_OP_IMM:targets.append((r['target'][0],i.operands[1].imm))
       elif r['source_type']in [3,11]:targets.append(r['target'])
      source='internal far-transfer fixup with selector-only offset preserved'
     elif i.operands and i.operands[0].type==capstone.x86.X86_OP_IMM and i.mnemonic not in ['lcall','ljmp']:
      targets=[(seg,i.operands[0].imm&((1<<rec['mode'])-1))];source='direct near transfer'
     elif i.operands and i.operands[0].type==capstone.x86.X86_OP_MEM:
      m=i.operands[0].mem
      if not m.base and not m.index:
       data_seg=seg if i.reg_name(m.segment)=='cs'else u(0xe)
       r=fix.get((data_seg,m.disp))
       if r and r['target']and r['source_type']in [3,11]:targets=[r['target']];source='indirect pointer with internal fixup'
       elif data_seg in segments:
        width=4 if rec['mode']==32 else 2;r=fix.get((data_seg,m.disp+width));data=segments[data_seg]['buffer']
        if r and r['target']and r['source_type']==2 and 0<=m.disp<=len(data)-width:
         target=(r['target'][0],int.from_bytes(data[m.disp:m.disp+width],'little'));targets=[target];source='far pointer with selector-only fixup and adjacent offset'
      if not targets:
       bounded=bounded_table(seg,key,i,decoder)
       if bounded:targets=bounded;source='bounded CS word table with index proof'
     if source!='direct near transfer':indirect.append({'segment':seg,'offset':hex(at),'instruction':i.mnemonic+' '+i.op_str,'targets':targets,'evidence':source,'tier':tier})
     for s,a in targets:
      if valid(s,a):work.append((s,a,source,key))
     if i.mnemonic in ['jmp','ljmp']:break
    parent=key;why='fallthrough';at+=i.size
 walk(strong,'entry and internal transfer evidence')
 weak={v:'address-taken internal fixup candidate '+str(fields[:8])for v,fields in pointers.items()if v not in seen}
 walk(weak,'address-taken target; runtime use unproved')
 byseg={s:sorted(a for t,a in seen if t==s)for s in segments};ss=[]
 for site in old['sites']:
  seg=site['segment'];at=int(site['offset'],0);hit=covered[seg].get(at)or covered[seg].get(at+1);key=(seg,at);found=seen.get(key);witness=[]
  tablehit=next((t for t in tables if t['segment']==seg and int(t['table_start'],0)<=at<int(t['table_end_exclusive'],0)),None)
  if hit:
   result={'status':'opcode bytes overlap declared NE loader fixup field','fixup':hit}
  elif tablehit:result={'status':'opcode bytes in bounded CS dispatch table','table':tablehit}
  elif found and'cmpxchg'in found[1]:
   cur=key
   for k in range(12):
    size,mn,op=seen[cur];parent,why=parents[cur];witness.append({'segment':cur[0],'offset':hex(cur[1]),'instruction':mn+' '+op,'via':why})
    if parent is None or parent not in seen:break
    cur=parent
   result={'status':'decoded CMPXCHG','tier':tiers[key],'witness_reverse':witness}
  else:
   order=byseg[seg];idx=bisect.bisect_right(order,at)-1
   if idx>=0 and order[idx]<at<order[idx]+seen[(seg,order[idx])][0]:
    a=order[idx];result={'status':'opcode inside another decoded instruction','tier':tiers[(seg,a)],'covering_offset':hex(a),'covering_instruction':seen[(seg,a)][1]+' '+seen[(seg,a)][2],'covering_bytes':segments[seg]['buffer'][a:a+seen[(seg,a)][0]].hex()}
   else:result={'status':'unresolved; no rewrite'}
  ss.append({**site,**result})
 out.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],'entries':len(entries),'internal_pointer_targets':len(pointers),'decoded_boundaries':len(seen),'budget_exhausted':budget,'warnings':warnings,'bounded_tables':tables,'indirect_transfers':indirect,'sites':ss})
 if len(out)%10==0:print('NE modules',len(out),'/',len(raw),flush=True)
(O/('NE-table-pass.json'if '--win87-table-pass'in sys.argv else'NE-indirect.json')).write_text(json.dumps(out,indent=2));print(json.dumps(dict(collections.Counter(s['status']for r in out for s in r['sites'])),indent=2),flush=True)
