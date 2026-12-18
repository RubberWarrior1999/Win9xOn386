"""Certify local intentional alternate entry; preserve faults rather than optimize them."""
from pathlib import Path
import sys,json,hashlib,datetime,struct
N=Path(__file__).resolve().parents[1]
sys.path[:0]=[r'C:\Users\user\Downloads\xp486-cpuid\tools\python',str(N.parent.parent/'r10-performance-integration/tools/python')]
import pefile,unicorn as U
from unicorn.x86_const import *
contracts=json.loads((N/'Interlocked-init-selector-contract.json').read_text())['modules']
evidence=json.loads((N/'KERNEL32-dispatch-reference-evidence.json').read_text())
rows=[];controls=[]
for m,e in zip(contracts,evidence['modules']):
 raw=Path(m['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==m['sha256']
 pe=pefile.PE(data=raw);base=pe.OPTIONAL_HEADER.ImageBase;image=pe.get_memory_mapped_image()
 exports=sorted((x.address,x.name.decode() if x.name else 'ordinal_'+str(x.ordinal)) for x in pe.DIRECTORY_ENTRY_EXPORT.symbols if not x.forwarder)
 starts=set()
 for item in e['overlap_examples']:
  starts.update(int(a,16) for a in item['instruction_starts'] if pe.get_data(int(a,16),5)==bytes.fromhex('b833c0fe00'))
 # The old evidence prints only 30 byte examples; inspect its complete eight raw windows.
 for sec in pe.sections:
  data=sec.get_data();at=data.find(bytes.fromhex('b833c0fe00'))
  while at>=0:
   a=sec.VirtualAddress+at
   if any(int(x['byte_RVA'],16)==a+1 for x in e['overlap_examples']):starts.add(a)
   at=data.find(bytes.fromhex('b833c0fe00'),at+1)
 assert len(starts)==8,(m['system'],starts)
 for a in sorted(starts):
  nearest=max((x for x in exports if x[0]<=a),default=None)
  row={'system':m['system'],'source_SHA256':m['sha256'],'RVA_start':hex(a),'length':5,
   'bytes':'b833c0fe00','entry_RVAs':[hex(a),hex(a+1)],'fault_instruction_RVA':hex(a+3),
   'nearest_preceding_export_not_callgraph_proof':nearest,
   'classification':'intentional overlapping immediate / invalid-access probe',
   'veto':'Do not treat the MOV immediate as unobserved data or remove XOR/INC as redundant; preserve both entry paths and expected invalid access.'}
  rows.append(row)
  for flags in [0x202,0x8d7,0x602]:
   for entry in [0,1]:
    u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(base,(len(image)+4095)&~4095);u.mem_write(base,image)
    u.reg_write(UC_X86_REG_EAX,0x89abcdef);u.reg_write(UC_X86_REG_EFLAGS,flags);fault=[]
    def invalid(uc,access,address,size,value,data):
     fault.append({'access':access,'address':address,'size':size,'EIP':uc.reg_read(UC_X86_REG_EIP),'EAX':uc.reg_read(UC_X86_REG_EAX)});return False
    u.hook_add(U.UC_HOOK_MEM_INVALID,invalid)
    try:u.emu_start(base+a+entry,base+a+5,count=4)
    except U.UcError:
     assert entry==1 and len(fault)==1
    if entry==0:
     assert not fault and u.reg_read(UC_X86_REG_EAX)==0xfec033 and u.reg_read(UC_X86_REG_EFLAGS)==flags
    else:
     assert fault[0]['address']==0 and fault[0]['size']==1 and fault[0]['EIP']==base+a+3 and fault[0]['EAX']==0
     assert u.reg_read(UC_X86_REG_EFLAGS)&0x8c5==0x44
    controls.append({'system':m['system'],'RVA':hex(a),'entry_offset':entry,'input_FLAGS':hex(flags),'fault':fault,'passed':True})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'regions':rows,'controls':controls,
 'region_count':len(rows),'control_count':len(controls),'local_machine_model':'Unicorn, no Windows exception handler emulated',
 'no_global_exception_recovery_certificate':True,'Windows_disks_ISOs_modified':False}
p=N/'KERNEL32-overlap-diagnostic-protected-regions.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps({'regions':len(rows),'controls':len(controls),'intentional_faults_preserved':True}))
