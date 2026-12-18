from pathlib import Path
import json,struct
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r5';O.mkdir(exist_ok=True)
ns={'__file__':str(P/'r2/source/win9x-build-pe-r2.py'),'__name__':'definitions'}
exec(Path(ns['__file__']).read_text().split('for row in decisions:')[0],ns)
lab,bp,finalize=ns['lab'],ns['build_pe'],ns['finalize']
inv=json.loads((P/'full-audit/instruction-candidates.json').read_text());row=next(x for x in inv if x['system']=='me'and x['name']=='rt.sys');base=Path(row['path']).read_bytes();p=lab.pefile.PE(data=base);q=lab.pefile.PE(data=base)
assert p.OPTIONAL_HEADER.ImageBase==0x10000 and p.OPTIONAL_HEADER.Subsystem==1
restore='push edx;pushfd;pop edx;and edx,0xfffffdff;test byte ptr [esp+5],2;jz apply;or edx,0x200;apply:mov [esp+4],edx;pop edx;popfd'
specs=[
 {'kind':'publication','head':0x101c,'CAS':0x1034,'resume':0x1050,'target':0x13754,'operation':'conditional protected XCHG','body':'pushfd;cli;mov ecx,[0x13750];mov [ebp-4],ecx;mov eax,[ecx];mov [ebp-8],eax;mov edx,0x13754;cmp eax,[edx];je store;mov eax,[edx];cmp eax,ecx;je done;mov [ecx],eax;mov [ebp-8],eax;store:mov eax,ecx;xchg [edx],eax;mov eax,ecx;done:popfd;cmp eax,ecx','conditions':'Desired-node global remains stable during the operation; preserve next-link publication order and the original already-published result case.'},
 {'kind':'coalescing-increment','head':0x121e,'CAS':0x1232,'resume':0x1242,'target':0x13728,'operation':'conditional protected LOCK INC','body':'pushfd;cli;lea esi,[edi+1];mov [ebp-4],edi;mov [ebp-8],esi;mov edx,0x13728;mov eax,[edx];cmp eax,edi;je advance;cmp eax,esi;je done;mov edi,eax;lea esi,[edi+1];mov [ebp-4],edi;mov [ebp-8],esi;advance:lock inc dword ptr [edx];mov eax,esi;done:mov ecx,esi;popfd;cmp esi,eax','conditions':'If another update already reached the desired successor, do not increment again. Full saved expected/desired values retained.'},
 {'kind':'drain','head':0x1e8b,'CAS':0x1e96,'resume':0x1eb4,'target':0x13754,'operation':'conditional protected XCHG','body':'pushfd;cli;mov edx,0x13754;mov eax,[edx];cmp eax,[ebp-4];je exchange;test eax,eax;jz done;mov esi,eax;mov [ebp-4],eax;exchange:xor ecx,ecx;xchg [edx],ecx;done:mov ecx,0;mov eax,0;popfd;test eax,eax','conditions':'If another consumer has already cleared the head, retain the original ESI and saved expected value; do not replace them by a zero exchange result.'},
 {'kind':'conditional-API','head':0x279e,'CAS':0x279e,'resume':0x27a5,'target':None,'operation':'protected CMP/JNE/XCHG conditional fallback','body':'pushfd;cli;cmp eax,[edx];jne failure;push ecx;xchg [edx],ecx;mov eax,ecx;pop ecx;jmp finished;failure:mov eax,[edx];finished:'+restore+';mov edx,[ebp+8]','conditions':'Keep the full comparison, old return, success flags and original output-pointer/boolean API behavior; XCHG executes only on a matching comparand.'}
]
# A whole-loop shortcut is used only if IF was already clear on entry. With
# IF=1, retain the original loop, loads, branches and publication ordering,
# replacing only each atomic instruction with its protected 386 equivalent.
# This avoids assuming that the desired-node global cannot change on an IRQ.
emu='pushfd;cli;cmp eax,[edx];jne emu_failure;mov [edx],ecx;jmp emu_flags;emu_failure:mov eax,[edx];emu_flags:'+restore
slow={
 'publication':'retry:mov eax,[0x13750];mov [ebp-4],eax;mov ecx,[eax];mov [ebp-8],ecx;mov eax,[ebp-8];mov ecx,[ebp-4];mov edx,0x13754;'+emu+';jne observed;mov eax,ecx;observed:mov ecx,[0x13750];cmp eax,ecx;je 0x1050;mov edx,[0x13754];mov [ecx],edx;jmp retry',
 'coalescing-increment':'retry:lea esi,[edi+1];mov [ebp-4],edi;mov [ebp-8],esi;mov eax,[ebp-4];mov ecx,[ebp-8];mov edx,0x13728;'+emu+';jne observed;mov eax,ecx;observed:cmp esi,eax;je 0x1242;mov edi,eax;jmp retry',
 'drain':'retry:mov eax,[ebp-4];mov ecx,[ebp-8];mov edx,0x13754;'+emu+';jne observed;mov eax,ecx;observed:test eax,eax;je 0x1eb4;mov esi,[0x13754];mov [ebp-4],esi;test esi,esi;jne retry;jmp 0x1eaf'
}
for x in specs:
 if x['kind']in slow:
  fast=x['body'].replace('pushfd;cli;','pushfd;test byte ptr [esp+1],2;jnz generic;cli;',1)
  x['body']=fast+';jmp '+hex(x['resume'])+';generic:popfd;'+slow[x['kind']]
  x['conditions']='Whole-loop native shortcut requires incoming IF=0, one CPU and no NMI/DMA mutation. IF=1 retains the original algorithm with only each atomic access protected; original loads and decisions remain.'
b=bytearray(base);last=max(q.sections,key=lambda s:s.VirtualAddress);assert last is max(q.sections,key=lambda s:s.PointerToRawData+s.SizeOfRawData)
relocs={(e.type,e.rva)for bl in getattr(q,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type};orels={e.rva for bl in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in bl.entries if e.type==3}
b.extend(bytes(-len(b)%16));here=lambda:last.VirtualAddress+len(b)-last.PointerToRawData
sites=[]
for x in specs:
 head=x['head'];ins,n=bp.instructions(p.get_data(head,32),head,5);assert all(not i.group(lab.capstone.CS_GRP_CALL)and not i.group(lab.capstone.CS_GRP_JUMP)for i in ins)
 # Relocated absolute operands in stolen instructions are moved by bp.relocate;
 # their original relocation fields are removed when installing the gateway.
 ci=next(lab.MD.disasm(p.get_data(x['CAS'],15),x['CAS']));assert ci.mnemonic=='lock cmpxchg'
 conflicts=[];md=lab.capstone.Cs(lab.capstone.CS_ARCH_X86,lab.capstone.CS_MODE_32);md.detail=True;md.skipdata=True
 for sec in p.sections:
  if not sec.Characteristics&0x20000000:continue
  for i in md.disasm(sec.get_data()[:sec.Misc_VirtualSize],sec.VirtualAddress):
   if i.id and(i.group(lab.capstone.CS_GRP_CALL)or i.group(lab.capstone.CS_GRP_JUMP))and i.operands and i.operands[0].type==lab.capstone.x86.X86_OP_IMM and head<i.operands[0].imm<head+n:conflicts.append(hex(i.address))
 assert not conflicts
 entry=here();native=entry+128;nc,nr=bp.relocate(ins,native,head+n,orels);fallback=native+len(nc)
 fb=lab.asm(x['body'],fallback);fb+=lab.jump(fallback+len(fb),x['resume']);guard=bp.guard(entry,native,fallback);assert len(guard)<=128
 fr=[]
 for i in lab.MD.disasm(fb,fallback):
  for a in i.operands:
   if a.type==lab.capstone.x86.X86_OP_IMM and a.imm in [0x13750,0x13754,0x13728]:fr.append(i.address+i.imm_offset)
   if a.type==lab.capstone.x86.X86_OP_MEM and not a.mem.base and not a.mem.index and a.mem.disp in [0x13750,0x13754,0x13728]:fr.append(i.address+i.disp_offset)
 b.extend(guard.ljust(128,b'\x90')+nc+fb);b.extend(bytes(-len(b)%16));off=q.get_offset_from_rva(head);b[off:off+n]=lab.jump(head,entry).ljust(n,b'\x90')
 relocs={r for r in relocs if not head<=r[1]<head+n};relocs|={(3,v)for v in nr+fr}
 mode={}
 if x['kind']in slow:
  branch=next(i for i in lab.MD.disasm(fb,fallback)if i.mnemonic in ['jne','jnz'])
  mode={'IF0_native_shortcut':fallback,'IF1_original_algorithm':branch.operands[0].imm}
 sites.append({**x,'entry_rva':head,'guard_rva':entry,'native_rva':native,'fallback_rva':fallback,'resume_rva':x['resume'],'native_resume_rva':head+n,'original_span':p.get_data(head,n).hex(),'guard_hex':guard.hex(),'native_hex':nc.hex(),'fallback_hex':fb.hex(),'new_relocations':fr,'known_stolen_interior_targets':conflicts,**mode})
out=finalize(b,q,relocs,last,here(),len(b));dest=O/'PE/me/rt.sys';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(out);assert lab.pefile.PE(data=out).verify_checksum()
record={'system':'me','file':'rt.sys','source':row['path'],'source_sha256':lab.sha(base),'baseline':row['path'],'baseline_sha256':lab.sha(base),'output':str(dest),'output_sha256':lab.sha(out),'sites':sites}
(O/'build.json').write_text(json.dumps([record],indent=2));print('Prepared four condition-preserving RT fallbacks',flush=True)

