from pathlib import Path
import importlib.util,json,struct,sys,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r3';O.mkdir(exist_ok=True)
s=importlib.util.spec_from_file_location('lab',P/'build-lab.py');lab=importlib.util.module_from_spec(s);s.loader.exec_module(lab)
rows=json.loads((P/'full-audit/instruction-candidates.json').read_text());reports=[];uses=[];values=[0,1,2,0x7fffffff,0x80000000,0xffffffff]
for system in ['98fe','98se','me']:
 row=next(x for x in rows if x['system']==system and x['name'].lower()=='kernel32.dll');p=lab.pefile.PE(row['path'])
 exports={e.name.decode():e.address for e in p.DIRECTORY_ENTRY_EXPORT.symbols if e.name and e.name.startswith(b'Interlocked')}
 at=exports['InterlockedExchange'];ins=list(lab.MD.disasm(p.get_data(at,32),at))[:4]
 assert [x.mnemonic for x in ins]==['mov','mov','xchg','ret']
 assert ins[2].op_str=='dword ptr [ecx], eax'
 cmpaddr=next(int(x['address'],0)for x in row['sites']if 'cmpxchg'in x['instruction'])
 following=next(lab.MD.disasm(p.get_data(cmpaddr+3,8),cmpaddr+3));assert following.mnemonic=='ret'
 count=0
 for old in values:
  for desired in values:
   for flags in [0x2,0xed7]:
    u=lab.engine(p.get_data(at,ins[-1].address+ins[-1].size-at),0x100000,0x110000)
    for r in lab.REG:u.reg_write(r,0x12345678)
    u.reg_write(lab.UC_X86_REG_ESP,0x208000);u.reg_write(lab.UC_X86_REG_EFLAGS,flags)
    u.mem_write(0x200000,struct.pack('<I',old));u.mem_write(0x208000,struct.pack('<3I',0x110000,0x200000,desired))
    u.emu_start(0x100000,0x110000,count=15)
    assert u.reg_read(lab.UC_X86_REG_EAX)==old and int.from_bytes(u.mem_read(0x200000,4),'little')==desired
    assert u.reg_read(lab.UC_X86_REG_ESP)==0x20800c and u.reg_read(lab.UC_X86_REG_EFLAGS)==flags;count+=1
 reports.append({'system':system,'path':row['path'],'sha256':row['sha256'],'InterlockedExchange_RVA':hex(at),
                 'instructions':lab.dis(p.get_data(at,ins[-1].address+ins[-1].size-at),at,4),
                 'already_uses_386_compatible_memory_XCHG':True,'new_XCHG_patch_needed':False,'tests':count,
                 'CompareExchange_CMPXCHG_RVA':hex(cmpaddr),'CompareExchange_is_conditional_not_retry_loop':True})
for row in rows:
 if row.get('format')!='PE':continue
 p=lab.pefile.PE(row['path'],fast_load=True)
 try:p.parse_data_directories(directories=[1])
 except Exception:continue
 imports=[]
 for module in getattr(p,'DIRECTORY_ENTRY_IMPORT',[]):
  for i in module.imports:
   if i.name and b'Interlocked'in i.name:imports.append({'module':module.dll.decode('ascii','replace'),'name':i.name.decode(),'IAT_VA':hex(i.address)})
 if imports:uses.append({'system':row['system'],'file':row['name'],'sha256':row['sha256'],'imports':imports})
result={'kernel32':reports,'Interlocked_import_consumers':uses,'tests':sum(x['tests']for x in reports),
        'decision':'Retain existing InterlockedExchange XCHG and conditional CompareExchange. Importing ExchangeAdd/CompareExchange does not make an operation an unconditional exchange.',
        'scope':'Exact original KERNEL32 exported implementations in Unicorn; import inventory is static, not an executed-call count.'}
(O/'kernel32-interlocked-audit.json').write_text(json.dumps(result,indent=2));print(json.dumps({'tests':result['tests'],'importing_modules':len(uses)}),flush=True)
