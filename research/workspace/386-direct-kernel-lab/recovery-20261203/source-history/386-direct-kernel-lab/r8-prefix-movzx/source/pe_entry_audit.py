from pathlib import Path
import sys,json,collections,hashlib,time
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx';D=O/'pe-entries';D.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone,pefile
C=capstone.x86;MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True;LITE=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);LITE.skipdata=True
def run():
 reports=[];started=time.monotonic()
 paths=list((P/'r7-exception-audit/movzx-boundaries').glob('*.json'))
 priority=['tpro.sys','rtl8129.sys','netflx3.sys','smc8020m.sys','ibmeimp.sys','olesvr32.dll','wmsdmod.dll']
 paths.sort(key=lambda p:(not any(n in p.read_text()for n in priority),Path(json.loads(p.read_text())['source']).stat().st_size))
 for path in paths:
  r=json.loads(path.read_text());alias=r['aliases'][0]
  if alias['format']!='PE':continue
  if(D/path.name).exists():
   saved=json.loads((D/path.name).read_text())
   if saved.get('analysis_revision')==2:reports.append(saved);continue
  raw=Path(r['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==r['sha256'];pe=pefile.PE(data=raw);base=pe.OPTIONAL_HEADER.ImageBase;image=pe.get_memory_mapped_image();sections=[s for s in pe.sections if s.Characteristics&0x20000000]
  def valid(a):return any(s.VirtualAddress<=a<s.VirtualAddress+min(s.Misc_VirtualSize,s.SizeOfRawData)for s in sections)
  imports={imp.address-base:{'module':entry.dll.decode('ascii','replace'),'name':imp.name.decode('ascii','replace')if imp.name else'#'+str(imp.ordinal)}for entry in getattr(pe,'DIRECTORY_ENTRY_IMPORT',[])for imp in entry.imports}
  fixups={e.rva for block in getattr(pe,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type==3};roots={pe.OPTIONAL_HEADER.AddressOfEntryPoint:'PE entry'}
  for e in getattr(getattr(pe,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[]):
   if valid(e.address):roots[e.address]='export '+str(e.ordinal)
  for at in fixups:
   if at+4<=len(image):
    target=int.from_bytes(image[at:at+4],'little')-base
    if valid(target):roots[target]='relocated internal code pointer'
  seen={};edges=[];indirect=[];pending=list(roots);overlaps=[]
  while pending:
   a=pending.pop()
   if not valid(a)or a in seen:continue
   i=next(MD.disasm(image[a:a+15],a),None)
   if not i:continue
   seen[a]={'size':i.size,'instruction':i.mnemonic+' '+i.op_str,'bytes':bytes(i.bytes).hex()}
   if i.group(capstone.CS_GRP_RET)or i.mnemonic in['iret','iretd','hlt','int3','ud2']:continue
   control=i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_JUMP);targets=[]
   if control:
    op=i.operands[0]if i.operands else None
    if op and op.type==C.X86_OP_IMM:targets=[op.imm]
    else:
     kind='unresolved register/dynamic memory transfer';record={'at':a,'instruction':i.mnemonic+' '+i.op_str,'targets':[],'kind':kind}
     if op and op.type==C.X86_OP_MEM and not op.mem.base and not op.mem.index:
      cell=(op.mem.disp&0xffffffff)-base
      if cell in imports:record.update(kind='import IAT',import_symbol=imports[cell],cell=cell)
      elif cell in fixups and 0<=cell<=len(image)-4 and not pe.get_section_by_rva(cell).Characteristics&0x80000000:
       target=int.from_bytes(image[cell:cell+4],'little')-base
       if valid(target):targets=[target];record.update(kind='relocated fixed internal pointer',cell=cell,targets=targets)
     indirect.append(record)
    for target in targets:
     if valid(target):pending.append(target);edges.append([a,target,'control target'])
    if i.mnemonic in['jmp','ljmp']:continue
   target=a+i.size;pending.append(target);edges.append([a,target,'call continuation'if control else'fallthrough'])
  # Also consider every linear direct transfer, even if currently unreachable,
  # as an exclusion against rewriting a partially shared instruction window.
  direct=[]
  for sec in sections:
   for a,n,m,op in LITE.disasm_lite(sec.get_data()[:sec.Misc_VirtualSize],sec.VirtualAddress):
    if m.startswith(('j','loop'))or m in['call','lcall']:
     try:direct.append((a,int(op,0)))
     except ValueError:pass
  sites=[];unresolved=[v for v in indirect if v['kind'].startswith('unresolved')]
  for s in r['sites']:
   a=s['address'];end=s['end'];mov=a+2;known_entries=[{'from':src,'target':target}for src,target in direct if a<target<end];root_hits=[{'target':target,'kind':kind}for target,kind in roots.items()if a<target<end];literal_hits=[]
   for value,label in[(mov,'RVA'),(base+mov,'VA')]:
    value&=0xffffffff;needle=value.to_bytes(4,'little');at=0
    while True:
     at=image.find(needle,at)
     if at<0:break
     literal_hits.append({'rva':at,'encoding':label,'relocated':at in fixups});at+=1
   reachable=a in seen and mov in seen and seen[a]['size']==2 and seen[mov]['size']==3
   conflicts=known_entries or root_hits or literal_hits or s['fixup_overlap']
   decision='rejected-known-interior-reference'if conflicts else'pending-unresolved-indirect-transfers'if unresolved else'closed-declared-entry-candidate'if reachable else'unconfirmed-reachability'
   sites.append({**s,'entry_reachability_confirmed':reachable,'known_interior_direct_entries':known_entries,'interior_roots':root_hits,'interior_literal_references':literal_hits,'decision':decision,'all_entry_precondition_proved':decision=='closed-declared-entry-candidate','scope':'Closed declared PE entries plus relocated code pointers and ordinary import ABI; no arbitrary debugger/handler register edits, stack corruption or dynamically manufactured/modified code.'})
  rep={'analysis_revision':2,'sha256':r['sha256'],'source':r['source'],'aliases':r['aliases'],'entry_roots':roots,'decoded_nodes':len(seen),'indirect_transfers':indirect,'unresolved_indirect_count':len(unresolved),'sites':sites,'format':'PE','DLL':bool(pe.FILE_HEADER.Characteristics&0x2000),'subsystem':pe.OPTIONAL_HEADER.Subsystem,'source_bytes':len(raw)};(D/path.name).write_text(json.dumps(rep,indent=2));reports.append(rep)
  if len(reports)%25==0:print('PE entry modules',len(reports),'seconds',round(time.monotonic()-started),flush=True)
 summary={'modules':len(reports),'decisions':dict(collections.Counter(s['decision']for r in reports for s in r['sites'])),'closed_modules':[{'names':[(a['system'],a['name'])for a in r['aliases']],'sha256':r['sha256'],'DLL':r['DLL'],'subsystem':r['subsystem'],'sites':[s['address']for s in r['sites']if s['all_entry_precondition_proved']]}for r in reports if any(s['all_entry_precondition_proved']for s in r['sites'])]};(O/'PE-entry-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
if __name__=='__main__':run()
