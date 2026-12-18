from pathlib import Path
import sys,json,types
R=Path(r'C:\Users\user\Downloads');T=Path(r'C:\Users\user\AppData\Local\Temp');P=R/'386-direct-kernel-lab/r6';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
model=types.ModuleType('model');exec((T/'win9x-status-liveness.py').read_text(),model.__dict__);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True;results=[]
for row in json.loads((P/'compact-imports-strict/GLU/build.json').read_text()):
 p=pefile.PE(row['source']);image=bytearray(p.get_memory_mapped_image())
 for site in row['sites']:image[site['rva']:site['rva']+len(bytes.fromhex(site['replacement']))]=bytes.fromhex(site['replacement'])
 for site in row['sites']:
  start=site['rva'];todo=[(start+len(bytes.fromhex(site['replacement'])),63)];visited=set();trace=[];kills=[]
  while todo:
   at,mask=todo.pop()
   if not mask:continue
   assert(at,mask)not in visited,'Unresolved live-flag cycle';visited.add((at,mask));assert len(visited)<64
   i=next(md.disasm(bytes(image[at:at+16]),at));assert start//4096==at//4096==(at+i.size-1)//4096,'Flag live across instruction-fetch page'
   read,kill,known=model.model(i.mnemonic,i.op_str);assert known and not(read&mask),(row['system'],start,at,i.mnemonic,i.op_str,mask,read)
   nextmask=mask&~kill;trace.append({'RVA':at,'instruction':i.mnemonic+' '+i.op_str,'bytes':bytes(i.bytes).hex(),'incoming_changed_status_mask':mask,'outgoing_changed_status_mask':nextmask})
   if not nextmask:kills.append(at);continue
   assert i.mnemonic not in ['call','lcall','ret','retf','iret','int','int3','hlt']
   successors=[at+i.size]
   if i.mnemonic.startswith(('j','loop')):
    assert i.operands[0].type==capstone.x86.X86_OP_IMM;successors=[i.operands[0].imm]+([]if i.mnemonic=='jmp'else successors)
   todo.extend((a,nextmask)for a in successors)
  results.append({'system':row['system'],'site_RVA':start,'runtime_bytes':site['replacement'],'all_other_selected_replacements_active_during_proof':True,'flag_kills':kills,'trace':trace,'same_executable_page_until_defined_overwrite':True})
report={'sites_verified':len(results),'failures':[],'sites':results,'scope':'All six arithmetic status flags, actual final three-site runtime image, synchronous operand/privilege fault barriers and same-page fetch until a defined overwrite. Stable executable mappings and normal loader ABI assumed; asynchronous debugger/breakpoint context reconstruction is not certified.'};(P/'strict-final-arithmetic-gate.json').write_text(json.dumps(report,indent=2));print('Final combined arithmetic flag gate passed',len(results),flush=True)
