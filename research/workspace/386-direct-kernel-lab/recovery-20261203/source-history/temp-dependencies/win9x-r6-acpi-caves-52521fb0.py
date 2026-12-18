from pathlib import Path
import sys,json,struct,hashlib
R=Path(r'C:\Users\user\Downloads');T=Path(r'C:\Users\user\AppData\Local\Temp');P=R/'386-direct-kernel-lab';O=P/'r6/second-pass/acpi-caves-v2';O.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import pefile,keystone,capstone
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True;reports=[]
for r in json.loads((P/'r6/second-pass/build.json').read_text()):
 b=Path(r['baseline']).read_bytes();p=pefile.PE(data=b);s=r['site'];head=s['entry_rva'];helper=s['fallback_rva'];payload=bytes.fromhex(r['inlined_payload_hex'])
 assert bytes.fromhex(s['fallback_hex'])[:3]==b'\x9c\xfa\xb9'and len(payload)==24 and payload[:4]==b'\x9c\xfa\x8d\x0d'
 metadata=json.loads((P/'r6/space-map'/(r['system']+'-acpi.sys.json')).read_text());caves=[(z['start'],z['length'])for z in metadata['regions']if z['kind']=='reserved selector padding'];caves.sort()
 assert sum(n for a,n in caves)==99
 # Prove these producer-owned intervals are unreachable from each old guard.
 for z in metadata['regions']:
  if z['kind']!='active CPU selector':continue
  ii=list(md.disasm(p.get_data(z['start'],z['length']),z['start']));assert ii[-1].mnemonic=='jmp'
  for i in ii:
   if i.mnemonic.startswith('j')or i.mnemonic=='call':
    if i.operands[0].type==capstone.x86.X86_OP_IMM:assert not any(a<=i.operands[0].imm<a+n for a,n in caves)
 rels={e.rva for block in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type};exports={e.address for e in getattr(getattr(p,'DIRECTORY_ENTRY_EXPORT',None),'symbols',[])}
 for a,n in caves:assert p.get_data(a,n)==b'\x90'*n and not any(a<=x<a+n for x in rels|exports)
 items=[('label','entry'),('asm','pushfd'),('asm','pushad'),('asm','pushfd'),('asm','pop ecx'),('asm','mov eax,ecx'),('asm','xor eax,0x40000'),('asm','push eax'),('asm','popfd'),('asm','pushfd'),('asm','pop eax'),('asm','push ecx'),('asm','popfd'),('xor_placeholder','xor eax,ecx'),('asm','test eax,0x40000'),('jcc','done'),('call','getpc'),('label','getpc'),('asm','pop ebx'),('pic','sub ebx,0x12345678'),('asm','push es'),('asm','push ds'),('asm','pop es'),('asm','cld'),('asm',f'lea esi,[ebx+{helper}]'),('asm',f'lea edi,[ebx+{head}]'),('asm','movsw'),('asm','mov word ptr [edi],0x0d8d'),('asm','add edi,2'),('asm','inc esi'),('asm','push 5'),('asm','pop ecx'),('asm','rep movsd'),('asm','pop es'),('label','done'),('asm','popad'),('asm','popfd'),('exit',r['original_init_rva'])]
 def encode(assembly,address=0):
  if assembly=='movsw':return b'\x66\xa5'
  if assembly=='rep movsd':return b'\xf3\xa5'
  if assembly=='push es':return b'\x06'
  if assembly=='push ds':return b'\x1e'
  if assembly=='pop es':return b'\x07'
  return bytes(ks.asm(assembly,addr=address)[0])
 compact=[]
 for kind,value in items:
  if value=='test eax,0x40000':compact.append(('asm','test eax,eax'))
  elif value=='add edi,2':compact.extend([('asm','inc edi'),('asm','inc edi')])
  else:compact.append(('asm'if kind=='xor_placeholder'else kind,value))
 items=compact
 lengths=lambda item:0 if item[0]=='label'else 6 if item[0]=='jcc'else 5 if item[0]in ['call','exit']else len(encode(item[1]))
 assigned=[];labels={};pending=[];ci=0;off=0;links=[]
 for item in items:
  if item[0]=='label':pending.append(item[1]);continue
  n=lengths(item);reserve=0 if item[0]=='exit'else 5
  if off+n+reserve>caves[ci][1]:
   assert caves[ci][1]-off>=5;old=caves[ci][0]+off;ci+=1;assert ci<len(caves),('Initializer does not fit proven padding',caves,off,item,sum(n for a,i,n in assigned));links.append((old,caves[ci][0]));off=0
  address=caves[ci][0]+off
  for label in pending:labels[label]=address
  pending=[];assigned.append((address,item,n));off+=n
 pc=next(a+5 for a,i,n in assigned if i[0]=='call');out=bytearray(b);used=set()
 def write(at,data):
  assert all(any(a<=at+j<a+n for a,n in caves)for j in range(len(data)));offset=p.get_offset_from_rva(at);out[offset:offset+len(data)]=data;used.update(range(at,at+len(data)))
 for a,(kind,value),n in assigned:
  if kind=='jcc':data=b'\x0f\x85'+struct.pack('<i',labels[value]-a-6)
  elif kind=='call':data=b'\xe8'+struct.pack('<i',labels[value]-a-5)
  elif kind=='exit':data=b'\xe9'+struct.pack('<i',value-a-5)
  else:data=encode(f'sub ebx,{pc}'if kind=='pic'else value,a)
  assert len(data)==n;write(a,data)
 for a,target in links:write(a,b'\xe9'+struct.pack('<i',target-a-5))
 struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint'),labels['entry']);q=pefile.PE(data=out);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),q.generate_checksum());assert len(out)==len(b)
 dest=O/r['system']/'ACPI.SYS';dest.parent.mkdir(exist_ok=True);dest.write_bytes(out)
 reports.append({**r,'output':str(dest),'sha256':hashlib.sha256(out).hexdigest(),'init_rva':labels['entry'],'init_bytes':sum(n for a,i,n in assigned),'padding_bytes_reused':len(used),'padding_bytes_available':99,'initializer_link_jumps':len(links),'binary_size_change':0,'caves':caves,'init_copy':'CLD; MOVSW copies PUSHFD/CLI; write 8D0D LEA opcode; skip old B9; REP MOVSD copies the 20 already relocated remaining bytes. PUSHAD/POPAD and outer PUSHFD/POPFD preserve ESI/EDI/ECX/DF and all other state.','status':'New zero-growth revision; actual initializer and block regression required.'});print(r['system'],'reused',len(used),'of 99 bytes; file growth',len(out)-len(b),flush=True)
(O/'build.json').write_text(json.dumps(reports,indent=2))
test=(T/'win9x-r6-inline-tests.py').read_text().replace("OUT=P/'r6/second-pass'","OUT=P/'r6/second-pass/acpi-caves-v2'")
exec(compile(test,'ACPI-padding-initializer-and-block-regression','exec'),globals())
