from pathlib import Path
import json,sys,struct,collections,pickle,re,time,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/multiply';O.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
C=capstone.x86;mds={m:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if m==32 else capstone.CS_MODE_16)for m in [16,32]};details={m:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32 if m==32 else capstone.CS_MODE_16)for m in [16,32]}
for md in mds.values():md.skipdata=True
for md in details.values():md.detail=True
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());groups=collections.defaultdict(list)
for row in rows:groups[row['sha256']].append(row)
priority={'glu32.dll','opengl32.dll','gdi32.dll','kernel32.dll','user32.dll','ddraw.dll','dibeng.dll','vga.drv','gdi.exe','d3dim.dll','msvfw32.dll','msvidc32.dll'}
groups=dict(sorted(groups.items(),key=lambda pair:not any(r['name'].lower()in priority for r in pair[1])))
aliases={};parent=['eax','ecx','edx','ebx','esp','ebp','esi','edi']
for n,p in enumerate(parent):
 aliases[p]=(p,32,0);aliases[p[1:]]=(p,16,0)
 if n<4:aliases[['al','cl','dl','bl'][n]]=(p,8,0);aliases[['ah','ch','dh','bh'][n]]=(p,8,8)
def leblocks(b,h,label):
 u=lambda n:struct.unpack_from('<I',b,h+n)[0];ps=u(0x28)
 if not 0<ps<=65536:return
 for idx in range(u(0x44)):
  size,base,flags,page,np,_=struct.unpack_from('<6I',b,h+u(0x40)+idx*24)
  if not flags&4:continue
  out=bytearray();okay=True
  for j in range(np):
   at=h+u(0x48)+(page-1+j)*4;pn=int.from_bytes(b[at:at+3],'big');typ=b[at+3]
   if typ==3 or not pn:out+=bytes(ps)
   elif typ==0:
    a=u(0x80)+(pn-1)*ps;out+=b[a:a+ps].ljust(ps,b'\0')
   else:okay=False;break
  if okay:yield {'label':label+'/object'+str(idx+1),'object':idx+1,'base':0,'buffer':bytes(out[:size]),'mode':32 if flags&0x2000 else 16,'covered':set(),'strong':set()}
def blocks(row,b):
 h=struct.unpack_from('<I',b,60)[0];fmt=row['format'];sha=row['sha256']
 if fmt=='PE':
  p=pefile.PE(data=b,fast_load=True);p.parse_data_directories(directories=[5]);covered=set()
  for block in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[]):
   for e in block.entries:
    if e.type:covered.update(range(e.rva,e.rva+(4 if e.type==3 else 2)))
  for s in p.sections:
   if s.Characteristics&0x20000000:yield {'label':s.Name.rstrip(b'\0').decode('ascii','replace'),'base':s.VirtualAddress,'buffer':s.get_data()[:s.Misc_VirtualSize],'mode':32,'covered':covered,'strong':None}
 elif fmt in ['NE','LE']:
  cf=P/'r6/arithmetic'/fmt/(sha+'.pickle')
  if cf.exists():
   cache=pickle.loads(cf.read_bytes());strong={(sg,a)for(sg,a),tier in cache['tiers'].items()if tier in ['entry and internal transfer evidence','DDB/entry and resolved internal flow']}
   for sg,s in cache['segments'].items():
    if fmt=='NE'and s['flags']&9:continue
    if fmt=='LE'and not s['flags']&4:continue
    covered=set()
    if fmt=='NE':
     for(ss,a),fx in cache['fix'].items():
      if ss==sg:covered.update(range(a,a+{0:1,2:2,3:4,5:2,11:6,13:4}.get(fx['source_type'],1)))
    else:covered={a for(ss,a)in cache['fields']if ss==sg}
    yield {'label':('segment'if fmt=='NE'else'object')+str(sg),'object':sg,'base':0,'buffer':s['buffer'],'mode':s['mode'],'covered':covered,'strong':{a for(ss,a)in strong if ss==sg}}
  elif fmt=='LE':yield from leblocks(b,h,'LE')
 elif fmt=='W3':
  for j in range(struct.unpack_from('<H',b,h+4)[0]):
   at=h+16+j*16;name=b[at:at+8].rstrip(b'\0 ').decode('ascii','replace');le=struct.unpack_from('<I',b,at+8)[0]
   if b[le:le+2]==b'LE':yield from leblocks(b,le,name)
def scan(row,rr):
 b=Path(row['path']).read_bytes();sites=[];instruction_count=0;block_count=0
 for block in blocks(row,b):
  block_count+=1;buf=block['buffer'];base=block['base'];mode=block['mode'];md=details[mode];lite=list(mds[mode].disasm_lite(buf,base));leaders={base};covered=block['covered']
  for a,z,mn,op in lite:
   if mn=='call'or mn.startswith(('j','loop')):
    try:leaders.add(int(op,0))
    except ValueError:pass
    leaders.add(a+z)
  known={};history=[];previous_end=None
  def value(reg):
   if reg not in aliases:return None
   p,w,shift=aliases[reg];mask=((1<<w)-1)<<shift;v,m,_=known.get(p,(0,0,None))
   return(v>>shift)&((1<<w)-1)if m&mask==mask else None
  def setvalue(reg,v,where):
   if reg not in aliases:return
   p,w,shift=aliases[reg];mask=((1<<w)-1)<<shift;old,km,_=known.get(p,(0,0,None))
   newmask=(km|mask)if v is not None else(km&~mask)
   if newmask:known[p]=((old&~mask)|(((v or 0)<<shift)&mask),newmask,where)
   else:known.pop(p,None)
  def kill_written(i):
   try:written=i.regs_access()[1]
   except Exception:known.clear();return
   for r in written:setvalue(i.reg_name(r),None,None)
  for index,(a,size,mn,op)in enumerate(lite):
   instruction_count+=1
   if a in leaders or a!=previous_end:known.clear();history=[]
   previous_end=a+size;parts=op.split(', ');dst=parts[0]if parts else'';src=parts[1]if len(parts)>1 else'';i=None
   overlap=any(x in covered for x in range(a,a+size));raw=buf[a-base:a-base+size]
   if mn in ['imul','mul']:
    i=next(md.disasm(raw,a),None)
    if i:
     operands=i.operands;rec={'block':block['label'],'object':block.get('object'),'address':a,'mode':mode,'bytes':raw.hex(),'instruction':mn+' '+op,'operand_bits':operands[0].size*8,'boundary':'declared-entry/direct-flow boundary'if block['strong']is not None and a in block['strong']else'linear decode; boundary/indirect entry requires confirmation','relocation_overlap':overlap,'constant':None,'constant_source':None,'variable_register':None,'destination':None,'double_width':len(operands)==1,'memory_operand':any(o.type==C.X86_OP_MEM for o in operands),'prior':history[-8:]}
     if len(operands)==1:rec['rejected_reason']='Implicit double-width product; complete high-half and CF/OF equivalence not established.'
     elif len(operands)==3 and operands[2].type==C.X86_OP_IMM:
      rec.update(constant=operands[2].imm,constant_source='immediate',immediate_bytes=i.imm_size,destination=i.reg_name(operands[0].reg),variable_register=i.reg_name(operands[1].reg)if operands[1].type==C.X86_OP_REG else None)
     elif len(operands)==2:
      d=i.reg_name(operands[0].reg);s=i.reg_name(operands[1].reg)if operands[1].type==C.X86_OP_REG else None
      cv=value(s)if s else None;dv=value(d)
      if cv is not None:rec.update(constant=cv,constant_source='previously loaded source register',constant_register=s,constant_load=known.get(aliases[s][0],(0,0,None))[2],destination=d,variable_register=d)
      elif dv is not None and s:rec.update(constant=dv,constant_source='previously loaded destination register',constant_register=d,constant_load=known.get(aliases[d][0],(0,0,None))[2],destination=d,variable_register=s)
      else:rec['rejected_reason']='No proven block-local constant in either register; memory and incoming indirect state remain unknown.'
     if rec['memory_operand']:rec['rejected_reason']='Memory read/fault/segment/volatile behavior must be preserved; no register-only replacement approved.'
     if index+1<len(lite):
      aa,zz,mm,oo=lite[index+1]
      if aa==a+size and mm in ['add','inc','dec']and oo.split(', ')[0]==rec['destination']:rec['following_sum']={'address':aa,'bytes':buf[aa-base:aa-base+zz].hex(),'instruction':mm+' '+oo,'known_shared_entry':aa in leaders,'status':'Fusion requires complete interior-entry, relocation and flag proof; not approved by adjacency alone.'}
     sites.append(rec)
   if mn=='mov'and dst in aliases:
    try:v=int(src,0)
    except ValueError:v=value(src)
    setvalue(dst,None if overlap else v,a)
   elif mn in ['xor','sub']and dst==src and dst in aliases:setvalue(dst,0,a)
   elif mn in ['add','sub','and','or','xor','shl','sal','shr','sar']and dst in aliases:
    v=value(dst)
    try:q=int(src,0)
    except ValueError:q=value(src)
    out=None
    if v is not None and q is not None:
     if mn=='add':out=v+q
     elif mn=='sub':out=v-q
     elif mn=='and':out=v&q
     elif mn=='or':out=v|q
     elif mn=='xor':out=v^q
     elif mn in ['shl','sal']:out=v<<(q&31)
     elif mn=='shr':out=v>>(q&31)
    setvalue(dst,out,a)
   elif mn in ['inc','dec','neg','not']and dst in aliases:
    v=value(dst);out=None if v is None else v+1 if mn=='inc'else v-1 if mn=='dec'else-v if mn=='neg'else~v;setvalue(dst,out,a)
   elif known:
    i=i or next(md.disasm(raw,a),None)
    if i:kill_written(i)
    else:known.clear()
   if mn=='call'or mn.startswith(('j','loop'))or mn in ['ret','retf','iret','iretd','int','int3','VxDCall']:known.clear();history=[]
   else:history.append({'address':a,'instruction':mn+' '+op,'bytes':raw.hex()})
 return {'sha256':row['sha256'],'format':row['format'],'source':row['path'],'aliases':rr,'code_blocks':block_count,'linear_instructions':instruction_count,'sites':sites,'scope':'Every MUL/IMUL in the declared uncompressed executable blocks under linear decoding; strong NE/LE boundaries are marked separately. Unknown boundaries, indirect entries, compressed/generated code and unsupported containers are not declared exhaustively resolved.'}
started=time.monotonic();reports=[]
for n,(sha,rr)in enumerate(groups.items(),1):
 row=rr[0];cache=O/(sha+'.json')
 if cache.exists():reports.append(json.loads(cache.read_text()));continue
 try:report=scan(row,rr)
 except Exception as exc:report={'sha256':sha,'source':row['path'],'format':row['format'],'error':str(exc),'sites':[]}
 cache.write_text(json.dumps(report,indent=2));reports.append(report)
 if n%100==0:print('multiply inventory',n,'/',len(groups),'seconds',round(time.monotonic()-started),flush=True)
(O/'inventory.json').write_text(json.dumps(reports,indent=2));summary={'unique_modules':len(reports),'mul_imul_sites':sum(len(r['sites'])for r in reports),'constant_sites':sum(s.get('constant')is not None for r in reports for s in r['sites']),'double_width_untouched':sum(s['double_width']for r in reports for s in r['sites']),'errors':sum('error'in r for r in reports),'constant_sources':dict(collections.Counter(s['constant_source']for r in reports for s in r['sites']if s.get('constant')is not None))};(O/'inventory-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
