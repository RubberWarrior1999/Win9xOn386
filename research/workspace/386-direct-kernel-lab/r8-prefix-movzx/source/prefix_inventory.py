"""Source-level prefix inventory. No OS binary mutation or automatic approval."""
from pathlib import Path
import sys,json,types,collections,time,hashlib,pickle,functools,gzip
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx';O.mkdir(exist_ok=True)
reader=types.ModuleType('reader');exec((P/'r6/source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__)
sys.path.insert(0,str(R/'nt4-386-audit/tools/python'));import keystone
C=reader.capstone.x86;eq=types.ModuleType('eq');exec((P/'r6/source/win9x-equivalent-encodings.py').read_text(),eq.__dict__)
FULL=0xffffffff;LEGACY={0x26,0x2e,0x36,0x3e,0x64,0x65,0x66,0x67,0xf0,0xf2,0xf3}
K=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
@functools.lru_cache(maxsize=60000)
def detail(raw,mode):
 # None of the synthesized alternatives has an EIP-relative operand. The
 # source address and control targets are retained by disasm_lite separately.
 return next(reader.details[mode].disasm(raw,0),None)
def lite(block,fmt):
 buf=block['buffer'];base=block['base'];cursor=0
 while cursor<len(buf):
  restarted=False
  for a,n,m,op in reader.mds[block['mode']].disasm_lite(buf[cursor:],base+cursor):
   if fmt in['LE','W3']and buf[a-base:a-base+2]==b'\xcd\x20'and a-base+6<=len(buf):
    yield a,6,'VxDCall','inline service DWORD';cursor=a-base+6;restarted=True;break
   yield a,n,m,op;cursor=a-base+n
  if not restarted:break
def bounds(facts,reg):
 p,w,s=reader.aliases[reg];mask,val=facts.get(p,(0,0));mask=(mask>>s)&((1<<w)-1);val=(val>>s)&mask;return mask,val,val|(((1<<w)-1)^mask)
def assign(facts,reg,mask,val):
 p,w,s=reader.aliases[reg];field=((1<<w)-1)<<s;om,ov=facts.get(p,(0,0));nm=(om&~field)|((mask<<s)&field);nv=(ov&~field)|((val<<s)&field)
 if nm:facts[p]=(nm,nv)
 else:facts.pop(p,None)
def update(facts,i):
 m=i.mnemonic;ops=i.operands;dst=i.reg_name(ops[0].reg)if ops and ops[0].type==C.X86_OP_REG else None
 if dst not in reader.aliases:
  for reg in i.regs_access()[1]:
   name=i.reg_name(reg)
   if name in reader.aliases:assign(facts,name,0,0)
  return
 p,w,shift=reader.aliases[dst];full=(1<<w)-1;mask,lo,hi=bounds(facts,dst);val=lo
 if m=='mov'and len(ops)==2:
  if ops[1].type==C.X86_OP_IMM:assign(facts,dst,full,ops[1].imm&full);return
  if ops[1].type==C.X86_OP_REG:
   src=i.reg_name(ops[1].reg)
   if src in reader.aliases:sm,sv,_=bounds(facts,src);assign(facts,dst,sm,sv);return
 if m in['movzx','movsx']and len(ops)==2:
  width=ops[1].size*8;low=(1<<width)-1;sm=sv=0
  if ops[1].type==C.X86_OP_REG:
   src=i.reg_name(ops[1].reg)
   if src in reader.aliases:sm,sv,_=bounds(facts,src)
  if m=='movzx':sm|=full^low
  elif sm&(1<<(width-1)):
   sm|=full^low
   if sv&(1<<(width-1)):sv|=full^low
  assign(facts,dst,sm,sv);return
 if m in['xor','sub']and len(ops)==2 and ops[1].type==C.X86_OP_REG and ops[0].reg==ops[1].reg:assign(facts,dst,full,0);return
 if m in['and','or','xor']and len(ops)==2 and ops[1].type==C.X86_OP_IMM:
  k=ops[1].imm&full
  if m=='and':assign(facts,dst,(mask&k)|(full^k),val&k)
  elif m=='or':assign(facts,dst,mask|k,val|k)
  else:assign(facts,dst,mask,val^k&mask)
  return
 if m=='not':assign(facts,dst,mask,(~val)&mask&full);return
 if m in['shl','sal','shr','sar']and len(ops)==2 and ops[1].type==C.X86_OP_IMM:
  n=ops[1].imm&31
  if not n:return
  if m in['shl','sal']:assign(facts,dst,((mask<<n)|((1<<n)-1))&full,(val<<n)&full)
  elif m=='shr':assign(facts,dst,(mask>>n)|(full^((1<<max(0,w-n))-1)),val>>n)
  else:assign(facts,dst,0,0)
  return
 if m in['inc','dec','add','sub']:
  k=1 if m=='inc'else-1 if m=='dec'else ops[1].imm if len(ops)==2 and ops[1].type==C.X86_OP_IMM else None
  if m=='sub'and k is not None:k=-k
  if k is not None and mask==full:assign(facts,dst,full,(val+k)&full);return
 # Only instructions reported to write a GPR invalidate it. TEST/CMP do not.
 for reg in i.regs_access()[1]:
  name=i.reg_name(reg)
  if name in reader.aliases:assign(facts,name,0,0)
def quick_update(facts,m,op):
 parts=op.split(', ');dst=parts[0]if parts else''
 if m in['cmp','test','clc','stc','cmc','cld','std','nop']:return True
 if m=='push'and' esp'not in facts and'esp'not in facts:return True
 if dst not in reader.aliases:return False
 p,w,s=reader.aliases[dst];full=(1<<w)-1;src=parts[1]if len(parts)>1 else''
 if m=='mov':
  if src in reader.aliases:mask,val,_=bounds(facts,src);assign(facts,dst,mask,val)
  else:
   try:value=int(src,0);assign(facts,dst,full,value&full)
   except ValueError:assign(facts,dst,0,0)
  return True
 if m in['xor','sub']and src==dst:assign(facts,dst,full,0);return True
 if m in['and','or','xor']:
  try:k=int(src,0)&full
  except ValueError:assign(facts,dst,0,0);return True
  mask,val,_=bounds(facts,dst)
  if m=='and':assign(facts,dst,(mask&k)|(full^k),val&k)
  elif m=='or':assign(facts,dst,mask|k,val|k)
  else:assign(facts,dst,mask,(val^k)&mask)
  return True
 if m in['lea','pop','seta','setae','setb','setbe','sete','setne','setg','setge','setl','setle','seto','setno','sets','setns','setp','setnp']:assign(facts,dst,0,0);return True
 return False
def candidate(i,block,facts,history,truncated):
 raw=bytes(i.bytes);m=i.mnemonic;ops=i.operands
 if block['mode']!=32 or not ops or ops[0].type!=C.X86_OP_REG or ops[0].size!=2:return []
 dst=i.reg_name(ops[0].reg)
 if dst not in reader.aliases:return []
 parent=reader.aliases[dst][0];fm,fv=facts.get(parent,(0,0));upperzero=fm&0xffff0000==0xffff0000 and fv&0xffff0000==0;lowmask,lowmin,lowmax=bounds(facts,dst);out=[]
 prefixes=[];at=0
 while at<len(raw)and raw[at]in LEGACY:prefixes.append(raw[at]);at+=1
 if prefixes.count(0x66)!=1 or 0xf0 in prefixes or any(p in prefixes for p in[0xf2,0xf3]):return []
 pre=bytes(p for p in prefixes if p!=0x66)
 def add(new,kind,condition,extra=None):
  ni=list(reader.details[32].disasm(new,i.address))
  if len(ni)!=1 or ni[0].size!=len(new)or 0x66 in ni[0].prefix:return
  out.append({'kind':kind,'replacement':new.hex(),'replacement_instruction':ni[0].mnemonic+' '+ni[0].op_str,'same_individual_instruction_size':len(new)==len(raw),'bytes_recoverable':len(raw)-len(new),'precondition':condition,'full_register_known_mask':fm,'full_register_known_value':fv,'low_min':lowmin,'low_max':lowmax,'history':history[-24:],'history_truncated':truncated or len(history)>24,'flags':'Unchanged by both operations'if kind.startswith(('MOV','LEA'))else'All defined flags require an independent width-sensitive proof; no dead-flag shortcut','extra':extra})
 if m=='mov'and len(ops)==2 and ops[1].size==2 and upperzero and raw[at]in[0x89,0x8b]and i.modrm_offset:
  modrm=raw[i.modrm_offset];suffix=raw[i.modrm_offset:]
  if raw[at]==0x89:
   if ops[1].type!=C.X86_OP_REG:return []
   modrm=0xc0|((modrm&7)<<3)|((modrm>>3)&7);suffix=bytes([modrm])
  if ops[1].type in[C.X86_OP_MEM,C.X86_OP_REG]:add(pre+b'\x0f\xb7'+suffix,'MOVZX-memory'if ops[1].type==C.X86_OP_MEM else'MOVZX-register','Destination upper 16 bits zero on this local flow; retain the same 16-bit source and all 0x67/segment prefixes.',{'memory_read_bytes':2 if ops[1].type==C.X86_OP_MEM else 0,'address_size':i.addr_size*8,'segment':i.reg_name(ops[1].mem.segment)if ops[1].type==C.X86_OP_MEM else None})
 if m=='mov'and len(ops)==2 and ops[1].type==C.X86_OP_REG and raw[at]in[0x89,0x8b]and i.modrm_offset:
  src=i.reg_name(ops[1].reg)
  if src in reader.aliases:
   sm,sv,_=bounds(facts,src);signknown=bool(sm&0x8000);sign=bool(sv&0x8000);uppermask=0xffff0000
   if signknown and fm&uppermask==uppermask and fv&uppermask==(uppermask if sign else 0):
    modrm=raw[i.modrm_offset]
    if raw[at]==0x89:modrm=0xc0|((modrm&7)<<3)|((modrm>>3)&7)
    add(pre+b'\x0f\xbf'+bytes([modrm]),'MOVSX-register','Source sign bit is known; destination upper half equals its sign extension.',{'source_known_mask':sm,'source_known_value':sv})
 if m in['inc','dec']and upperzero and len(raw)==2 and raw[0]==0x66:
  safe=lowmax<0x7fff if m=='inc'else lowmin>=1 and lowmax<=0x7fff
  if safe:
   num=raw[1]&7;add(bytes([0xff,0xc0|((1 if m=='dec'else 0)<<3)|num]),'WIDEN-'+m.upper(),'Upper half zero; result stays within nonnegative signed 16-bit range; CF is preserved by both INC/DEC.')
 if m in['rol','ror']and len(ops)==2 and ops[1].type==C.X86_OP_IMM and ops[1].imm==1 and upperzero and raw[at]==0xd1 and len(raw)==3:
  safe=lowmax<=0x3fff if m=='rol'else lowmax<=0x7fff and lowmask&1 and not lowmin&1
  if safe:add(b'\xc1'+raw[-1:]+b'\x01','WIDEN-'+m.upper(),'Upper half zero and constrained low range; count is exactly one, preserving defined CF/OF and all other EFLAGS.')
 if m=='lea'and upperzero and len(ops)==2:
  mem=ops[1].mem
  if mem.base and not mem.index and mem.disp==0 and len(raw)==3 and i.addr_size==4:
   src=i.reg_name(mem.base)
   if src in reader.aliases:
    regcode=(raw[i.modrm_offset]>>3)&7;srcnum=['eax','ecx','edx','ebx','esp','ebp','esi','edi'].index(src);add(b'\x0f\xb7'+bytes([0xc0|(regcode<<3)|srcnum]),'LEA-to-MOVZX','LEA truncates the source base to 16 bits; upper destination was zero. Neither operation reads memory.')
  maximum=minimum=mem.disp;known=True
  for reg,scale in[(mem.base,1),(mem.index,mem.scale)]:
   if reg:
    name=i.reg_name(reg)
    if name not in reader.aliases:known=False;break
    _,a,z=bounds(facts,name);minimum+=a*scale;maximum+=z*scale
  if known and 0<=minimum<=maximum<=0xffff:
   wide=pre+raw[at:]
   for enc in eq.encodings(wide,reader.details[32]):
    if enc['length']==len(raw):add(bytes.fromhex(enc['bytes']),'LEA-widen-exact','Upper destination zero and effective offset within 0..65535; no memory read.',{'encoding_basis':enc['basis']});break
 return out
def main():
 dest=O/'prefix-inventory';dest.mkdir(exist_ok=True);tot=collections.Counter();start=time.monotonic();modules=0
 for sha,aliases in reader.groups.items():
  out=dest/(sha+'.json')
  if out.exists():
   try:r=json.loads(out.read_text())
   except json.JSONDecodeError:out.rename(out.with_suffix('.interrupted-json'));r=None
   if r is not None:tot.update(r['counts']);modules+=1;continue
  row=aliases[0];data=Path(row['path']).read_bytes();assert hashlib.sha256(data).hexdigest()==sha;counts=collections.Counter();records=[];candidates=[]
  try:
   for block in reader.blocks(row,data):
    seq=list(lite(block,row['format']));leaders={block['base']}
    for a,n,m,op in seq:
     if m.startswith(('j','loop'))or m in['call','lcall']:
      try:leaders.add(int(op,0))
      except ValueError:pass
      leaders.add(a+n)
    facts={};history=[];previous=None
    for a,n,m,op in seq:
     if a in leaders or a!=previous:facts={};history=[]
     raw=block['buffer'][a-block['base']:a-block['base']+n];previous=a+n;counts['decoded_instructions']+=1;pref=[]
     for byte in raw:
      if byte not in LEGACY:break
      pref.append(byte)
     i=None
     if 0x66 in pref:
      i=detail(raw,block['mode'])
      if i:
       kind='operand-override'if i.prefix[2]==0x66 else'mandatory-or-other-prefix';counts['prefix_66_instructions']+=1;counts['default_'+str(block['mode'])]+=1;counts['mnemonic_'+m]+=1
       rec={'block':block['label'],'address':a,'bytes':raw.hex(),'instruction':m+' '+op,'default_operand_bits':block['mode'],'effective_operand_bits':32 if block['mode']==16 else 16,'address_bits':i.addr_size*8,'has_address_override_67':0x67 in pref,'classification':kind,'register_reads':[i.reg_name(r)for r in i.regs_access()[0]],'register_writes':[i.reg_name(r)for r in i.regs_access()[1]],'strong_boundary':block['strong']is not None and a in block['strong'],'fixup_overlap':any(t in block['covered']for t in range(a,a+n))}
       alts=candidate(i,block,facts,history,len(history)>24)
       for alt in alts:
        alt={**rec,**alt,'decision':'Local dataflow candidate only; no approval until pointwise EFLAGS/exception and complete entry analysis.'};candidates.append(alt);counts['candidate_'+alt['kind']]+=1;counts['candidate_alternatives']+=1
       records.append(rec)
     # Keep bounded histories, with conservative register writes and explicit
     # control-transfer resets. This is local flow, not a dominance certificate.
     if m in['.byte','VxDCall']or m.startswith(('j','loop'))or m in['call','lcall','ret','retf','iret','iretd','int','int3']:
      facts={};history=[];continue
     if facts or m in['mov','movzx','movsx','xor','sub','and']:
      if not quick_update(facts,m,op):
       i=i or detail(raw,block['mode'])
       if i:update(facts,i)
       else:facts={}
     history.append({'address':a,'bytes':raw.hex(),'instruction':m+' '+op})
   r={'sha256':sha,'source':row['path'],'aliases':aliases,'counts':dict(counts),'prefixes':records,'candidates':candidates,'scope':'Declared code linear decode with VxD INT20 service DWORDs skipped. Local known-bit propagation resets at direct-transfer leaders; indirect entries and data/code boundaries remain unproved. Default 16/32 and address 67 are distinct; no binary changed.'}
  except Exception as e:r={'sha256':sha,'source':row['path'],'aliases':aliases,'counts':dict(counts),'prefixes':records,'candidates':candidates,'error':repr(e)}
  prefixpath=dest/(sha+'.prefixes.jsonl.gz')
  with gzip.open(prefixpath,'wt',encoding='utf-8',compresslevel=3)as stream:
   for row in r.pop('prefixes'):stream.write(json.dumps(row,separators=(',',':'))+'\n')
  r['prefix_record_file']=prefixpath.name;r['decode_cache_uses_address_zero_for_non_relative_prefix_operands']=True
  out.write_text(json.dumps(r,indent=2));tot.update(counts);modules+=1
  if modules%100==0:print('Prefix modules',modules,'/',len(reader.groups),'66',tot['prefix_66_instructions'],'candidates',tot['candidate_alternatives'],'seconds',round(time.monotonic()-start),flush=True)
 summary={'modules':modules,'counts':dict(tot),'binary_changes_applied':0,'scope':'Raw declared-code prefixes and local-flow candidates, not confirmed executed instructions or all-entry proofs.'};(O/'prefix-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
if __name__=='__main__':main()
