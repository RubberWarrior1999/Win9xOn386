from pathlib import Path
import json,sys,struct,hashlib,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/graphics-selector';O.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')]
import pefile,keystone
ks=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);align=lambda n,a:(n+a-1)//a*a
reports=[]
for f in (P/'r6/arithmetic').glob('*.json'):
 r=json.loads(f.read_text())
 if not isinstance(r,dict)or not any(x['name'].lower()=='glu32.dll'for x in r.get('aliases',[])):continue
 sites=[s for s in r['sites']if s['safe']and s['kind'].startswith('IMUL')]
 if not sites:continue
 b=Path(r['source']).read_bytes();p=pefile.PE(data=b);assert p.FILE_HEADER.Characteristics&0x2000
 ep=p.OPTIONAL_HEADER.AddressOfEntryPoint
 last=p.sections[-1];section_end=last.get_file_offset()+40;new_section=section_end+40<=min(s.PointerToRawData for s in p.sections if s.SizeOfRawData)
 raw=align(len(b),p.OPTIONAL_HEADER.FileAlignment)
 if new_section:rv=align(max(s.VirtualAddress+max(s.Misc_VirtualSize,s.SizeOfRawData)for s in p.sections),p.OPTIONAL_HEADER.SectionAlignment)
 else:
  assert last.VirtualAddress==max(s.VirtualAddress for s in p.sections)and last.Characteristics&0x20000000
  rv=last.VirtualAddress+raw-last.PointerToRawData
 old_desc=[]
 for entry in p.DIRECTORY_ENTRY_IMPORT:
  assert entry.struct.OriginalFirstThunk,'Bound IAT without ILT needs separate reconstruction'
  old_desc.append(entry.struct.__pack__())
 descriptor=rv+0x1000;blob=bytearray(b''.join(old_desc)+b'\0'*40);cur=len(blob)
 def put(data):
  global cur
  at=cur;blob.extend(data);cur+=len(data);return descriptor+at
 dll=put(b'KERNEL32.dll\0');hint=put(b'\0\0VirtualProtect\0');ilt=put(struct.pack('<II',hint,0));iat=put(struct.pack('<II',hint,0))
 struct.pack_into('<5I',blob,len(old_desc)*20,ilt,0,0,dll,iat)
 code=['pushfd','pushad','cmp dword ptr [esp+44],1','jne done','mov ebx,dword ptr [esp+40]','pushfd','pop ecx','mov eax,ecx','xor eax,0x40000','push eax','popfd','pushfd','pop eax','push ecx','popfd','xor eax,ecx','test eax,0x40000','jnz done','sub esp,4','mov ebp,esp']
 grouped=collections.defaultdict(list)
 for s in sites:
  assert p.get_data(s['rva'],len(bytes.fromhex(s['bytes'])))==bytes.fromhex(s['bytes'])
  sec=p.get_section_by_rva(s['rva']);grouped[sec.VirtualAddress].append(s)
 for n,(va,ss)in enumerate(grouped.items()):
  sec=p.get_section_by_rva(va);size=max(sec.Misc_VirtualSize,sec.SizeOfRawData)
  code += [f'lea eax,[ebx+{va}]','push ebp','push 0x40',f'push {size}','push eax',f'call dword ptr [ebx+{iat}]','test eax,eax',f'jz section_{n}_done']
  for s in ss:
   payload=bytes.fromhex(s['replacement']);at=s['rva']
   while payload:
    width=4 if len(payload)>=4 else 2 if len(payload)>=2 else 1;value=int.from_bytes(payload[:width],'little')
    code.append(f'mov { {1:"byte",2:"word",4:"dword"}[width] } ptr [ebx+{at}],{value}')
    at+=width;payload=payload[width:]
  code += [f'lea eax,[ebx+{va}]','mov edx,dword ptr [ebp]','push ebp','push edx',f'push {size}','push eax',f'call dword ptr [ebx+{iat}]',f'section_{n}_done:']
 code+=['mov esp,ebp','add esp,4','done:','popad','popfd']
 code+= [f'jmp {ep}']if ep else['mov eax,1','ret 12']
 machine=bytes(ks.asm(';\n'.join(code),addr=rv)[0]);assert len(machine)<0x1000
 payload=machine.ljust(0x1000,b'\0')+blob;out=bytearray(b.ljust(raw,b'\0')+payload.ljust(align(len(payload),p.OPTIONAL_HEADER.FileAlignment),b'\0'))
 if new_section:
  struct.pack_into('<8s6I2HI',out,section_end,b'.386ini',len(payload),rv,align(len(payload),p.OPTIONAL_HEADER.FileAlignment),raw,0,0,0,0,0xe0000060)
  struct.pack_into('<H',out,p.FILE_HEADER.get_field_absolute_offset('NumberOfSections'),p.FILE_HEADER.NumberOfSections+1)
 else:
  struct.pack_into('<I',out,last.get_field_absolute_offset('Misc_VirtualSize'),rv-last.VirtualAddress+len(payload))
  struct.pack_into('<I',out,last.get_field_absolute_offset('SizeOfRawData'),len(out)-last.PointerToRawData)
 struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('AddressOfEntryPoint'),rv);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(rv+len(payload),p.OPTIONAL_HEADER.SectionAlignment))
 di=p.OPTIONAL_HEADER.DATA_DIRECTORY[1].get_file_offset();struct.pack_into('<II',out,di,descriptor,(len(old_desc)+2)*20)
 for idx in [11,12]:struct.pack_into('<II',out,p.OPTIONAL_HEADER.DATA_DIRECTORY[idx].get_file_offset(),0,0)
 # New stub is position independent: it uses HINSTANCE plus RVAs, with no new loader relocations.
 pp=pefile.PE(data=out);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),pp.generate_checksum())
 for alias in r['aliases']:
  dest=O/alias['system']/'GLU32.DLL';dest.parent.mkdir(exist_ok=True);dest.write_bytes(out)
  report={'system':alias['system'],'source':r['source'],'source_sha256':hashlib.sha256(b).hexdigest(),'output':str(dest),'sha256':hashlib.sha256(out).hexdigest(),'native_entry_rva':ep,'init_entry_rva':rv,'virtualprotect_iat_rva':iat,'sites':sites,'stub_bytes':len(machine),'original_site_bytes_preserved_on_disk':True,'selection':'DLL_PROCESS_ATTACH only; EFLAGS.AC mutability selects 386. 486 without CPUID and later CPUs run original arithmetic. No instruction-local selector.','entry_completion':'Jump to original entry if present; otherwise return TRUE with stdcall cleanup.','status':'Experimental initialization prototype, not integrated into ISOs or claimed guest validated.'}
  reports.append(report)
(O/'build.json').write_text(json.dumps(reports,indent=2));print(json.dumps([{'system':r['system'],'sites':len(r['sites']),'stub':r['stub_bytes']}for r in reports]),flush=True)
