from pathlib import Path
import collections,importlib.util,json,pickle,re,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'zero-cas-review';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
source=Path(__file__).with_name('win9x-user-cas-audit.py');ns={'__file__':str(source)};exec(source.read_text().split('out=[];helpers=[];callers=[];checked=0')[0],ns);loop_for=ns['loop_for']
inventory=json.loads((P/'full-audit/instruction-candidates.json').read_text());raw=json.loads((P/'user-cas-review/raw-user-CMPXCHG.json').read_text());calls=json.loads((P/'user-cas-review/CAS-callers.json').read_text());cache=Path(r'C:\Users\user\AppData\Local\Temp\win9x-indirect-cache')
def constants(ins):
 regs={};memory={};stack=[];proof={}
 def val(a,i):
  if a.type==capstone.x86.X86_OP_IMM:return a.imm&0xffffffff
  if a.type==capstone.x86.X86_OP_REG:return regs.get(i.reg_name(a.reg))
  if a.type==capstone.x86.X86_OP_MEM and i.reg_name(a.mem.base)in ['ebp','esp']and not a.mem.index:return memory.get((i.reg_name(a.mem.base),a.mem.disp))
  return None
 for i in ins:
  ops=i.operands;v=None;dest=None
  if i.mnemonic=='push'and ops:stack.append({'value':val(ops[0],i),'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str});continue
  if i.group(capstone.CS_GRP_CALL):
   for r in ['eax','ecx','edx']:regs.pop(r,None)
   stack=[];memory={};continue
  if i.mnemonic=='pop'and ops:
   if ops[0].type==capstone.x86.X86_OP_REG:regs[i.reg_name(ops[0].reg)]=stack.pop()['value']if stack else None
   continue
  if ops and ops[0].type==capstone.x86.X86_OP_REG:dest=i.reg_name(ops[0].reg)
  known_before=regs.get(dest)if dest else None
  if dest and i.mnemonic in ['inc','dec','not','neg']:
   if known_before is None:regs.pop(dest,None)
   else:
    v={'inc':known_before+1,'dec':known_before-1,'not':~known_before,'neg':-known_before}[i.mnemonic]&0xffffffff;regs[dest]=v;proof[dest]={'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str,'constant':v}
  elif dest and i.mnemonic not in ['xor','sub','mov','and','or','add','cmp','test']:regs.pop(dest,None)
  if len(ops)==2:
   if i.mnemonic in ['xor','sub']and dest and ops[1].type==capstone.x86.X86_OP_REG and ops[0].reg==ops[1].reg:v=0
   elif i.mnemonic=='mov':v=val(ops[1],i)
   elif i.mnemonic=='and'and ops[1].type==capstone.x86.X86_OP_IMM and ops[1].imm==0:v=0
   elif i.mnemonic=='or'and ops[1].type==capstone.x86.X86_OP_IMM and ops[1].imm&0xffffffff==0xffffffff:v=0xffffffff
   elif i.mnemonic in ['add','sub','and','or','xor']and dest and known_before is not None and (rhs:=val(ops[1],i))is not None:
    v={'add':known_before+rhs,'sub':known_before-rhs,'and':known_before&rhs,'or':known_before|rhs,'xor':known_before^rhs}[i.mnemonic]&0xffffffff
   if dest and i.mnemonic in ['xor','sub','mov','and','or','add']:
    regs[dest]=v
    if v==0:proof[dest]={'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str}
   elif ops[0].type==capstone.x86.X86_OP_MEM and i.reg_name(ops[0].mem.base)in ['ebp','esp']and not ops[0].mem.index and i.mnemonic in ['mov','and','or']:
    memory[(i.reg_name(ops[0].mem.base),ops[0].mem.disp)]=v
  for r in i.regs_access()[1]:
   name=i.reg_name(r)
   if name not in ['eflags','esp']and name!=dest:regs.pop(name,None)
   if name in ['al','ah','ax']:regs.pop('eax',None)
   if name in ['cl','ch','cx']:regs.pop('ecx',None)
   if name in ['dl','dh','dx']:regs.pop('edx',None)
   if name in ['bl','bh','bx']:regs.pop('ebx',None)
 return regs,memory,stack,proof
def prior(p,at,seen=None,count=48):
 if seen and at in seen:
  order=sorted(seen);pos=__import__('bisect').bisect_left(order,at);out=[];end=at
  for a in reversed(order[max(0,pos-count):pos]):
   size,mn,op=seen[a]
   if a+size!=end:break
   i=next(MD.disasm(p.get_data(a,size),a),None)
   if not i:break
   out.append(i);end=a
   if i.group(capstone.CS_GRP_RET)or i.mnemonic=='int3':break
  return list(reversed(out)),'cached contiguous decode'
 # Independent backtracking candidates; this is candidate generation only.
 choices=[]
 for start in range(max(0,at-160),at):
  ins=list(MD.disasm(p.get_data(start,at-start),start))
  if ins and ins[-1].address+ins[-1].size==at and not any(i.group(capstone.CS_GRP_RET)or i.mnemonic=='int3'for i in ins):choices.append(ins)
 return max(choices,key=len)if choices else[],'unproved backward decode; candidate only'
direct=[];scanned=0
for row in raw:
 p=pefile.PE(row['source']);data=None;filecache=cache/(row['sha256']+'.pickle')
 if filecache.exists():data=pickle.loads(filecache.read_bytes())['seen']
 for site in row['sites']:
  if site['classification'].startswith(('relocation','declared')):continue
  at=int(site['rva'],0);i=next(MD.disasm(p.get_data(at,15),at));scanned+=1
  if len(i.operands)!=2 or i.operands[1].type!=capstone.x86.X86_OP_REG:continue
  reg=i.reg_name(i.operands[1].reg);ins,kind=prior(p,at,data);regs,mem,stack,proof=constants(ins)
  if regs.get(reg)!=0:continue
  lp=loop_for(p,at,i.size);decision='conditional or unproved zero CAS; retain comparison'
  if lp and lp['kind']=='fixed-value-retry-candidate'and reg!='eax':decision='candidate fixed zero retry; needs complete entry/register/flags proof'
  direct.append({'system':row['system'],'file':row['file'],'source':row['source'],'sha256':row['sha256'],'format':'PE','privilege_policy':'user restrictions','rva':hex(at),'instruction':i.mnemonic+' '+i.op_str,'zero_register':reg,'zero_proof':proof.get(reg),'prior_decode_evidence':kind,'loop':lp,'prior':[{'rva':hex(x.address),'bytes':bytes(x.bytes).hex(),'instruction':x.mnemonic+' '+x.op_str}for x in ins[-32:]],'decision':decision})
 if len([r for r in direct if r['system']==row['system']])%20==1:pass
callrows=[]
for c in calls:
 row=next(r for r in inventory if r['system']==c['system']and r['name']==c['file']and r['sha256']==c['source_sha256']);p=pefile.PE(row['path']);at=int(c['call_rva'],0);filecache=cache/(row['sha256']+'.pickle');seen=pickle.loads(filecache.read_bytes())['seen']if filecache.exists()else None;ins,kind=prior(p,at,seen);regs,mem,stack,proof=constants(ins)
 args=list(reversed(stack[-3:]))if len(stack)>=3 else[]
 if len(args)==3:
  pointer,desired,expected=args
  if desired['value']==0:
   callrows.append({**c,'argument_order':'pointer, desired, expected','arguments':args,'prior_decode_evidence':kind,'decision':'both zero: conditional read-like CAS; XCHG zero would erase nonzero state'if expected['value']==0 else'zero desired: inspect retry and guards; not automatically exchange'})
 # Keep a complete argument audit so zero comparands are not misread as zero writes.
 c['arguments_recovered']=args;c['prior_decode_evidence']=kind

# Kernel PE and segmented binaries: use the full inventory's decoded candidates.
segmented=[]
for row in inventory:
 ss=[s for s in row.get('sites',[])if'cmpxchg'in s['instruction']]
 if not ss:continue
 if row['format']=='PE'and Path(row['name']).suffix.lower()not in ['.sys','.mpd','.pdr','.vxd']:continue
 if row['format']=='PE':
  p=pefile.PE(row['path']);blocks={None:p}
 else:
  full=Path(__file__).with_name('win9x-full-instruction-audit.py');n={'__file__':str(full)};exec(full.read_text().split('all_rows=[];cab_reports=[];catalog=[]')[0],n)
  fmt,bb=n['blocks'](Path(row['path']).read_bytes());blocks={label:(buf,mode,base)for label,base,buf,mode in bb}
 for site in ss:
  if row['format']=='PE':p=blocks[None]
  else:
   buf,mode,base=blocks[site['block']]
   if mode!=32:
    segmented.append({'system':row['system'],'file':row['name'],'format':row['format'],'site':site['address'],'instruction':site['instruction'],'zero_value':'not established','decision':'No proven zero retry in segmented raw candidate; prior NE boundary review retained.'});continue
   class Proxy:
    def get_data(self,a,n):return buf[a-base:a-base+n]
   p=Proxy()
  at=int(site['address'],0);i=next(MD.disasm(p.get_data(at,15),at),None)
  if not i or len(i.operands)!=2 or i.operands[1].type!=capstone.x86.X86_OP_REG:continue
  reg=i.reg_name(i.operands[1].reg);ins,kind=prior(p,at);regs,mem,stack,proof=constants(ins)
  if regs.get(reg)==0:segmented.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],'format':row['format'],'block':site.get('block'),'site':site['address'],'instruction':site['instruction'],'zero_register':reg,'zero_proof':proof.get(reg),'loop':loop_for(p,at,i.size),'prior_decode_evidence':kind,'prior':[{'rva':hex(x.address),'instruction':x.mnemonic+' '+x.op_str}for x in ins[-32:]],'decision':'Zero candidate only; preserve guards and privilege model until exact proof.'})
(O/'inline-zero-CAS.json').write_text(json.dumps(direct,indent=2));(O/'zero-CAS-calls.json').write_text(json.dumps(callrows,indent=2));(O/'all-call-arguments.json').write_text(json.dumps(calls,indent=2));(O/'kernel-segmented-zero-CAS.json').write_text(json.dumps(segmented,indent=2));summary={'PE_user_sites_examined':scanned,'zero_inline_candidates':len(direct),'zero_helper_call_candidates':len(callrows),'kernel_segmented_records':len(segmented),'scope':'Candidate generation from constants, local spills, retry backedges and helper arguments. It is not a replacement authorization; guards, conditional reads, aliasing and code boundaries remain subject to review.'};(O/'scan-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
