from pathlib import Path
import sys,json,struct,hashlib
R=Path(r'C:\Users\user\Downloads');T=Path(r'C:\Users\user\AppData\Local\Temp');P=R/'386-direct-kernel-lab';O=P/'r6/compact-imports';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import pefile,capstone
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32);md.detail=True;align=lambda n,a:(n+a-1)//a*a
for label,folder in [('GLU','graphics-selector'),('XADD','second-pass/xadd')]:
 destroot=O/label;destroot.mkdir(exist_ok=True);reports=[]
 for r in json.loads((P/'r6'/folder/'build.json').read_text()):
  source=Path(r['output']);b=source.read_bytes();p=pefile.PE(data=b);rv=r['init_entry_rva'];code=bytearray(p.get_data(rv,r['stub_bytes']));old=p.OPTIONAL_HEADER.DATA_DIRECTORY[1].VirtualAddress;assert old==rv+0x1000
  descriptor=align(rv+len(code),4);delta=old-descriptor;last=p.sections[-1];blob=bytearray(p.get_data(old,last.VirtualAddress+last.Misc_VirtualSize-old));iat=r['virtualprotect_iat_rva'];assert old<=iat<old+len(blob)
  def shifted(value):return value-delta if old<=value<old+len(blob)else value
  for i in p.DIRECTORY_ENTRY_IMPORT:
   offset=i.struct.get_file_offset()-p.get_offset_from_rva(old);assert 0<=offset<len(blob)-20
   for field in ['OriginalFirstThunk','Name','FirstThunk']:
    value=getattr(i.struct,field);at=i.struct.get_field_absolute_offset(field)-p.get_offset_from_rva(old);struct.pack_into('<I',blob,at,shifted(value))
   for table in [i.struct.OriginalFirstThunk,i.struct.FirstThunk]:
    if not old<=table<old+len(blob):continue
    at=table-old
    while(value:=struct.unpack_from('<I',blob,at)[0]):struct.pack_into('<I',blob,at,shifted(value));at+=4
  patched=0
  for i in md.disasm(code,rv):
   if i.mnemonic=='call'and i.operands[0].type==capstone.x86.X86_OP_MEM and i.operands[0].mem.disp==iat:
    assert i.disp_size==4;struct.pack_into('<I',code,i.address-rv+i.disp_offset,iat-delta);patched+=1
  assert patched==2
  # Every terminal path leaves the initializer before the former zero gap.
  ii=list(md.disasm(code,rv));assert sum(i.size for i in ii)==len(code)and ii[-1].mnemonic in ['ret','jmp']
  raw=p.get_offset_from_rva(rv);payload=bytes(code).ljust(descriptor-rv,b'\0')+blob;newend=align(raw+len(payload),p.OPTIONAL_HEADER.FileAlignment);out=bytearray(b[:raw]+payload);out.extend(bytes(newend-len(out)))
  assert len(out)<len(b)
  struct.pack_into('<I',out,last.get_field_absolute_offset('Misc_VirtualSize'),rv-last.VirtualAddress+len(payload));struct.pack_into('<I',out,last.get_field_absolute_offset('SizeOfRawData'),len(out)-last.PointerToRawData)
  struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),align(rv+len(payload),p.OPTIONAL_HEADER.SectionAlignment));struct.pack_into('<I',out,p.OPTIONAL_HEADER.DATA_DIRECTORY[1].get_file_offset(),descriptor)
  q=pefile.PE(data=out);struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('CheckSum'),q.generate_checksum());q=pefile.PE(data=out)
  assert [(i.dll,[s.name if s.name is not None else s.ordinal for s in i.imports])for i in p.DIRECTORY_ENTRY_IMPORT]==[(i.dll,[s.name if s.name is not None else s.ordinal for s in i.imports])for i in q.DIRECTORY_ENTRY_IMPORT]
  assert not any(rv<=e.rva<old+len(blob)for block in getattr(p,'DIRECTORY_ENTRY_BASERELOC',[])for e in block.entries if e.type)
  path=destroot/r['system']/source.name;path.parent.mkdir(exist_ok=True)
  if path.exists():assert path.read_bytes()==out,'Preserve existing prototype if bytes differ'
  else:path.write_bytes(out)
  reports.append({**r,'output':str(path),'sha256':hashlib.sha256(out).hexdigest(),'prior_prototype':str(source),'prior_prototype_sha256':hashlib.sha256(b).hexdigest(),'virtualprotect_iat_rva':iat-delta,'old_import_descriptor_rva':old,'new_import_descriptor_rva':descriptor,'unused_gap_removed_bytes':delta,'file_bytes_reduced_from_R6':len(b)-len(out),'stub_instructions_changed':0,'call_operand_displacements_updated':patched,'import_symbols_and_order_preserved':True,'operation_bytes_identical_to_prior_prototype':True,'status':'Compact metadata revision; initializer and Windows loader regression required.'});print(label,r['system'],'file bytes reduced',len(b)-len(out),flush=True)
 (destroot/'build.json').write_text(json.dumps(reports,indent=2))
 test=(T/'win9x-r6-selector-tests.py').read_text().replace("O=R/'386-direct-kernel-lab/r6/graphics-selector'",'O=Path('+repr(str(destroot))+')')
 exec(compile(test,label+'-compact-import-init-regression','exec'),{'__name__':'compact_import_initializer_tests'})
