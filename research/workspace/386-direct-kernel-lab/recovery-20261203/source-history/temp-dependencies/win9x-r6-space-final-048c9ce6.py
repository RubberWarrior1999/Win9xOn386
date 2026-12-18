from pathlib import Path
import sys,json,struct,hashlib,shutil,collections
R=Path(r'C:\Users\user\Downloads');T=Path(r'C:\Users\user\AppData\Local\Temp');P=R/'386-direct-kernel-lab';O=P/'r6/space-map-final';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone,unicorn
from unicorn.x86_const import *
ns={};exec((T/'win9x-r6-inline-tests.py').read_text().split('records=json.loads')[0],ns);TestCPU=ns['TestCPU'];profiles=ns['profiles'];lab=ns['lab'];DATA=ns['DATA'];SP=ns['SP']
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True;results=[]
flowrows=json.loads((P/'full-audit/PE-decisions.json').read_text())
def decoded_flow(pe,system,name):
 roots={pe.OPTIONAL_HEADER.AddressOfEntryPoint}|{e.address for e in getattr(getattr(pe,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])if not e.forwarder}
 row=next((r for r in flowrows if r['system']==system and r['name'].lower()==name),None)
 if row:roots.update(row['entry_targets'])
 ranges=[(s.VirtualAddress,s.VirtualAddress+max(s.Misc_VirtualSize,s.SizeOfRawData))for s in pe.sections if s.Characteristics&0x20000000];queue=list(roots);seen={}
 while queue:
  a=queue.pop()
  if a in seen or not any(lo<=a<hi for lo,hi in ranges):continue
  tail=a
  for i in md.disasm(pe.get_data(a,128),a):
   if i.address in seen:break
   seen[i.address]=i;tail=i.address+i.size
   if i.mnemonic.startswith(('j','loop'))or i.mnemonic=='call':
    if i.operands[0].type==capstone.x86.X86_OP_IMM:queue.append(i.operands[0].imm)
    if i.mnemonic=='jmp':break
   if i.mnemonic in ['ret','retf','iret','iretd','int','int3']:break
  else:
   if tail>a:queue.append(tail)
 return seen
new={}
for folder in ['second-pass/acpi-caves-v2','second-pass/bswap-caves']:
 for row in json.loads((P/'r6'/folder/'build.json').read_text()):new[(row['system'],Path(row['output']).name.lower())]=row
def intervals(values,kind):
 values=sorted(values);out=[]
 for value in values:
  if out and out[-1]['end']==value:out[-1]['end']+=1;out[-1]['bytes']+=1
  else:out.append({'start':value,'end':value+1,'bytes':1,'class':kind})
 return out
for file in (P/'r6/space-map').glob('*.json'):
 if file.name=='summary.json':continue
 baseline=json.loads(file.read_text());key=(baseline['system'],baseline['module']);row=new.get(key)
 if row:
  p=pefile.PE(row['output']);old=Path(row['baseline']).read_bytes();op=pefile.PE(data=old);caves=row['caves'];allowed={x for a,n in caves for x in range(a,a+n)};seen={};queue=[row['init_rva']];edges=[]
  while queue:
   a=queue.pop()
   if a in seen or a==row['original_init_rva']:continue
   assert a in allowed,('init escaped arena',a)
   i=next(md.disasm(p.get_data(a,16),a));assert all(x in allowed for x in range(a,a+i.size));seen[a]=i
   nxt=[a+i.size]
   if i.mnemonic.startswith('j')or i.mnemonic=='call':
    assert i.operands[0].type==capstone.x86.X86_OP_IMM
    target=i.operands[0].imm;nxt=[target]+([]if i.mnemonic=='jmp'else nxt);edges.append((a,target))
   assert i.mnemonic not in ['ret','iret','int','int3'];queue.extend(nxt)
  occupied={x for a,i in seen.items()for x in range(a,a+i.size)};assert len(occupied)==row['padding_bytes_reused']
  traces=[]
  for profile in profiles[:2]:
   t=TestCPU(row['output'],0x1000000,True);site=row.get('site')or row['sites'][0];t.config={'profile':profile,'ptr':DATA+0x100,'inject':False,'fallback':0x1000000+site['fallback_rva'],'native':0x1000000+site['native_rva']};u=t.u
   for rr,value in zip(lab.REG,[1,2,3,4,DATA+0x100,DATA+0x200,DATA+0x300,SP]):u.reg_write(rr,value)
   u.reg_write(UC_X86_REG_EFLAGS,0x602);visited=set()
   def trace(uc,a,n,_):
    rv=a-0x1000000
    if rv in seen:visited.update(range(rv,rv+n))
   u.hook_add(unicorn.UC_HOOK_CODE,trace);u.emu_start(0x1000000+row['init_rva'],0x1000000+row['original_init_rva'],count=4096);traces.append(visited)
  shared=traces[0]&traces[1];only386=traces[0]-traces[1];only486=traces[1]-traces[0];untested=occupied-(traces[0]|traces[1]);assert not untested
  literal=[];classified=[];highlow={e.rva for block in getattr(op,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type==3};flow=None
  for offset in range(len(old)-3):
   value=struct.unpack_from('<I',old,offset)[0]
   if value in allowed or value-op.OPTIONAL_HEADER.ImageBase in allowed:
    rv=op.get_rva_from_offset(offset)
    if rv in highlow and value-op.OPTIONAL_HEADER.ImageBase not in allowed:classified.append({'file_offset':offset,'value':value,'field_RVA':rv,'type':'PE HIGHLOW preferred-VA relocation','resolved_target_RVA':value-op.OPTIONAL_HEADER.ImageBase,'reason':'Numerically resembles a cave RVA, but the relocation proves a VA pointing outside every cave.'})
    else:
     if flow is None:flow=decoded_flow(op,*key)
     inside=next((i for a,i in flow.items()if a<=rv<a+i.size),None)
     if inside and inside.mnemonic.startswith(('j','loop'))and inside.operands[0].type==capstone.x86.X86_OP_IMM and inside.operands[0].imm not in allowed:
      classified.append({'file_offset':offset,'value':value,'field_RVA':rv,'type':'Numeric byte window overlapping a confirmed direct-branch instruction','instruction_RVA':inside.address,'instruction':inside.mnemonic+' '+inside.op_str,'bytes':bytes(inside.bytes).hex(),'actual_branch_target_RVA':inside.operands[0].imm,'reason':'These bytes encode part of an opcode/relative branch, not an absolute RVA/VA pointer field.'})
     elif inside and not((inside.imm_size==4 and rv==inside.address+inside.imm_offset)or(inside.disp_size==4 and rv==inside.address+inside.disp_offset)):
      classified.append({'file_offset':offset,'value':value,'field_RVA':rv,'type':'Numeric window overlaps opcode/prefix/partial fields of confirmed code','instruction_RVA':inside.address,'instruction':inside.mnemonic+' '+inside.op_str,'bytes':bytes(inside.bytes).hex(),'reason':'The four-byte window is not a decoded DWORD immediate/displacement pointer field.'})
     else:literal.append({'file_offset':offset,'value':value})
  assert not literal,('unclassified literal references',key,literal)
  baseline['latest_zero_growth_initializer']={'file':row['output'],'sha256':hashlib.sha256(Path(row['output']).read_bytes()).hexdigest(),'coordinates':'PE RVAs','shared_startup_code':intervals(shared,'shared 386/486 startup code'),'386_only_startup_code':intervals(only386,'386-only initializer'),'486_only_startup_code':intervals(only486,'486-only initializer'),'unoccupied_patch_padding':intervals(allowed-occupied,'unoccupied producer-owned padding'),'total_padding':len(allowed),'occupied_bytes':len(occupied),'unoccupied_bytes':len(allowed-occupied),'native_and_386_complete_initializer_trace_coverage':True,'literal_RVA_VA_references_into_original_padding':literal,'classified_numeric_coincidences':classified,'direct_init_edges':edges,'existing_helpers':'Retained. Native 486/failure routes remain conditional owners; no old helper deletion is inferred.','reference_scope':'Closed generated patch arena, exact previous bytes, direct exits/targets/export/relocation checks. Arbitrary computed Windows pointers remain outside the global CFG proof.'}
  results.append({'system':key[0],'module':key[1],'occupied':len(occupied),'shared_startup':len(shared),'386_startup':len(only386),'unoccupied':len(allowed-occupied),'file_growth':Path(row['output']).stat().st_size-len(old)})
 (O/file.name).write_text(json.dumps(baseline,indent=2))
report={'modules':61,'zero_growth_arena_maps':results,'reused_bytes':sum(r['occupied']for r in results),'unoccupied_selected_arena_bytes':sum(r['unoccupied']for r in results),'physical_helpers_deleted':0,'equivalent_helpers_consolidated':0,'per_operation_extra_dispatch_added':0,'BSWAP_pairs_and_Boolean_candidates_integrated':0};(O/'summary.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
