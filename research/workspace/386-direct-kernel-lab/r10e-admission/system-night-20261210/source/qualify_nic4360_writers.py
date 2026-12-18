"""Caller projection controls with actual original helper and atomic CAS oracle.

Abstract writers are scheduled at matching linearization cuts; no hardware NMI
or Windows writer reachability is asserted. Includes a real fault negative.
"""
from pathlib import Path
import sys,json,struct,random,hashlib,datetime,collections
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import pefile
from unicorn import *
from unicorn.x86_const import *
path=next((P/'full-audit/stock/me').glob('*/nic1394.sys'));pe=pefile.PE(str(path));image=pe.get_memory_mapped_image()
BASE=pe.OPTIONAL_HEADER.ImageBase;PC=BASE+0x4360;END=BASE+0x4373;STUB=0x80000;OBJ=0x210000;TARGET=OBJ+0x1c;STACK=0x301000
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
alternative=bytes.fromhex('f0094c27003bc9');stub=bytes.fromhex('8b442404f00fb111c20400')
def run(compact,fixture,write_deltas,after_value=None,readonly=False):
 value,mask,registers,flags,data,stack=fixture
 u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(BASE,0x10000);u.mem_write(BASE,image)
 u.mem_map(STUB,0x1000);u.mem_write(STUB,stub);u.mem_write(0x1aba8,struct.pack('<I',STUB))
 if compact:u.mem_write(PC,alternative)
 u.mem_map(0x200000,0x20000);u.mem_map(0x300000,0x20000);u.mem_write(OBJ,data);u.mem_write(TARGET,struct.pack('<I',value))
 u.mem_write(STACK-256,stack)
 for r,v in zip(REG,registers):u.reg_write(r,v)
 u.reg_write(UC_X86_REG_ESI,OBJ);u.reg_write(UC_X86_REG_EDI,TARGET);u.reg_write(UC_X86_REG_ECX,mask)
 u.reg_write(UC_X86_REG_ESP,STACK);u.reg_write(UC_X86_REG_EFLAGS,flags)
 if readonly:u.mem_protect(0x210000,4096,UC_PROT_READ)
 log=[];count=0;attempt=0;post=False;faults=[]
 def writer(delta):
  before=struct.unpack('<I',u.mem_read(TARGET,4))[0];after=(before+delta)&0xffffffff
  u.mem_write(TARGET,struct.pack('<I',after));log.append({'before':before,'after':after,'kind':'abstract independent target writer'})
 def hook(uc,pc,size,user):
  nonlocal count,attempt,post
  count+=1
  if pc==(PC if compact else STUB+4):
   if compact:
    for d in write_deltas:writer(d)
   elif attempt<len(write_deltas):writer(write_deltas[attempt])
   attempt+=1
  if after_value is not None and not post and ((compact and pc==PC+5) or (not compact and pc==STUB+8 and uc.reg_read(UC_X86_REG_EFLAGS)&0x40)):
   uc.mem_write(TARGET,struct.pack('<I',after_value));log.append({'after':after_value,'kind':'abstract writer after linearization'});post=True
 def invalid(uc,kind,address,size,value,user):
  faults.append({'type':kind,'address':address,'size':size,'PC':uc.reg_read(UC_X86_REG_EIP),
   'registers':[uc.reg_read(r) for r in REG],'EFLAGS':uc.reg_read(UC_X86_REG_EFLAGS)});return False
 u.hook_add(UC_HOOK_CODE,hook);u.hook_add(UC_HOOK_MEM_INVALID,invalid);error=None
 try:u.emu_start(PC,END,count=512)
 except UcError as ex:error=ex.errno
 return {'GPR':[u.reg_read(r) for r in REG],'EFLAGS':u.reg_read(UC_X86_REG_EFLAGS),
  'target':struct.unpack('<I',u.mem_read(TARGET,4))[0],'object_bytes':bytes(u.mem_read(OBJ,0x130)).hex(),
  'live_stack':bytes(u.mem_read(STACK,256)).hex(),'private_stack_scratch':bytes(u.mem_read(STACK-256,256)).hex(),
  'instruction_count':count,'CAS_attempts_or_native_atomic_operations':attempt,'writers':log,'faults':faults,'error':error}
rng=random.Random(0x4360386);proof_hash=hashlib.sha256();cases=0;counts=collections.Counter();examples=[]
for writes in [[],[5],[5,7]]:
 for post in [False,True]:
  for k in range(64):
   v=rng.getrandbits(32);m=0x10000 if k<16 else rng.getrandbits(32);regs=[rng.getrandbits(32) for _ in REG]
   flags=(rng.getrandbits(32)&0xed5)|2;data=rng.randbytes(0x130);stack=rng.randbytes(512)
   fixture=(v,m,regs,flags,data,stack);after=rng.getrandbits(32) if post else None
   old=run(False,fixture,writes,after);new=run(True,fixture,writes,after)
   for field in ['GPR','EFLAGS','target','object_bytes','live_stack','writers','faults','error']:
    assert old[field]==new[field],(writes,post,k,field,old[field],new[field])
   expected=after if post else (((v+sum(writes))&0xffffffff)|m)
   assert old['target']==new['target']==expected
   assert old['GPR'][4]==new['GPR'][4]==STACK
   assert not old['faults'] and old['error'] is None
   assert old['CAS_attempts_or_native_atomic_operations']==1+len(writes) and new['CAS_attempts_or_native_atomic_operations']==1
   counts[(old['instruction_count'],new['instruction_count'])]+=1
   pair={'writes':writes,'post':post,'old':old,'new':new};proof_hash.update(json.dumps(pair,sort_keys=True).encode());cases+=1
   if k==0:examples.append({'writes':writes,'post_writer':post,'before':hex(v),'mask':hex(m),'after':hex(expected),
    'original_instructions':old['instruction_count'],'alternative_instructions':new['instruction_count'],
    'old_CAS_attempts':old['CAS_attempts_or_native_atomic_operations'],'private_stack_scratch_differs':old['private_stack_scratch']!=new['private_stack_scratch']})
# Both require write permission. Fault EIP/stack/register states differ and are
# retained explicitly rather than presented as a Windows recovery certificate.
fixture=(3,0x10000,[0x12345678]*8,0x202,bytes(0x130),bytes(512))
old=run(False,fixture,[],readonly=True);new=run(True,fixture,[],readonly=True)
assert old['error']==new['error']==UC_ERR_WRITE_PROT and old['faults'][0]['address']==new['faults'][0]['address']==TARGET
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_SHA256':hashlib.sha256(path.read_bytes()).hexdigest(),
 'paired_cases':cases,'seed':'0x4360386','paired_full_results_SHA256':proof_hash.hexdigest(),
 'instruction_count_distribution':[{'original':a,'alternative':b,'cases':n} for (a,b),n in sorted(counts.items())],
 'examples':examples,'fault_negative':{'reference':old,'alternative':new,'same_write_protection_failure':True,
  'different_internal_fault_contexts_not_suppressed':True},
 'oracle':'actual original caller and NIC helper, with explicit atomic CMPXCHG native-reference stub; not the386 assistance cost',
 'scope':['ordinary allocated RAM and private disjoint stack','fixed captured argument mask','finite arbitrary target writers at logical cuts',
  'full endpoint GPR/FLAGS, object bytes and live stack; differing dead private stack residue retained'],
 'not_proven':['actual IRQ/NMI writer reachability','Windows exception recovery','instruction fetch/entries/code observers','emulated80386 cycles','global admission'],
 'emulator_or_ISO_or_disk_modified':False,'admitted':False}
(N/'NIC4360-writer-controls.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'paired_cases':cases,'original_alternative_instruction_counts':out['instruction_count_distribution'],'fault_negative_preserved':True,'admitted':False}))
