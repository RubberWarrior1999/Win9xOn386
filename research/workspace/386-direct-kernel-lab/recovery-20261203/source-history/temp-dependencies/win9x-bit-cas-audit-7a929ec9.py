from pathlib import Path
import collections,json,struct,sys
source=Path(__file__).with_name('win9x-zero-cas-audit.py');ns={'__file__':str(source)};exec(source.read_text().split('direct=[];scanned=0')[0],ns);globals().update(ns)
O=P/'bit-cas-review';O.mkdir(exist_ok=True);MASK=0xffffffff
statuses={(r['system'],r['file'],r['location']):r for r in json.loads((P/'indirect-review/site-status.json').read_text())if r['format']=='PE'}
def expr(root,keep=MASK,flip=0):return(root,keep&MASK,flip&MASK)
def symbolic(ins):
 regs={r:expr('entry:'+r)for r in ['eax','ecx','edx','ebx','esi','edi','ebp','esp']};locals={};stack=[];operations=[]
 aliases={r:(r,32,0)for r in regs}
 for full,word,low,high in [('eax','ax','al','ah'),('ecx','cx','cl','ch'),('edx','dx','dl','dh'),('ebx','bx','bl','bh')]:aliases.update({word:(full,16,0),low:(full,8,0),high:(full,8,8)})
 for full,word in [('esi','si'),('edi','di'),('ebp','bp'),('esp','sp')]:aliases[word]=(full,16,0)
 def value(a,i):
  if a.type==capstone.x86.X86_OP_IMM:return expr('constant',0,a.imm)
  if a.type==capstone.x86.X86_OP_REG:
   name=i.reg_name(a.reg);full,width,shift=aliases.get(name,(name,32,0));v=regs.get(full)
   if v is None or width==32:return v
   field=((1<<width)-1)<<shift
   if v[1]&field==0:return expr('constant',0,(v[2]>>shift)&((1<<width)-1))
   return None
  if a.type==capstone.x86.X86_OP_MEM:
   m=a.mem;base=i.reg_name(m.base)
   if base in ['ebp','esp']and not m.index:return locals.get((base,m.disp),expr('uninitialized-local:'+base+':'+str(m.disp)))
   return expr('memory-read@'+hex(i.address)+':'+i.op_str)
  return None
 for i in ins:
  ops=i.operands;mn=i.mnemonic
  if mn=='push'and ops:stack.append(value(ops[0],i));continue
  if mn=='pop'and ops and ops[0].type==capstone.x86.X86_OP_REG:
   name=i.reg_name(ops[0].reg);full,width,shift=aliases.get(name,(name,32,0));regs[full]=stack.pop()if stack and width==32 else None;continue
  if i.group(capstone.CS_GRP_CALL):
   for r in ['eax','ecx','edx']:regs[r]=None
   stack=[];locals={};continue
  dest=i.reg_name(ops[0].reg)if ops and ops[0].type==capstone.x86.X86_OP_REG else None;full,width,shift=aliases.get(dest,(dest,32,0));v=None;handled=False;full_result=False
  if mn=='mov'and len(ops)==2:v=value(ops[1],i);handled=True
  elif mn in ['xor','sub']and len(ops)==2 and dest and ops[1].type==capstone.x86.X86_OP_REG and ops[0].reg==ops[1].reg:v=expr('constant',0,0);handled=True
  elif mn in ['inc','dec','neg','not']and dest:
   cur=value(ops[0],i);handled=True
   if cur and cur[1]==0:
    n=cur[2];v=expr('constant',0,{'inc':n+1,'dec':n-1,'neg':-n,'not':~n}[mn])
   elif mn=='not'and regs.get(full):
    root,keep,flip=regs[full];v=expr(root,keep,flip^(((1<<width)-1)<<shift));full_result=True
  elif mn in ['and','or','xor','bts','btr','btc']and len(ops)==2:
   rhs=value(ops[1],i);imm=rhs[2]if rhs and rhs[1]==0 else None
   v=regs.get(full)if dest else value(ops[0],i);handled=True;full_result=bool(dest)
   if imm is None:v=None
   if v:
    root,keep,flip=v;field=((1<<width)-1)<<shift
    if mn in ['bts','btr','btc']:imm=1<<((imm&(width-1))+shift)
    elif mn=='and':imm=(MASK^field)|((imm<<shift)&field)
    else:imm=(imm<<shift)&field
    op={'bts':'or','btr':'and','btc':'xor'}.get(mn,mn)
    if mn=='btr':imm=MASK^imm
    if op=='and':keep&=imm;flip&=imm
    elif op=='or':keep&=MASK^imm;flip|=imm
    else:flip^=imm
    v=expr(root,keep,flip)
   operations.append({'rva':hex(i.address),'instruction':mn+' '+i.op_str,'destination':dest,'expression':v})
  if handled:
   if dest:
    if width==32 or full_result:regs[full]=v
    elif v and v[1]==0 and regs.get(full):
     root,keep,flip=regs[full];field=((1<<width)-1)<<shift;regs[full]=expr(root,keep&~field,(flip&~field)|((v[2]<<shift)&field))
    else:regs[full]=None
   elif ops[0].type==capstone.x86.X86_OP_MEM:
    m=ops[0].mem;base=i.reg_name(m.base)
    if base in ['ebp','esp']and not m.index:locals[(base,m.disp)]=v
  else:
   for reg in i.regs_access()[1]:
    name=i.reg_name(reg)
    parent=aliases.get(name,(name,32,0))[0]
    if parent in regs:regs[parent]=None
 return regs,locals,stack,operations
def relation(expected,desired):
 if not expected or not desired or expected[0]!=desired[0]or expected[0]=='constant'or expected[1:]!=(MASK,0):return None
 root,k,f=desired;changed=(MASK^k)|f
 if changed and changed&(changed-1)==0:
  bit=changed.bit_length()-1
  op='BTC'if k==MASK else'BTS'if f&changed else'BTR'
  return {'operation':'LOCK '+op,'bit':bit,'expected_root':expected[0],'note':'Value relation only. Retry guards, address identity, other live values and flags must also be proved.'}
 if changed:return {'operation':'multi-bit or compound mask','changed_mask':hex(changed),'bit_count':changed.bit_count(),'expected_root':expected[0]}
 return None
def after(p,at,n=100):return[{'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'bytes':bytes(i.bytes).hex()}for i in list(MD.disasm(p.get_data(at,n),at))[:24]]
inline=[];examined=0;data_skipped=0
for row in raw:
 p=pefile.PE(row['source']);filecache=cache/(row['sha256']+'.pickle');seen=__import__('pickle').loads(filecache.read_bytes())['seen']if filecache.exists()else None
 for site in row['sites']:
  if site['classification'].startswith(('relocation','declared')):continue
  status=statuses.get((row['system'],row['file'],site['rva']),{}).get('status','')
  if status.startswith('data:')or 'inside another decoded instruction'in status or 'inside another reachable instruction operand'in status:data_skipped+=1;continue
  examined+=1;at=int(site['rva'],0);i=next(MD.disasm(p.get_data(at,15),at),None)
  if not i or len(i.operands)!=2 or i.operands[1].type!=capstone.x86.X86_OP_REG:continue
  ins,evidence=prior(p,at,seen);regs,locals,stack,ops=symbolic(ins);desired=i.reg_name(i.operands[1].reg);rel=relation(regs.get('eax'),regs.get(desired));lp=loop_for(p,at,i.size)
  if rel or ops and lp:inline.append({'system':row['system'],'file':row['file'],'source':row['source'],'sha256':row['sha256'],'site':site['rva'],'instruction':i.mnemonic+' '+i.op_str,'status':status,'evidence':evidence,'relation':rel,'expected_expression':regs.get('eax'),'desired_expression':regs.get(desired),'bit_operations':ops,'loop':lp,'following':after(p,at+i.size)})
callout=[];allcalls=[]
for c in json.loads((P/'user-cas-review/CAS-callers.json').read_text()):allcalls.append(('user stdcall',c))
for c in json.loads((P/'zero-cas-review/kernel-CompareExchange-calls.json').read_text()):allcalls.append(('kernel fastcall candidate',c))
for convention,c in allcalls:
 row=next(r for r in inventory if r['system']==c['system']and r['name']==c['file']and r['sha256']==c.get('source_sha256'));p=pefile.PE(row['path']);at=int(c['call_rva'],0);filecache=cache/(row['sha256']+'.pickle');seen=__import__('pickle').loads(filecache.read_bytes())['seen']if filecache.exists()else None;ins,evidence=prior(p,at,seen);regs,locs,stack,ops=symbolic(ins)
 if convention=='user stdcall':desired=stack[-2]if len(stack)>=3 else None;expected=stack[-3]if len(stack)>=3 else None
 else:desired=regs.get('edx');expected=stack[-1]if stack else None
 rel=relation(expected,desired)
 if rel or ops and c['loop']:callout.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],'site':hex(at),'API':c.get('API',c.get('target')),'convention':convention,'relation':rel,'expected_expression':expected,'desired_expression':desired,'bit_operations':ops,'loop':c['loop'],'following':after(p,at+(5 if p.get_data(at,1)==b'\xe8'else 6)),'evidence':evidence})
segmented=[]
for row in inventory:
 ss=[s for s in row.get('sites',[])if'cmpxchg'in s['instruction']]
 if not ss or row['format']=='PE'and Path(row['name']).suffix.lower()not in ['.sys','.mpd','.pdr','.vxd']:continue
 if row['format']=='PE':p=pefile.PE(row['path']);blocks=None
 else:
  fs=Path(__file__).with_name('win9x-full-instruction-audit.py');n={'__file__':str(fs)};exec(fs.read_text().split('all_rows=[];cab_reports=[];catalog=[]')[0],n);fmt,bb=n['blocks'](Path(row['path']).read_bytes());blocks={label:(buf,mode,base)for label,base,buf,mode in bb}
 for site in ss:
  if blocks:
   buf,mode,base=blocks[site['block']]
   if mode!=32:continue
   class Proxy:
    def get_data(self,a,n):return buf[a-base:a-base+n]
   p=Proxy()
  at=int(site['address'],0);i=next(MD.disasm(p.get_data(at,15),at),None)
  if not i or len(i.operands)!=2 or i.operands[1].type!=capstone.x86.X86_OP_REG:continue
  ins,evidence=prior(p,at);regs,locs,stack,ops=symbolic(ins);desired=i.reg_name(i.operands[1].reg);rel=relation(regs.get('eax'),regs.get(desired));lp=loop_for(p,at,i.size)
  if rel or ops and lp:segmented.append({'system':row['system'],'file':row['name'],'format':row['format'],'source':row['path'],'sha256':row['sha256'],'block':site.get('block'),'site':site['address'],'instruction':site['instruction'],'relation':rel,'expected_expression':regs.get('eax'),'desired_expression':regs.get(desired),'bit_operations':ops,'loop':lp,'following':after(p,at+i.size),'evidence':evidence})
(O/'user-inline.json').write_text(json.dumps(inline,indent=2));(O/'helper-calls.json').write_text(json.dumps(callout,indent=2));(O/'kernel-segmented.json').write_text(json.dumps(segmented,indent=2));summary={'user_PE_sites_remaining_after_data_operand_exclusion':examined,'data_or_operand_matches_skipped':data_skipped,'user_inline_bit_contexts':len(inline),'helper_call_bit_contexts':len(callout),'kernel_segmented_bit_contexts':len(segmented),'single_bit_relations':sum(bool(x['relation']and x['relation']['operation'].startswith('LOCK '))for x in inline+callout+segmented),'scope':'Symbolic affine bit-mask relation plus bounded retry/context scan. A bit relation or first bit test alone is not a semantic-equivalence proof.'};(O/'scan-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
