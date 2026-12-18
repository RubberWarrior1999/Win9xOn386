from pathlib import Path
import json,sys,struct,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/second-pass';O.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import pefile,capstone,keystone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True;ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);align=lambda n,a:(n+a-1)//a*a
out=[]
for r in json.loads((P/'r4/build.json').read_text()):
 if r['file'].lower()!='acpi.sys':continue
 s=r['sites'][0];b=Path(r['output']).read_bytes();p=pefile.PE(data=b);base=p.OPTIONAL_HEADER.ImageBase;head=s['entry_rva'];resume=s['resume_rva'];capacity=resume-head
 original=bytes.fromhex(s['fallback_hex']);ii=list(md.disasm(original,s['fallback_rva']));assert ii[-1].mnemonic=='jmp'and ii[-1].operands[0].imm==resume
 body=original[:-ii[-1].size];assert len(body)==capacity-1
 # Encode the existing MOV immediate as LEA of the same absolute value.
 # It remains one instruction, 2 nominal execution clocks, with no memory read or flag change.
 mov=next(i for i in ii[:-1]if i.mnemonic=='mov'and len(i.bytes)==5 and i.bytes[0]in range(0xb8,0xc0))
 k=mov.address-s['fallback_rva'];reg=mov.bytes[0]-0xb8
 payload=body[:k]+bytes([0x8d,0x05|(reg<<3)])+body[k+1:];assert len(payload)==capacity
 mapping=list(range(len(body)));mapping[k:k+1]=[None,None]
 # The absolute pointer has already been relocated by the original PE loader.
 # Copy those bytes from the loaded old helper; do not introduce a new absolute relocation.
 last=p.sections[-1];end=last.get_file_offset()+40;new_section=end+40<=min(z.PointerToRawData for z in p.sections if z.SizeOfRawData)
 raw=align(len(b),p.OPTIONAL_HEADER.FileAlignment)
 if new_section:rv=align(max(z.VirtualAddress+max(z.Misc_VirtualSize,z.SizeOfRawData)for z in p.sections),p.OPTIONAL_HEADER.SectionAlignment)
 else:
  assert last.VirtualAddress==max(z.VirtualAddress for z in p.sections)and last.Characteristics&0x20000000
  rv=last.VirtualAddress+raw-last.PointerToRawData
 code=['pushfd','pushad','pushfd','pop ecx','mov eax,ecx','xor eax,0x40000','push eax','popfd','pushfd','pop eax','push ecx','popfd','xor eax,ecx','test eax,0x40000','jnz done','call getpc','getpc:','pop ebx']
 # Use a full-width placeholder so branch relaxation cannot change the PIC return RVA.
 code.append('sub ebx,0x12345678')
 for at,(value,source_at)in enumerate(zip(payload,mapping)):
  if source_at is None:code.append(f'mov byte ptr [ebx+{head+at}],{value}')
  else:code += [f'mov al,byte ptr [ebx+{s["fallback_rva"]+source_at}]',f'mov byte ptr [ebx+{head+at}],al']
 code+=['done:','popad','popfd',f'jmp {p.OPTIONAL_HEADER.AddressOfEntryPoint}']
 trial=bytes(ks.asm('; '.join(code),addr=rv)[0]);pc=next(i.address+i.size for i in md.disasm(trial,rv)if i.mnemonic=='call')
 code=[f'sub ebx,{pc}'if q=='sub ebx,0x12345678'else q for q in code]
 machine=bytes(ks.asm('; '.join(code),addr=rv)[0]);assert len(machine)==len(trial)and len(machine)<4096
 result=bytearray(b.ljust(raw,b'\0')+machine.ljust(align(len(machine),p.OPTIONAL_HEADER.FileAlignment),b'\0'))
 if new_section:
  struct.pack_into('<8s6I2HI',result,end,b'.386ini',len(machine),rv,align(len(machine),p.OPTIONAL_HEADER.FileAlignment),raw,0,0,0,0,0x60000020)
  struct.pack_into('<H',result,p.FILE_HEADER.get_field_absolute_offset('NumberOfSections'),p.FILE_HEADER.NumberOfSections+1)
 else:
  struct.pack_into('<I',result,last.get_field_absolute_offset('Misc_VirtualSize'),rv-last.VirtualAddress+len(machine))
  struct.pack_into('<I',result,last.get_field_absolute_offset('SizeOfRawData'),len(result)-last.PointerToRawData)
 struct.pack_into('<I',result,p.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint'),rv);struct.pack_into('<I',result,p.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(rv+len(machine),p.OPTIONAL_HEADER.SectionAlignment))
 pp=pefile.PE(data=result);struct.pack_into('<I',result,p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),pp.generate_checksum())
 dest=O/r['system']/'ACPI.SYS';dest.parent.mkdir(exist_ok=True);dest.write_bytes(result)
 report={'system':r['system'],'file':'ACPI.SYS','baseline':r['output'],'baseline_sha256':hashlib.sha256(b).hexdigest(),'output':str(dest),'sha256':hashlib.sha256(result).hexdigest(),'site':s,'source_block_rva':head,'resume_rva':resume,'capacity':capacity,'old_helper_body_bytes':len(body),'potential_spare_byte':capacity-len(body),'inlined_payload_hex':payload.hex(),'inlined_payload_bytes':len(payload),'no_executed_padding':True,'encoding_change':'MOV r32,imm32 to LEA r32,[absolute disp32], same value/flags and no memory access; adds one real displacement byte.','init_rva':rv,'original_init_rva':p.OPTIONAL_HEADER.AddressOfEntryPoint,'init_bytes':len(machine),'on_disk_original_sections_preserved':True,'native_486_path_preserved':True,'per_operation_cpu_selector_after_386_init':False,'direct_trampoline_edges_removed_per_execution':3,'helper_routines_reintegrated':1,'status':'Experimental, actual initializer and block equivalence tests required; no ISO integration yet.'}
 out.append(report)
(O/'build.json').write_text(json.dumps(out,indent=2));print(json.dumps([{'system':r['system'],'block':r['capacity'],'body':r['old_helper_body_bytes'],'init':r['init_bytes']}for r in out]),flush=True)
