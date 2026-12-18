from pathlib import Path
import json,sys,hashlib,struct
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx'
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import pefile,capstone,keystone
K=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);MD=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);MD.detail=True
align=lambda n,a:(n+a-1)//a*a
reports=[]
for baseline in json.loads((O/'baseline.json').read_text()):
 if baseline['file']!='smc8020m.sys':continue
 r=json.loads((O/'pe-resolved'/(baseline['sha256']+'.json')).read_text());assert r['resolver_revision']==3 and r['unresolved_count']==0
 sites=[s for s in r['sites']if s['all_entry_precondition_proved']];assert len(sites)==2
 b=Path(baseline['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==baseline['sha256'];pe=pefile.PE(data=b);header=pe.sections[-1].get_file_offset()+40;first=min(s.PointerToRawData for s in pe.sections if s.SizeOfRawData);assert header+40<=first
 assert not pe.OPTIONAL_HEADER.DATA_DIRECTORY[4].Size,'Authenticode file needs separate treatment';native=pe.OPTIONAL_HEADER.AddressOfEntryPoint
 rv=align(max(s.VirtualAddress+max(s.Misc_VirtualSize,s.SizeOfRawData)for s in pe.sections),pe.OPTIONAL_HEADER.SectionAlignment);raw=align(len(b),pe.OPTIONAL_HEADER.FileAlignment)
 asm=['pushfd','pushad','pushfd','pop ecx','mov edx,ecx','xor edx,0x40000','push edx','popfd','pushfd','pop edx','push ecx','popfd','xor edx,ecx','test edx,0x40000','jnz done','cli','call anchor','anchor:','pop ebx','sub ebx,anchor']
 payloads=[]
 for s in sites:
  a=s['address'];old=bytes.fromhex(s['original_bytes']);new=bytes.fromhex(s['replacement_bytes']);assert len(old)==len(new)==5 and old[:2]==new[:2]and pe.get_data(a,5)==old
  mov=a+2;following=pe.get_data(a+5,1);blob=new[2:]+following;assert mov//4096==(mov+3)//4096
  value=int.from_bytes(blob,'little');asm.append(f'mov dword ptr [ebx+{mov}],{value}');payloads.append({'prefix_rva':a,'instruction_rva':mov,'original_instruction':old[2:].hex(),'replacement_instruction':new[2:].hex(),'write_bytes':blob.hex(),'unchanged_adjacent_byte':following.hex(),'proved_entry_record':str(O/'pe-resolved'/(baseline['sha256']+'.json'))})
 asm+=['done:','popad','popfd',f'jmp {native}'];code=bytes(K.asm('; '.join(asm),addr=rv)[0]);instructions=list(MD.disasm(code,rv));pop=next(i for i in instructions if i.mnemonic=='pop'and i.op_str=='ebx');sub=next(i for i in instructions if i.mnemonic=='sub'and i.op_str.startswith('ebx,'));assert sub.operands[1].imm==pop.address
 out=bytearray(b.ljust(raw,b'\0')+code.ljust(align(len(code),pe.OPTIONAL_HEADER.FileAlignment),b'\0'))
 struct.pack_into('<8s6I2HI',out,header,b'.386ini',len(code),rv,align(len(code),pe.OPTIONAL_HEADER.FileAlignment),raw,0,0,0,0,0x62000020)
 struct.pack_into('<H',out,pe.FILE_HEADER.get_field_absolute_offset('NumberOfSections'),pe.FILE_HEADER.NumberOfSections+1);struct.pack_into('<I',out,pe.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint'),rv);struct.pack_into('<I',out,pe.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(rv+len(code),pe.OPTIONAL_HEADER.SectionAlignment))
 q=pefile.PE(data=out);struct.pack_into('<I',out,pe.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),q.generate_checksum());q=pefile.PE(data=out);assert q.verify_checksum()
 for s in pe.sections:assert q.get_data(s.VirtualAddress,s.Misc_VirtualSize)==pe.get_data(s.VirtualAddress,s.Misc_VirtualSize)
 assert out[max(s.PointerToRawData+s.SizeOfRawData for s in pe.sections):len(b)]==b[max(s.PointerToRawData+s.SizeOfRawData for s in pe.sections):]
 dest=O/'build'/baseline['system']/'SMC8020M.SYS';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(out)
 record={**baseline,'baseline':baseline['path'],'output':str(dest),'output_sha256':hashlib.sha256(out).hexdigest(),'original_entry_rva':native,'initializer_rva':rv,'initializer_file_offset':raw,'initializer_bytes':code.hex(),'initializer_assembly':asm,'initializer_size':len(code),'file_growth':len(out)-len(b),'original_executable_sections_unchanged_on_disk':True,'original_section_permissions_unchanged':True,'original_debug_overlay_preserved':True,'new_relocations':0,'sites':payloads,'selection':'DriverEntry: AC-mutability test selects only architectural 386, including AMD Am386; 486 without CPUID and higher skip all site writes. No CPUID opcode or per-operation selector.','initialization_contract':'Ring-0 driver initialization with flat kernel DS/SS, resident live stack and code, exclusive image before driver publication, UP 386 with supervisor writes permitted. CLI only in the 386 initialization branch; entry EFLAGS/GPR/live stack restored.','status':'Built prototype; publication requires initializer, CPU matrix, memory/exception, cabinet and ISO validation.'};reports.append(record);print(baseline['system'],'sites',len(sites),'stub',len(code),'growth',len(out)-len(b),flush=True)
(O/'build.json').write_text(json.dumps(reports,indent=2))
