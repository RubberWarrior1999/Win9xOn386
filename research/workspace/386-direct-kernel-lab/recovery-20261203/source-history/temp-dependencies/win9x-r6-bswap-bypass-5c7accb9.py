from pathlib import Path
import sys,json,struct,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/second-pass/bswap';O.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import pefile,capstone,keystone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True;ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);align=lambda n,a:(n+a-1)//a*a
reports=[]
for r in json.loads((P/'r3/PE/build.json').read_text()):
 if r['file'].lower()!='1394bus.sys':continue
 b=Path(r['output']).read_bytes();p=pefile.PE(data=b);assert p.OPTIONAL_HEADER.Subsystem==1;sites=[]
 for old in r['sites']:
  native=list(md.disasm(bytes.fromhex(old.get('original_span','')),old['entry_rva']))
  if not any(i.mnemonic=='bswap'for i in native)or old.get('unconditional_relocation')or old['resume_rva']-old['entry_rva']<5:continue
  raw=p.get_data(old['entry_rva'],5);i=next(md.disasm(raw,old['entry_rva']),None)
  if i is None or i.mnemonic!='jmp'or i.operands[0].type!=capstone.x86.X86_OP_IMM or i.operands[0].imm!=old['guard_rva']:continue
  payload=b'\xe9'+struct.pack('<i',old['fallback_rva']-old['entry_rva']-5)
  sites.append({**old,'old_entry_hex':raw.hex(),'replacement_entry_hex':payload.hex(),'new_hot_CPU_selector':False,'trampoline_edges_removed':1,'helper_reintegrated':False})
 if not sites:continue
 last=p.sections[-1];raw=align(len(b),p.OPTIONAL_HEADER.FileAlignment);rv=last.VirtualAddress+raw-last.PointerToRawData;assert last.VirtualAddress==max(s.VirtualAddress for s in p.sections)and last.Characteristics&0x20000000
 code=['pushfd','pushad','pushfd','pop ecx','mov eax,ecx','xor eax,0x40000','push eax','popfd','pushfd','pop eax','push ecx','popfd','xor eax,ecx','test eax,0x40000','jnz done','call getpc','getpc:','pop ebx','sub ebx,0x12345678']
 for site in sites:
  payload=bytes.fromhex(site['replacement_entry_hex']);code += [f'mov dword ptr [ebx+{site["entry_rva"]}],{int.from_bytes(payload[:4],"little")}',f'mov byte ptr [ebx+{site["entry_rva"]+4}],{payload[4]}']
 code+=['done:','popad','popfd',f'jmp {p.OPTIONAL_HEADER.AddressOfEntryPoint}'];trial=bytes(ks.asm('; '.join(code),addr=rv)[0]);pc=next(i.address+i.size for i in md.disasm(trial,rv)if i.mnemonic=='call');code=[f'sub ebx,{pc}'if x=='sub ebx,0x12345678'else x for x in code];machine=bytes(ks.asm('; '.join(code),addr=rv)[0]);assert len(machine)==len(trial)
 out=bytearray(b.ljust(raw,b'\0')+machine.ljust(align(len(machine),p.OPTIONAL_HEADER.FileAlignment),b'\0'));struct.pack_into('<I',out,last.get_field_absolute_offset('Misc_VirtualSize'),rv-last.VirtualAddress+len(machine));struct.pack_into('<I',out,last.get_field_absolute_offset('SizeOfRawData'),len(out)-last.PointerToRawData);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint'),rv);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(rv+len(machine),p.OPTIONAL_HEADER.SectionAlignment));q=pefile.PE(data=out);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),q.generate_checksum())
 dest=O/r['system']/'1394BUS.SYS';dest.parent.mkdir(exist_ok=True);dest.write_bytes(out)
 reports.append({'system':r['system'],'file':'1394BUS.SYS','baseline':r['output'],'source':r['source'],'baseline_sha256':hashlib.sha256(b).hexdigest(),'output':str(dest),'sha256':hashlib.sha256(out).hexdigest(),'sites':sites,'init_rva':rv,'original_init_rva':p.OPTIONAL_HEADER.AddressOfEntryPoint,'init_bytes':len(machine),'BSWAP_helpers_inlined':0,'CPU_selectors_bypassed_on_386':len(sites),'per_execution_trampoline_edges_removed':len(sites),'native_486_original_sections_preserved_on_disk':True,'scope':'Kernel DriverEntry-only AC selector. 386 changes each verified existing JMP to go directly to its already validated fallback. No 486+ operation bytes changed. Small displaced entries and unresolved ownership are excluded.'})
(O/'build.json').write_text(json.dumps(reports,indent=2));print(json.dumps([{'system':r['system'],'BSWAP_sites':len(r['sites'])}for r in reports]),flush=True)
