from pathlib import Path
import json,struct,re,collections,pickle,sys
source=Path(__file__).with_name('win9x-zero-cas-audit.py');ns={'__file__':str(source)};exec(source.read_text().split('direct=[];scanned=0')[0],ns);globals().update(ns)
O=P/'completion-review';O.mkdir(exist_ok=True)
oldcalls=json.loads((P/'user-cas-review/CAS-callers.json').read_text())+json.loads((P/'zero-cas-review/kernel-CompareExchange-calls.json').read_text())
known={(x['system'],x['file'].lower(),int(x['call_rva'],0))for x in oldcalls}
exports={}
for sy in ['98fe','98se','me']:
 row=next(x for x in inventory if x['system']==sy and x['name'].lower()=='kernel32.dll');p=pefile.PE(row['path']);exports[sy]={x.ordinal:x.name.decode()for x in p.DIRECTORY_ENTRY_EXPORT.symbols if x.name}
out=[];wide=[];modules=0;consumers=0;seeds_total=0;direct_count=0;ordinal=[];loads=[]
for row in inventory:
 if row['format']!='PE':continue
 modules+=1;p=pefile.PE(row['path'],fast_load=True);image=None;base=p.OPTIONAL_HEADER.ImageBase;casimports={}
 p.parse_data_directories(directories=[1,5])
 for dll in getattr(p,'DIRECTORY_ENTRY_IMPORT',[]):
  for i in dll.imports:
   name=i.name.decode(errors='replace')if i.name else exports[row['system']].get(i.ordinal)if dll.dll.lower()==b'kernel32.dll'else None
   if name and'CompareExchange'in name:
    casimports[i.address]=name
    if not i.name:ordinal.append({'system':row['system'],'file':row['name'],'ordinal':i.ordinal,'resolved':name})
 # Expanded opcode family includes CMPXCHG8B; it is never a 32-bit XCHG.
 rels={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}
 for sec in p.sections:
  if not sec.Characteristics&0x20000000:continue
  buf=sec.get_data()[:sec.Misc_VirtualSize]
  for m in re.finditer(rb'\x0f\xc7[\x08-\x0f\x48-\x4f\x88-\x8f]',buf):
   at=sec.VirtualAddress+m.start();start=at-1 if p.get_data(at-1,1)==b'\xf0'else at
   i=next(MD.disasm(p.get_data(start,16),start),None)
   if not i or'cmpxchg8b'not in i.mnemonic:continue
   hit=next((r for r in rels if r<=at+1 and at<r+4),None)
   wide.append({'system':row['system'],'file':row['name'],'source':row['path'],'sha256':row['sha256'],'rva':hex(start),'instruction':i.mnemonic+' '+i.op_str,'relocation_overlap':hex(hit)if hit is not None else None,'decision':'declared relocation field; not accepted as code'if hit is not None else'64-bit candidate: 32-bit native operation is not equivalent; retain width and comparison until separately proved'})
 if not casimports:continue
 consumers+=1;image=p.get_memory_mapped_image();ranges=[(s.VirtualAddress,s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData))for s in p.sections if s.Characteristics&0x20000000];inside=lambda a:any(lo<=a<hi for lo,hi in ranges)
 cc=cache/(row['sha256']+'.pickle');cached=pickle.loads(cc.read_bytes())if cc.exists()else {};seen=cached.get('seen',{});tiers=cached.get('tier',{})
 seeds=[];thunks={};direct=[]
 for sec in p.sections:
  if not sec.Characteristics&0x20000000:continue
  buf=sec.get_data()[:sec.Misc_VirtualSize]
  for m in re.finditer(rb'\xff\x25',buf):
   k=m.start()
   if k+6<=len(buf)and(ptr:=struct.unpack_from('<I',buf,k+2)[0])in casimports:thunks[sec.VirtualAddress+k]=casimports[ptr]
  for ptr,name in casimports.items():
   for m in re.finditer(re.escape(struct.pack('<I',ptr)),buf):
    pos=m.start();at=sec.VirtualAddress+pos
    if pos>=2 and buf[pos-2]==0x8b and buf[pos-1]&0xc7==5:
     reg=['eax','ecx','edx','ebx','esp','ebp','esi','edi'][(buf[pos-1]>>3)&7];seeds.append((at-2,reg,name))
    elif pos and buf[pos-1]==0xa1:seeds.append((at-1,'eax',name))
  for m in re.finditer(rb'\xff\x15|\xe8',buf):
   k=m.start();at=sec.VirtualAddress+k;name=None;size=0
   if buf[k]==0xe8 and k+5<=len(buf):name=thunks.get(at+5+struct.unpack_from('<i',buf,k+1)[0]);size=5
   elif k+6<=len(buf):name=casimports.get(struct.unpack_from('<I',buf,k+2)[0]);size=6
   if name:direct.append((at,name,size,'direct import or thunk',None))
 regnames=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];indirect=[];budget_hit=False
 for seed,reg,name in seeds:
  seeds_total+=1;load=next(MD.disasm(p.get_data(seed,8),seed),None)
  if not load or load.mnemonic!='mov':continue
  state={r:None for r in regnames};state[reg]=name;work=[(seed+load.size,state)];visited=set();loads.append({'system':row['system'],'file':row['name'],'load_rva':hex(seed),'register':reg,'API':name,'boundary_tier':tiers.get(seed,'not confirmed by prior CFG')})
  while work and len(visited)<12000:
   at,state=work.pop();key=(at,tuple(state.get(r)for r in regnames))
   if key in visited or not inside(at):continue
   visited.add(key);i=next(MD.disasm(p.get_data(at,15),at),None)
   if not i:continue
   ops=i.operands;new=dict(state)
   if i.group(capstone.CS_GRP_RET)or i.mnemonic in ['int3','iret','iretd','ud2','hlt']:continue
   if i.group(capstone.CS_GRP_CALL):
    target=state.get(i.reg_name(ops[0].reg))if ops and ops[0].type==capstone.x86.X86_OP_REG else None
    if target:indirect.append((at,target,i.size,'register import pointer propagated from a concrete load',seed))
    for r in ['eax','ecx','edx']:new[r]=None
   else:
    for r in i.regs_access()[1]:
     n=i.reg_name(r);parent={'al':'eax','ah':'eax','ax':'eax','cl':'ecx','ch':'ecx','cx':'ecx','dl':'edx','dh':'edx','dx':'edx','bl':'ebx','bh':'ebx','bx':'ebx','si':'esi','di':'edi','bp':'ebp','sp':'esp'}.get(n,n)
     if parent in new:new[parent]=None
    if i.mnemonic=='mov'and len(ops)==2 and ops[0].type==capstone.x86.X86_OP_REG:
     dest=i.reg_name(ops[0].reg)
     if dest in new:
      if ops[1].type==capstone.x86.X86_OP_REG:new[dest]=state.get(i.reg_name(ops[1].reg))
      elif ops[1].type==capstone.x86.X86_OP_MEM and not ops[1].mem.base and not ops[1].mem.index:new[dest]=casimports.get(ops[1].mem.disp)
   if i.group(capstone.CS_GRP_JUMP):
    if ops and ops[0].type==capstone.x86.X86_OP_IMM:work.append((ops[0].imm,dict(new)))
    if i.mnemonic=='jmp':continue
   work.append((at+i.size,new))
  budget_hit|=bool(work)
 for at,name,size,kind,seed in direct+indirect:
  key=(row['system'],row['name'].lower(),at)
  if any(x['system']==row['system']and x['file']==row['name']and int(x['call_rva'],0)==at for x in out):continue
  lp=loop_for(p,at,size);direct_count+=kind.startswith('direct')
  ins,evidence=prior(p,at,seen or None)
  out.append({'system':row['system'],'file':row['name'],'source':row['path'],'source_sha256':row['sha256'],'call_rva':hex(at),'API':name,'kind':kind,'pointer_load_rva':hex(seed)if seed is not None else None,'previously_listed':key in known,'boundary_tier':tiers.get(at,'not confirmed by prior CFG'),'load_boundary_tier':tiers.get(seed,'not confirmed by prior CFG')if seed is not None else None,'bounded_search_budget_hit':budget_hit,'loop':lp,'prior_evidence':evidence,'prior':[{'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str}for i in ins[-32:]],'following':[{'rva':hex(i.address),'instruction':i.mnemonic+' '+i.op_str}for i in list(MD.disasm(p.get_data(at+size,100),at+size))[:24]]})
 if consumers%10==0:print('CompareExchange import consumers',consumers,'/',modules,'PE files',flush=True)
(O/'expanded-calls.json').write_text(json.dumps(out,indent=2));(O/'register-import-loads.json').write_text(json.dumps(loads,indent=2));(O/'CMPXCHG8B-candidates.json').write_text(json.dumps(wide,indent=2));(O/'ordinal-imports.json').write_text(json.dumps(ordinal,indent=2))
summary={'PE_modules_scanned':modules,'CompareExchange_import_consumers':consumers,'direct_import_thunk_calls':sum(x['kind'].startswith('direct')for x in out),'register_indirect_calls':sum(not x['kind'].startswith('direct')for x in out),'new_call_sites_vs_previous_lists':sum(not x['previously_listed']for x in out),'new_call_loops':sum(not x['previously_listed']and x['loop']is not None for x in out),'import_pointer_load_seeds':seeds_total,'CompareExchange_ordinal_imports_resolved':len(ordinal),'CMPXCHG8B_raw_candidates':len(wide),'CMPXCHG8B_without_declared_relocation_overlap':sum(x['relocation_overlap']is None for x in wide),'limits':'Register-import pointer propagation follows bounded direct branches, assumes standard volatile/nonvolatile ABI, and does not establish unknown seed reachability. New raw sites and indirect contexts require instruction/address/argument proof, not automatic replacement.'}
(O/'discovery-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2),flush=True)
