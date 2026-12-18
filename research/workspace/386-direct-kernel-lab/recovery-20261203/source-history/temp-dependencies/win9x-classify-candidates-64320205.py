"""Classify PE candidates using conservative recursive control-flow decoding."""
from pathlib import Path
import collections,importlib.util,json,sys
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/full-audit'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
import capstone,pefile
MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
ALIASES={'eax':{'eax','ax','al','ah'},'ecx':{'ecx','cx','cl','ch'},'edx':{'edx','dx','dl','dh'},'ebx':{'ebx','bx','bl','bh'},'esi':{'esi','si'},'edi':{'edi','di'},'ebp':{'ebp','bp'},'esp':{'esp','sp'}}

def live(p,at,reg,anc=None,budget=96):
 anc=set()if anc is None else anc
 if at in anc or not budget:return {'status':'unknown','at':hex(at),'reason':'cycle/budget'}
 try:i=next(MD.disasm(p.get_data(at,15),at))
 except Exception:return {'status':'unknown','at':hex(at),'reason':'decode'}
 reads={i.reg_name(r)for r in i.regs_access()[0]};aliases=ALIASES[reg]
 full=False
 if i.operands and i.operands[0].type==capstone.x86.X86_OP_REG and i.reg_name(i.operands[0].reg)==reg:
  full=i.mnemonic in ['mov','pop'] and not reads&aliases
  if i.mnemonic in ['xor','sub']and len(i.operands)==2:full=i.operands[1].type==capstone.x86.X86_OP_REG and i.operands[0].reg==i.operands[1].reg
 if full:return {'status':'dead','at':hex(at),'reason':i.mnemonic+' '+i.op_str}
 if reads&aliases:return {'status':'used','at':hex(at),'reason':i.mnemonic+' '+i.op_str}
 if i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_RET):return {'status':'unknown','at':hex(at),'reason':'call/return'}
 successors=[at+i.size]
 if i.group(capstone.CS_GRP_JUMP):
  if i.operands[0].type!=capstone.x86.X86_OP_IMM:return {'status':'unknown','at':hex(at),'reason':'indirect branch'}
  successors=[i.operands[0].imm]+([]if i.mnemonic=='jmp'else successors)
 children=[live(p,n,reg,anc|{at},budget-1)for n in successors]
 if len(children)==1:return children[0]
 return {'status':'used'if any(x['status']=='used'for x in children)else'dead'if all(x['status']=='dead'for x in children)else'unknown','paths':children}

def reachable(p):
 image=p.get_memory_mapped_image();ranges=[(s.VirtualAddress,s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData))for s in p.sections if s.Characteristics&0x20000000]
 inside=lambda at:any(a<=at<z for a,z in ranges)
 seeds={p.OPTIONAL_HEADER.AddressOfEntryPoint}
 for e in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[]):
  if not e.forwarder:seeds.add(e.address)
 # Relocated pointers are seeds only when their target has a recognizable
 # function entry. A pointer into .text can instead point at a data table.
 prolog=[b'\x55\x8b\xec',b'\x8b\xff\x55\x8b\xec',b'\x56\x8b\xf1',b'\x53\x8b',b'\x8b\x44\x24',b'\x8b\x4c\x24',b'\x83\xec',b'\x81\xec']
 for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[]):
  for e in bl.entries:
   if e.type==3 and e.rva+4<=len(image):
    at=int.from_bytes(image[e.rva:e.rva+4],'little')-p.OPTIONAL_HEADER.ImageBase
    if inside(at)and any(image[at:at+len(s)]==s for s in prolog):seeds.add(at)
 work=[s for s in seeds if inside(s)];seen={};targets=set(work);unknown=0
 while work:
  at=work.pop()
  while at not in seen and inside(at)and len(seen)<600000:
   try:i=next(MD.disasm(image[at:at+15],at))
   except StopIteration:break
   seen[at]=i
   if i.mnemonic in ['int3','int','into','iretd','iret','retf','hlt','ud2']:break
   if i.group(capstone.CS_GRP_RET):break
   branch=i.group(capstone.CS_GRP_JUMP);call=i.group(capstone.CS_GRP_CALL)
   if branch or call:
    if i.operands and i.operands[0].type==capstone.x86.X86_OP_IMM:
     dest=i.operands[0].imm
     if inside(dest):targets.add(dest);work.append(dest)
    else:unknown+=1
    if branch and i.mnemonic=='jmp':break
   at+=i.size
 return seen,targets,{'decoded_boundaries':len(seen),'seed_count':len(seeds),'indirect_edges':unknown,'complete':False,'scope':'Recursive decode from entry, exports, direct control flow and selected relocated function-entry pointers; indirect flow is incomplete.'}

def classify_loop(p,i):
 if len(i.operands)!=2 or i.operands[0].type!=capstone.x86.X86_OP_MEM or i.operands[1].type!=capstone.x86.X86_OP_REG:return {'kind':'not-supported-memory-form'}
 if i.operands[0].size!=4:return {'kind':'non-dword-review'}
 desired=i.reg_name(i.operands[1].reg);mem=i.operands[0].mem;ea={i.reg_name(mem.base),i.reg_name(mem.index)}- {None,''}
 try:j=next(MD.disasm(p.get_data(i.address+i.size,15),i.address+i.size))
 except StopIteration:return {'kind':'decode-review'}
 if j.mnemonic not in ['jne','jnz']or j.operands[0].type!=capstone.x86.X86_OP_IMM:return {'kind':'conditional-CAS-preserve-comparison'}
 target=j.operands[0].imm
 if not i.address-32<=target<=i.address:return {'kind':'nonlocal-retry-review'}
 body=list(MD.disasm(p.get_data(target,i.address-target),target))
 if sum(x.size for x in body)!=i.address-target:return {'kind':'retry-decode-review'}
 if desired=='eax'or'eax'in ea or desired in ea:return {'kind':'accumulator-or-target-alias-review'}
 if not body:return {'kind':'fixed-exchange-XCHG','start':i.address,'end':j.address+j.size,'desired':desired,'memory':i.op_str.split(',')[0],'success_flags':'CMP reg,reg required to reproduce success flags'}
 if len(body)!=2:return {'kind':'other-retry-preserve-comparison'}
 a,op=body
 if a.mnemonic!='mov'or a.op_str!=desired+', eax':return {'kind':'other-retry-preserve-comparison'}
 if op.mnemonic not in ['inc','dec','add','sub','and','or','xor','not','neg','bts','btr','btc']or not op.operands or op.operands[0].type!=capstone.x86.X86_OP_REG or op.reg_name(op.operands[0].reg)!=desired:return {'kind':'other-retry-preserve-comparison'}
 if len(op.operands)==2:
  mask=op.operands[1]
  if mask.type==capstone.x86.X86_OP_REG and op.reg_name(mask.reg)in ['eax',desired]:return {'kind':'variable-transform-preserve-comparison'}
  if mask.type not in [capstone.x86.X86_OP_IMM,capstone.x86.X86_OP_REG]:return {'kind':'memory-transform-review'}
  if op.mnemonic in ['bts','btr','btc']and mask.type!=capstone.x86.X86_OP_IMM:return {'kind':'variable-bit-index-requires-register-versus-memory-range-review'}
 end=j.address+j.size;l1=live(p,end,'eax');l2=live(p,end,desired)
 return {'kind':'atomic-'+op.mnemonic,'start':target,'end':end,'desired':desired,'memory':i.op_str.split(',')[0],
         'transformation':op.mnemonic+' '+op.op_str,'old_accumulator_liveness':l1,'new_value_register_liveness':l2,
         'direct_LOCK_eligible':l1['status']=='dead'and l2['status']=='dead','comparison_must_only_serve_retry':True}

def classify(rows):
 output=[];cachepath=O/'PE-decisions.json'
 cache={(x['system'],x['sha256']):x for x in json.loads(cachepath.read_text())}if cachepath.exists()else{}
 for index,row in enumerate(rows):
  if row.get('format')!='PE'or not row['sites']:continue
  cached=cache.get((row['system'],row['sha256']))
  if cached:
   output.append(cached);continue
  suspect={'in','out','into','retf','iretd','iret','int','bound','arpl','lds','les','.byte'}
  bad={s['address']for s in row['sites']if any(x['instruction'].split()[0]in suspect for x in s['prior']+s['following'])}
  if len(bad)==len(row['sites']):
   output.append({k:v for k,v in row.items()if k!='sites'}|{'CFG':{'complete':False,'scope':'All candidates have ambiguous/data-like or privileged context; deferred without rewriting.'},'entry_targets':[],
                  'sites':[{k:v for k,v in s.items()if k not in ['prior','following']}|{'decision':'ambiguous-context-review; do not patch'}for s in row['sites']]})
   continue
  b=Path(row['path']).read_bytes();p=pefile.PE(data=b)
  # Decode only modules with candidates, never modify based on the raw scan.
  seen,targets,cfg=reachable(p);ss=[]
  for site in row['sites']:
   at=int(site['address'],0);i=seen.get(at)
   d={k:v for k,v in site.items()if k not in ['prior','following']}
   if i is None or bytes(i.bytes).hex()!=site['bytes']:
    d['decision']='not-reached-by-conservative-CFG; do not patch'
   elif i.mnemonic=='bswap':
    d['decision']='confirmed-CFG-BSWAP'if i.op_str in ALIASES and i.op_str!='esp'else'unsupported-register-review'
   elif 'xadd'in i.mnemonic:
    if len(i.operands)==2 and i.operands[0].type==capstone.x86.X86_OP_MEM and i.operands[1].type==capstone.x86.X86_OP_REG and i.operands[1].size==4:
     reg=i.reg_name(i.operands[1].reg);d['return_register']=reg
     d['liveness']=live(p,at+i.size,reg)
     d['decision']='direct-LOCK-ADD'if i.mnemonic.startswith('lock ')and d['liveness']['status']=='dead'else'XADD-return-used-or-unproved'
    else:d['decision']='XADD-form-review'
   else:
    d['loop']=classify_loop(p,i);d['decision']=d['loop']['kind']
   ss.append(d)
  output.append({k:v for k,v in row.items()if k not in ['sites']}|{'CFG':cfg,'entry_targets':sorted(targets),'sites':ss})
  if len(output)%10==0:
   print('Classified PE modules',len(output),flush=True)
   cachepath.write_text(json.dumps(output,indent=2))
 return output

if __name__=='__main__':
 rows=json.loads((O/'instruction-candidates.json').read_text())
 done=classify(rows);(O/'PE-decisions.json').write_text(json.dumps(done,indent=2))
 print(json.dumps(dict(collections.Counter(s['decision']for r in done for s in r['sites'])),indent=2),flush=True)
