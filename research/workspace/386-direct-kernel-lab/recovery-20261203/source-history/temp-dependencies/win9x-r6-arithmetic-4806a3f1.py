from pathlib import Path
import sys,json,collections,hashlib,struct,pickle,bisect,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/arithmetic';O.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
C=capstone.x86;md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True
lite=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());groups=collections.defaultdict(list)
for r in rows:
 if r['format']=='PE':groups[r['sha256']].append(r)
priority={'glu32.dll','opengl32.dll','gdi32.dll','kernel32.dll','user32.dll','ddraw.dll','d3dim.dll','d3drm.dll','msvfw32.dll','msvidc32.dll','quartz.dll','winmm.dll','icm32.dll'}
groups=dict(sorted(groups.items(),key=lambda item:(not any(r['name'].lower()in priority for r in item[1]),list(groups).index(item[0]))))
flags=['CF','PF','AF','ZF','SF','OF'];ALL=63
def effects(i):
 read=kill=0
 for bit,name in enumerate(flags):
  for what in ['TEST','PRIOR']:
   if i.eflags&getattr(C,'X86_EFLAGS_'+what+'_'+name,0):read|=1<<bit
  for what in ['MODIFY','RESET','SET']:
   if i.eflags&getattr(C,'X86_EFLAGS_'+what+'_'+name,0):kill|=1<<bit
 # Explicit conservative consumers, including historical BCD instructions.
 if i.mnemonic in ['pushf','pushfd','lahf','aaa','aas','daa','das','int','int3','into']:read|=ALL
 if i.mnemonic in ['sahf']:kill|=31
 if i.mnemonic in ['popf','popfd']:kill|=ALL
 return read,kill
def replacement(i):
 raw=bytes(i.bytes);ops=i.operands
 if i.mnemonic in ['shl','sal'] and len(ops)==2 and ops[0].type==C.X86_OP_REG and ops[1].type==C.X86_OP_IMM and ops[1].imm==1:
  prefix=b'\x66' if raw.startswith(b'\x66') else b'';core=raw[len(prefix):]
  if len(core)==2 and core[0]in [0xd0,0xd1] and core[1]&0xf8==0xe0:
   n=core[1]&7
   if i.reg_name(ops[0].reg)not in ['esp','sp']:
    return prefix+bytes([0 if core[0]==0xd0 else 1,0xc0|(n<<3)|n]),4,'SHL1_ADD',1
 if i.mnemonic=='imul' and len(ops)==3 and ops[0].type==C.X86_OP_REG and ops[1].type==C.X86_OP_REG and ops[2].type==C.X86_OP_IMM and ops[2].imm in [2,3,5,9] and len(raw)==3 and raw[0]==0x6b:
  src=raw[1]&7;dest=(raw[1]>>3)&7;n=ops[2].imm
  if src not in [4,5]:
   scale={2:0,3:1,5:2,9:3}[n];code=bytes([0x8d,(dest<<3)|4,(scale<<6)|(src<<3)|src])
   return code,ALL,'IMUL_LEA',8 if n==9 else 7
 if i.mnemonic=='imul' and len(ops)==3 and ops[0].type==C.X86_OP_REG and ops[1].type==C.X86_OP_REG and ops[0].reg==ops[1].reg and ops[2].type==C.X86_OP_IMM and ops[2].imm in [2,4,8]:
  prefix=b'\x66'if raw.startswith(b'\x66')else b'';core=raw[len(prefix):]
  if len(core)==3 and core[0]==0x6b:
   reg=(core[1]>>3)&7
   return prefix+bytes([0xc1,0xe0|reg,{2:1,4:2,8:3}[ops[2].imm]]),ALL,'IMUL_SHL',6
 if i.mnemonic=='imul' and len(ops)==3 and ops[0].type==C.X86_OP_REG and ops[1].type==C.X86_OP_REG and ops[2].type==C.X86_OP_IMM and len(raw)==6 and raw[0]==0x69:
  src=raw[1]&7;dst=(raw[1]>>3)&7;n=ops[2].imm
  if n==4:
   code=bytes([0x89,0xc0|(src<<3)|dst,0xd1,0xe0|dst,0xd1,0xe0|dst])
   return code,ALL,'IMUL_MOV_SHL_SHL',1
  if n==8 and src not in [4,5]:
   code=bytes([0x8d,(dst<<3)|4,(src<<3)|src,0xc1,0xe0|dst,2])
   return code,ALL,'IMUL_LEA_SHL',4
 # C1 register shift by exactly one: LEA reg,[reg+reg], same 3-byte footprint.
 if i.mnemonic in ['shl','sal'] and len(raw)==3 and raw[0]==0xc1 and raw[1]&0xf8==0xe0 and raw[2]==1:
  src=raw[1]&7
  if src not in [4,5]:return bytes([0x8d,(src<<3)|4,(src<<3)|src]),ALL,'SHL1_LEA',1
 return None
reports=[];started=time.monotonic()
for number,(sha,rr) in enumerate(groups.items(),1):
 cache=O/(sha+'.json')
 if cache.exists():
  try:reports.append(json.loads(cache.read_text()));continue
  except json.JSONDecodeError:cache.rename(cache.with_suffix('.incomplete'))
 row=rr[0]
 try:
  p=pefile.PE(row['path'],fast_load=True);p.parse_data_directories(directories=[0,5]);image=p.get_memory_mapped_image();base=p.OPTIONAL_HEADER.ImageBase
  if p.FILE_HEADER.Machine!=0x14c:continue
  ranges=[(s.VirtualAddress,s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData))for s in p.sections if s.Characteristics&0x20000000]
  inside=lambda at:any(a<=at<z for a,z in ranges)
  seeds={p.OPTIONAL_HEADER.AddressOfEntryPoint};seeds.update(e.address for e in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if not e.forwarder)
  seen={};work=list(seeds);budget=False
  while work:
   at=work.pop()
   while inside(at)and at not in seen:
    if len(seen)>2000000:budget=True;break
    end=min(z for a,z in ranges if a<=at<z);progress=False
    for a,size,mn,op in lite.disasm_lite(image[at:min(end,at+128)],at):
     if a in seen:break
     progress=True;seen[a]=(size,mn,op);at=a+size
     if mn in ['call','jmp']or mn.startswith(('j','loop')):
      if op.startswith('0x'):
       try:d=int(op,16)
       except ValueError:d=-1
       if inside(d):work.append(d)
      if mn=='jmp':break
     if mn in ['ret','retf','iret','iretd','ud2','hlt','int3']:break
    else:
     if progress:continue
    break
  reloc={}
  for block in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[]):
   for e in block.entries:
    if e.type:reloc[e.rva]=4 if e.type==3 else 2
  order=sorted(seen);decoded={};proof_cache={};effect_cache={}
  def ins(a):
   if a not in seen:return None
   if a not in decoded:decoded[a]=next(md.disasm(image[a:a+15],a),None)
   return decoded[a]
  def proof(start,mask):
   if(start,mask)in proof_cache:return proof_cache[start,mask]
   deadline=time.monotonic()+.05
   pending=[(start,mask)];visited=set();kills=[]
   while pending:
    a,m=pending.pop()
    if(a,m)in visited:continue
    visited.add((a,m))
    if(a,m)in proof_cache and proof_cache[a,m]['safe']:continue
    if len(visited)>512 or time.monotonic()>deadline:return {'safe':False,'reason':'proof budget; unresolved, not unsafe'}
    i=ins(a)
    if i is None:return {'safe':False,'reason':'unconfirmed successor','at':hex(a)}
    if a not in effect_cache:effect_cache[a]=effects(i)
    reads,killed=effect_cache[a]
    if reads&m:return {'safe':False,'reason':'flag observed before overwrite','at':hex(a),'instruction':i.mnemonic+' '+i.op_str,'mask':m&reads}
    m&=~killed
    if not m:kills.append(hex(a));continue
    if i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_RET)or i.mnemonic in ['retf','iret','iretd','hlt','ud2','int','int3']:
     return {'safe':False,'reason':'flags live at call/return/unknown transfer','at':hex(a),'instruction':i.mnemonic+' '+i.op_str}
    targets=[a+i.size]
    if i.group(capstone.CS_GRP_JUMP):
     if not i.operands or i.operands[0].type!=C.X86_OP_IMM:return {'safe':False,'reason':'indirect jump','at':hex(a)}
     targets=[i.operands[0].imm]+([]if i.mnemonic=='jmp'else targets)
    pending.extend((d,m)for d in targets)
   result={'safe':True,'states':len(visited),'defined_flag_kills':kills}
   for state in visited:proof_cache[state]={'safe':True,'reason':'memoized proved suffix'}
   return result
  candidates=[]
  for a,(size,mn,op)in seen.items():
   if mn not in ['shl','sal','imul']:continue
   i=ins(a);rep=replacement(i)
   if not rep:continue
   new,mask,kind,saving=rep
   q={'rva':a,'file_offset':p.get_offset_from_rva(a),'bytes':bytes(i.bytes).hex(),'instruction':mn+' '+op,'replacement':new.hex(),'kind':kind,'theoretical_386_clocks_saved':saving,'register':i.reg_name(i.operands[0].reg),'width':i.operands[0].size*8}
   overlaps=[x for x,w in reloc.items()if x<a+size and a<x+w]
   ix=bisect.bisect_right(order,a);inside_entry=ix<len(order)and order[ix]<a+size
   if overlaps or inside_entry:q.update(safe=False,reason='relocation or overlapping instruction boundary')
   else:q.update(proof=proof(a+size,mask));q['safe']=q['proof']['safe']
   ni=list(md.disasm(new,a));q['replacement_instruction']='; '.join(x.mnemonic+' '+x.op_str for x in ni)
   assert sum(x.size for x in ni)==i.size
   candidates.append(q)
  report={'sha256':sha,'source':row['path'],'aliases':[{'system':r['system'],'name':r['name'],'source':r['path'],'source_cab':r['source_cab']}for r in rr],'format':'PE','decoded_boundaries':len(seen),'scope':'Entry/export and direct transfers only; indirect targets not inferred as code. All flag proof successors must be established boundaries.','budget_exhausted':budget,'sites':candidates}
  cache.write_text(json.dumps(report,indent=2));reports.append(report)
 except Exception as exc:
  report={'sha256':sha,'source':row['path'],'error':str(exc),'sites':[]};cache.write_text(json.dumps(report,indent=2));reports.append(report)
 if number%100==0:print('PE',number,'/',len(groups),'elapsed',round(time.monotonic()-started),'safe',sum(s['safe']for r in reports for s in r['sites']),flush=True)
(O/'PE-review.json').write_text(json.dumps(reports,indent=2))
summary={'unique_PE_modules_reviewed':len(reports),'candidate_sites_unique':sum(len(r['sites'])for r in reports),'safe_sites_unique':sum(s['safe']for r in reports for s in r['sites']),'safe_by_kind':dict(collections.Counter(s['kind']for r in reports for s in r['sites']if s['safe'])),'errors':sum('error'in r for r in reports),'not_yet_benchmark_validated':True}
(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
