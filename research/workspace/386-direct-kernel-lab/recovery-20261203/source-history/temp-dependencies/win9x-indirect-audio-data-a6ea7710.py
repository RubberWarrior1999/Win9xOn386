from pathlib import Path
import hashlib,json,math,struct,sys
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'indirect-review';sys.path.insert(0,str(R/'xp486-cpuid/tools/python'))
import pefile,capstone,unicorn
from unicorn.x86_const import *
rows=json.loads((P/'user-cas-review/raw-user-CMPXCHG.json').read_text());out=[]
find=lambda system,name:next(r for r in rows if r['system']==system and r['file']==name)
def cpu(p):
 u=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);image=p.get_memory_mapped_image();u.mem_map(p.OPTIONAL_HEADER.ImageBase,(len(image)+4095)&~4095);u.mem_write(p.OPTIONAL_HEADER.ImageBase,image);u.mem_map(0x200000,0x10000);u.mem_map(0x300000,0x10000);return u
consumer=find('me','dsound.dll');c=pefile.PE(consumer['source']);cb=c.OPTIONAL_HEADER.ImageBase
assert c.get_data(0x44acf,22)==bytes.fromhex('8b8574feffff8b88240200008b9578feffff8b049150')
assert c.get_data(0x44b53,9)==bytes.fromhex('d905d83bafbed84d08')
for system in ['98se','me']:
 row=find(system,'dsound3d.dll');p=pefile.PE(row['source']);base=p.OPTIONAL_HEADER.ImageBase;symbol=next(e for e in p.DIRECTORY_ENTRY_EXPORT.symbols if e.name==b'CafBiquadCoeffs');assert symbol.address==0x1100
 native=find(system,'dsound.dll');np=pefile.PE(native['source']);ni=np.get_memory_mapped_image();name_rva=ni.find(b'CafBiquadCoeffs\0');assert name_rva>=0
 name_ref=ni.find(struct.pack('<I',np.OPTIONAL_HEADER.ImageBase+name_rva));assert name_ref>0 and ni[name_ref-1]==0x68
 u=cpu(c);image=p.get_memory_mapped_image();u.mem_map(base,(len(image)+4095)&~4095);u.mem_write(base,image);frame=0x208000;ctx=0x300000;table=base+symbol.address;cases=[]
 for s in row['sites']:
  if s['classification'].startswith(('relocation','declared')):continue
  at=int(s['rva'],0);cell=at&~3;index=(cell-symbol.address)//4;bits=p.get_data(cell,4);value=struct.unpack('<f',bits)[0];assert math.isfinite(value)and abs(value)<32
  u.reg_write(UC_X86_REG_EBP,frame);u.reg_write(UC_X86_REG_ESP,0x207000);u.mem_write(frame-0x18c,struct.pack('<I',ctx));u.mem_write(frame-0x188,struct.pack('<I',index));u.mem_write(ctx+0x224,struct.pack('<I',table))
  u.emu_start(cb+0x44acf,cb+0x44ae5,count=20);esp=u.reg_read(UC_X86_REG_ESP);assert esp==0x206ffc and bytes(u.mem_read(esp,4))==bits
  cases.append({'raw_opcode_rva':s['rva'],'float_cell_rva':hex(cell),'float_index':index,'float_value':value,'reader_passed_original_float_bits':True})
 out.append({'system':system,'file':'dsound3d.dll','source_sha256':row['sha256'],'classification':'floating-point coefficient data exposed as CafBiquadCoeffs','export_rva':'0x1100','native_DSound_GetProcAddress_name_push_rva':hex(name_ref-1),
  'reader_system':'me','reader_file':'dsound.dll','reader_sha256':consumer['sha256'],'reader_rva':'0x44acf..0x44ae5','reader_semantics':'load coefficient pointer from context +0x224, index by four bytes, push the float bits to a routine using FMUL on the argument',
  'cross_version_format_fixture':system!='me','cases':cases,'scope':'Targeted original Me typed-reader slice, with the corresponding SE/Me exported coefficient table. The SE case validates the shared data format using that reader; it is not a complete SE audio-engine execution or global reachability proof.'})
row=find('me','dpvvox.dll');p=pefile.PE(row['source']);base=p.OPTIONAL_HEADER.ImageBase;tables=[]
for center in [0x6e38,0x7340]:
 lo=-64;hi=256;values=[struct.unpack('<f',p.get_data(center+4*i,4))[0]for i in range(lo,hi+1)];errors=[abs(v-math.cos(math.pi*i/128))for i,v in zip(range(lo,hi+1),values)];assert max(errors)<8e-8
 tables.append({'center_rva':hex(center),'start_rva':hex(center+4*lo),'end_rva_exclusive':hex(center+4*(hi+1)),'float_values_verified':len(values),'formula':'cos(pi * i / 128), i=-64..256','maximum_absolute_error':max(errors)})
# A real codec lookup: MOV ECX,[EBP+8]; MOV EDI,[cosine pointer]; SHL ECX,2; FLD [ECX+EDI].
assert p.get_data(0x1e95b,15)==bytes.fromhex('8b4d088b3d6cb5a77cc1e102d90439')
u=cpu(p);cases=[]
for s in row['sites']:
 if s['classification'].startswith(('relocation','declared')):continue
 at=int(s['rva'],0);cell=at&~3;t=next(t for t in tables if int(t['start_rva'],0)<=cell<int(t['end_rva_exclusive'],0));center=int(t['center_rva'],0);index=(cell-center)//4;u.reg_write(UC_X86_REG_EBP,0x208000);u.mem_write(0x208008,struct.pack('<I',index&0xffffffff))
 if center==0x6e38:
  u.emu_start(base+0x1e95b,base+0x1e96a,count=10);fixture='original pointer/index/load sequence'
 else:
  # The second pointer is passed to the shared codec helper at 0x20255.
  assert int.from_bytes(p.get_data(0x2b574,4),'little')==base+center
  u.reg_write(UC_X86_REG_ECX,(index*4)&0xffffffff);u.reg_write(UC_X86_REG_EDI,base+center);u.emu_start(base+0x1e967,base+0x1e96a,count=2);fixture='original FLD instruction with second table pointer passed by original caller'
 # Store ST0 through a tiny inspection stub; it is not a Windows replacement.
 stub=bytes.fromhex('d91d00003000');u.mem_write(0x200000,stub);u.emu_start(0x200000,0x200000+len(stub),count=2);assert bytes(u.mem_read(0x300000,4))==p.get_data(cell,4)
 cases.append({'raw_opcode_rva':s['rva'],'float_cell_rva':hex(cell),'index':index,'table_center':hex(center),'fixture':fixture,'original_bits_loaded_as_float':True})
out.append({'system':'me','file':'dpvvox.dll','source_sha256':row['sha256'],'classification':'cosine lookup tables, not executable CMPXCHG','tables':tables,'global_pointer_cells':['0x2b568','0x2b56c','0x2b570','0x2b574'],'reader_rva':'0x1e95b..0x1e96a','cases':cases,'scope':'All 642 table values match the cosine formula within float rounding; ten raw opcode matches are loaded as floats with targeted original codec instructions. This does not execute the complete voice codec.'})
(O/'audio-data-tests.json').write_text(json.dumps(out,indent=2));print(json.dumps({'typed_data_cases':sum(len(x['cases'])for x in out),'coefficient_cases':sum(len(x['cases'])for x in out if x['file']=='dsound3d.dll'),'cosine_values_verified':642,'cosine_opcode_cases':len(cases)},indent=2))
