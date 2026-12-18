"""Independent machine controls for the compact recipe, including aliases/faults."""
from pathlib import Path
import sys,json,hashlib,datetime,random,struct
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from unicorn import *
from unicorn.x86_const import *
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
CODE=0x100000;STACK=0x301000;RETURN=0x110000
rng=random.Random(0x5a386);report=json.loads((N/'Win32-compare-compaction-local-proof.json').read_text())
layouts=[('disjoint',0x210000,0x220000,None),('target_client_EAX',0x22001c,0x220000,None),
 ('target_return',STACK,0x220000,None),('target_frame_arg',STACK+4,0x220000,None),
 ('target_replacement_arg',STACK+16,0x220000,None),('target_comparand_arg',STACK+20,0x220000,None),
 ('client_EAX_return',0x210000,STACK-0x1c,None),
 ('target_overlap_client_plus1',0x22001d,0x220000,None),
 ('target_overlap_client_minus1',0x22001b,0x220000,None),
 ('target_overlap_client_plus2',0x22001e,0x220000,None),
 ('target_overlap_client_plus3',0x22001f,0x220000,None),
 ('RO_target',0x210000,0x220000,('protect',0x210000)),
 ('RO_client_frame',0x210000,0x220000,('protect',0x220000)),
 ('unmapped_target',0x250000,0x220000,None),
 ('unmapped_client_frame',0x210000,0x250000,None),
 ('target_read_cross_unmapped',0x23ffff,0x220000,None),
 ('client_store_cross_unmapped',0x210000,0x23ffe3,None)]
def run(body,old_start,compact,fixture):
 target,frame,protection,mem,regs,flags=fixture
 u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(CODE,0x20000);u.mem_write(CODE,body)
 u.mem_map(0x200000,0x40000);u.mem_map(0x300000,0x20000)
 u.mem_write(0x200000,mem);u.mem_write(STACK,struct.pack('<6I',RETURN,frame,0x76543210,target,regs[0],regs[1]))
 # If mapped, seed the target after installing arguments: aliasing is intentional.
 if 0x200000<=target<=0x23fffc or 0x300000<=target<=0x31fffc:
  u.mem_write(target,struct.pack('<I',regs[2]))
 # Seed equality through the actual loaded comparand slot, accounting for aliases.
 if regs[3]&1:
  if 0x200000<=target<=0x23fffc or 0x300000<=target<=0x31fffc:
   value=bytes(u.mem_read(target,4));u.mem_write(STACK+20,value)
 if protection:u.mem_protect(protection[1],0x1000,UC_PROT_READ)
 for j,r in enumerate(REG):u.reg_write(r,regs[j])
 u.reg_write(UC_X86_REG_ESP,STACK);u.reg_write(UC_X86_REG_EFLAGS,flags)
 events=[];faults=[];returned=[]
 def state():return [u.reg_read(r) for r in REG]+[u.reg_read(UC_X86_REG_EFLAGS)]
 def norm(pc):
  if CODE<=pc<CODE+len(body):
   off=pc-CODE
   return old_start+off+(2 if compact and off>=22 else 0)
  return pc
 def access(uc,kind,address,size,value,user):
  events.append({'kind':kind,'address':address,'size':size,'value':value if kind==UC_MEM_WRITE else None,
    'PC':norm(uc.reg_read(UC_X86_REG_EIP)),'state':state()})
 def invalid(uc,kind,address,size,value,user):
  faults.append({'kind':kind,'address':address,'size':size,'value':value if kind in [UC_MEM_WRITE_UNMAPPED,UC_MEM_WRITE_PROT] else None,
   'PC':norm(uc.reg_read(UC_X86_REG_EIP)),'state':state()});return False
 def code(uc,pc,size,user):
  if not CODE<=pc<CODE+len(body):returned.append(pc);uc.emu_stop()
 u.hook_add(UC_HOOK_MEM_READ|UC_HOOK_MEM_WRITE,access);u.hook_add(UC_HOOK_MEM_INVALID,invalid);u.hook_add(UC_HOOK_CODE,code)
 error=None
 try:u.emu_start(CODE,0,count=32)
 except UcError as e:error=e.errno
 digest=hashlib.sha256(bytes(u.mem_read(0x200000,0x40000))+bytes(u.mem_read(0x300000,0x20000))).hexdigest()
 return {'events':events,'faults':faults,'end':state(),'return_targets':returned,'error':error,'data_memory_SHA256':digest}
rows=[];total=0
for module in report['modules']:
 old=bytes.fromhex(module['original_bytes']);new=bytes.fromhex(module['compact_bytes']);start=int(module['offset'],16)
 summaries=[]
 for name,target,frame,protection in layouts:
  failures=0;fault_count=0;trace_hash=hashlib.sha256()
  for k in range(24):
   regs=[rng.getrandbits(32) for _ in REG];regs[3]=(regs[3]&~1)|(k&1)
   mem=rng.randbytes(0x40000);flags=(rng.getrandbits(32)&0xed5)|2
   fixture=(target,frame,protection,mem,regs,flags)
   a=run(old,start,False,fixture);b=run(new,start,True,fixture)
   assert a==b,(module['system'],name,k,a,b)
   fault_count+=bool(a['faults']);trace_hash.update(json.dumps(a,sort_keys=True).encode());total+=1
  summaries.append({'layout':name,'cases':24,'faulted_cases':fault_count,'paired_results_SHA256':trace_hash.hexdigest()})
 rows.append({'system':module['system'],'layouts':summaries})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'seed':'0x5a386','paired_cases':total,'systems':rows,
 'compared':['all8GPRs andEFLAGS','ordered data accesses','pre-access states and fault states under instruction-PC map',
  'memory contents including target/frame/stack aliases','return target and cleanup'],
 'scope':'Unicorn differential controls; not an80386/86Box split-access or Windows recovery certificate',
 'instruction_fetch_or_asynchronous_or_global_entry_contract_closed':False,'admitted':False,'disk_or_ISO_modified':False}
(N/'Win32-compare-compaction-machine-controls.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'paired_cases':total,'systems':len(rows),'admitted':False}))
