from pathlib import Path
import json,struct,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r4';O.mkdir(exist_ok=True)
ns={'__file__':str(P/'r2/source/win9x-build-pe-r2.py'),'__name__':'definitions'}
exec(Path(ns['__file__']).read_text().split('for row in decisions:')[0],ns)
lab,bp,finalize=ns['lab'],ns['build_pe'],ns['finalize']
inventory=json.loads((P/'full-audit/instruction-candidates.json').read_text());r3=json.loads((P/'r3/PE/build.json').read_text());r2=json.loads((P/'r2/PE/build.json').read_text())
specs=[]
for system,head,call,resume,ptr in [('98fe',0x592,0x59f,0x5aa,0x15f60),('98se',0x60c,0x619,0x624,0x162d0),('me',0x5ea,0x5f7,0x602,0x16658)]:
 body=f'pushfd;cli;mov ecx,{ptr};mov eax,[ecx];mov edx,eax;or edx,ebx;lock or dword ptr [ecx],ebx;mov [ebp-4],eax;popfd;cmp [ebp-4],eax'
 specs.append({'system':system,'file':'acpi.sys','head':head,'call':call,'resume':resume,'body':body,'operation':'LOCK OR','new_absolute_pointer':ptr})
for head,call,resume,off,base,restore in [(0x35f6,0x3600,0x360e,0x50,'ecx',True),(0x361a,0x3624,0x3632,0x60,'ecx',True),(0x3640,0x364d,0x3657,0x24,'indirect',False),(0x3667,0x3674,0x367e,0x20,'indirect',False)]:
 load=f'mov eax,[esi+0x20];mov edx,[eax+{off}]'if base=='indirect'else f'mov edx,[ecx+{off}]'
 tail='mov ecx,[esp+0x18]'if restore else'mov ecx,ebx'
 body='pushfd;cli;mov ebp,[ebx];'+load+';lock sub dword ptr [ebx],edx;neg edx;add edx,ebp;mov eax,ebp;'+tail+';popfd;cmp ebp,eax'
 specs.append({'system':'me','file':'ks.sys','head':head,'call':call,'resume':resume,'body':body,'operation':'LOCK SUB','delta_offset':off,'delta_base':base,'restore_ECX':restore})
for head,call,resume in [(0x4377,0x4381,0x438b),(0x4397,0x43a1,0x43ab)]:
 body='pushfd;cli;mov ebp,[ebx];mov edx,[edi+0x30];lock add dword ptr [ebx],edx;add edx,ebp;mov eax,ebp;mov ecx,ebx;popfd;cmp ebp,eax'
 specs.append({'system':'me','file':'ks.sys','head':head,'call':call,'resume':resume,'body':body,'operation':'LOCK ADD'})
for head,call,resume,operation,body in [
 (0x657a,0x6585,0x658f,'LOCK OR','pushfd;cli;mov esi,[edi];mov edx,[esp+0x14];lock or dword ptr [edi],edx;or edx,esi;mov eax,esi;mov ecx,edi;popfd;cmp eax,esi'),
 (0x65a1,0x65aa,0x65b4,'LOCK AND','pushfd;cli;mov esi,[edi];lock and dword ptr [edi],ebx;mov edx,esi;and edx,ebx;mov eax,esi;mov ecx,edi;popfd;cmp eax,esi')]:
 specs.append({'system':'me','file':'nic1394.sys','head':head,'call':call,'resume':resume,'body':body,'operation':operation})
groups=collections.defaultdict(list)
for head,call,resume,off in [(0x4c2a,0x4c34,0x4c3a,0x10),(0x4c4f,0x4c59,0x4c5f,0x14)]:
 body=f'pushfd;cli;mov esi,[ebx];mov edx,[ebp+{off}];lock sub dword ptr [ebx],edx;neg edx;add edx,esi;mov eax,esi;mov ecx,ebx;popfd;cmp esi,eax'
 specs.append({'system':'me','file':'ks.sys','head':head,'call':call,'resume':resume,'body':body,'operation':'LOCK SUB','delta_offset':off,'delta_base':'ebp-frame','register_call':'edi'})
for x in specs:groups[x['system'],x['file']].append(x)
reports=[]
for (system,name),ss in groups.items():
 row=next(x for x in inventory if x['system']==system and x['name']==name);stock=Path(row['path']).read_bytes();p=lab.pefile.PE(data=stock)
 previous=next((x for x in r3+r2 if x['system']==system and x['file'].lower()==name),None);baseline=Path(previous['output'])if previous else Path(row['path']);base=baseline.read_bytes();q=lab.pefile.PE(data=base)
 assert q.OPTIONAL_HEADER.Subsystem==1 and name.endswith('.sys')
 # Only ntkern's three-argument fastcall export is allowed here.
 imports={i.address:(d.dll.decode(),i.name.decode()if i.name else None)for d in q.DIRECTORY_ENTRY_IMPORT for i in d.imports}
 b=bytearray(base);last=max(q.sections,key=lambda s:s.VirtualAddress);assert last is max(q.sections,key=lambda s:s.PointerToRawData+s.SizeOfRawData)
 relocs={(e.type,e.rva)for bl in getattr(q,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type};orels={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}
 b.extend(bytes(-len(b)%16));here=lambda:last.VirtualAddress+len(b)-last.PointerToRawData
 sites=[]
 for x in ss:
  head,call,resume=x['head'],x['call'],x['resume'];ci=next(lab.MD.disasm(p.get_data(call,6),call));assert ci.mnemonic=='call'
  if x.get('register_call'):
   assert ci.size==2 and ci.op_str=='edi'
   discovery=next(d for d in json.loads((P/'completion-review/expanded-calls.json').read_text())if d['system']==system and d['file'].lower()==name and int(d['call_rva'],0)==call)
   load=int(discovery['pointer_load_rva'],0);li=next(lab.MD.disasm(p.get_data(load,6),load));assert li.mnemonic=='mov'and li.op_str.startswith('edi, dword ptr [')
   iat=li.operands[1].mem.disp
   assert all(lab.capstone.x86.X86_REG_EDI not in i.regs_access()[1]for i in lab.MD.disasm(p.get_data(load+li.size,call-load-li.size),load+li.size))
  else:
   assert ci.size==6;iat=ci.operands[0].mem.disp
  imp=imports[iat];assert 'CompareExchange'in imp[1]and imp[0].lower()in ['ntkern.vxd','ntoskrnl.exe'],imp
  ins,length=bp.instructions(p.get_data(head,32),head,5);assert all(not i.group(lab.capstone.CS_GRP_CALL)and not i.group(lab.capstone.CS_GRP_JUMP)for i in ins)
  assert q.get_data(head,resume-head)==p.get_data(head,resume-head)
  # Conservatively reject any decoded direct branch entering stolen interior,
  # including linear-decode false positives; exact disassembly also checked.
  conflicts=[]
  scanner=lab.capstone.Cs(lab.capstone.CS_ARCH_X86,lab.capstone.CS_MODE_32);scanner.detail=True;scanner.skipdata=True
  for sec in p.sections:
   if not sec.Characteristics&0x20000000:continue
   for i in scanner.disasm(sec.get_data()[:sec.Misc_VirtualSize],sec.VirtualAddress):
    if i.id and(i.group(lab.capstone.CS_GRP_CALL)or i.group(lab.capstone.CS_GRP_JUMP))and i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_IMM and head<i.operands[0].imm<head+length:conflicts.append(hex(i.address))
  assert not conflicts,(system,name,hex(head),conflicts)
  assert not any(head<r<head+length for r in orels)
  entry=here();native=entry+128;nc,nrels=bp.relocate(ins,native,head+length,orels);fallback=native+len(nc);fb=lab.asm(x['body'],fallback)+lab.jump(fallback+len(lab.asm(x['body'],fallback)),resume);gc=bp.guard(entry,native,fallback);assert len(gc)<=128
  frels=[]
  if x.get('new_absolute_pointer'):
   fi=list(lab.MD.disasm(fb,fallback));mi=next(i for i in fi if i.mnemonic=='mov'and i.op_str.startswith('ecx, 0x'))
   assert int(mi.op_str.split(', ')[1],0)==x['new_absolute_pointer'];frels.append(mi.address+mi.imm_offset)
  b.extend(gc.ljust(128,b'\x90')+nc+fb);b.extend(bytes(-len(b)%16));off=q.get_offset_from_rva(head);b[off:off+length]=lab.jump(head,entry).ljust(length,b'\x90')
  relocs={r for r in relocs if not head<=r[1]<head+length};relocs|={(3,r)for r in nrels+frels}
  sites.append({**x,'entry_rva':head,'guard_rva':entry,'native_rva':native,'fallback_rva':fallback,'native_resume_rva':head+length,'resume_rva':resume,'original_span':p.get_data(head,length).hex(),'original_loop':p.get_data(head,resume-head).hex(),'guard_hex':gc.hex(),'native_hex':nc.hex(),'fallback_hex':fb.hex(),'new_relocations':frels,'import':imp,'iat_original':iat,'stolen_interior_direct_targets':conflicts,'contract':'UP ordinary non-faulting RAM, maskable interrupt exclusion, preserve incoming IF; no user-mode CLI; full old/new GPR results and equal-comparison flags reconstructed; targets disjoint from transient stack scratch'})
 out=finalize(b,q,relocs,last,here(),len(b));dest=O/'PE'/system/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(out);assert lab.pefile.PE(data=out).verify_checksum()
 reports.append({'system':system,'file':name,'source':row['path'],'source_sha256':lab.sha(stock),'baseline':str(baseline),'baseline_sha256':lab.sha(base),'output':str(dest),'output_sha256':lab.sha(out),'sites':sites})
 print(system,name,len(sites),flush=True)
(O/'build.json').write_text(json.dumps(reports,indent=2));print('total loops',sum(len(x['sites'])for x in reports),flush=True)
