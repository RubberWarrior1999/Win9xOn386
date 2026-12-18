"""Preserve explicit Ring3 write checks in existing Interlocked slow paths."""
from pathlib import Path
import sys,json,struct,datetime,hashlib
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P/'r10-performance-integration/tools/python'),str(P.parent/'xp486-cpuid/tools/python')]
import z3
from unicorn import *
from unicorn.x86_const import *
x=z3.BitVec('ordinary_RAM_value',32);s=z3.Solver();s.add(x+0!=x);assert str(s.check())=='unsat'
normal_query=s.to_smt2();(N/'ADD0-normal-value.smt2').write_text(normal_query)
present,user,writable=z3.Bools('present user writable')
read_ok=z3.And(present,user);write_ok=z3.And(present,user,writable)
s=z3.Solver();s.add(read_ok,z3.Not(write_ok));assert str(s.check())=='sat'
permission_query=s.to_smt2();(N/'ADD0-write-permission-negative.smt2').write_text(permission_query)
permission_example={str(v):str(s.model().eval(v,model_completion=True)) for v in [present,user,writable]}
rows=[]
for permissions,label in [(UC_PROT_READ|UC_PROT_WRITE,'RW_RAM'),(UC_PROT_READ,'read_only_RAM')]:
 for name,code,expected_eax in [('ADD_mem_0',bytes.fromhex('830100'),0),('MOV_read_only',bytes.fromhex('8b01'),0x12345678),
  ('CMPXCHG_mismatch',bytes.fromhex('0fb111'),0x12345678),('CMPXCHG_match',bytes.fromhex('0fb111'),0x12345678)]:
  u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x100000,0x1000);u.mem_map(0x200000,0x1000)
  u.mem_write(0x100000,code);u.mem_write(0x200000,struct.pack('<I',0x12345678));u.mem_protect(0x200000,0x1000,permissions)
  u.reg_write(UC_X86_REG_ECX,0x200000);u.reg_write(UC_X86_REG_EDX,0xaabbccdd)
  u.reg_write(UC_X86_REG_EAX,0x12345678 if name=='CMPXCHG_match' else 0)
  events=[]
  def access(uc,kind,address,size,value,user):
   events.append({'kind':kind,'address':hex(address),'size':size,'value':hex(value&0xffffffff)})
  def invalid(uc,kind,address,size,value,user):
   access(uc,kind,address,size,value,user);return False
  u.hook_add(UC_HOOK_MEM_READ|UC_HOOK_MEM_WRITE,access)
  u.hook_add(UC_HOOK_MEM_INVALID,invalid)
  try:u.emu_start(0x100000,0x100000+len(code));outcome='completed'
  except UcError as e:outcome=str(e)
  rows.append({'mapping':label,'operation':name,'bytes':code.hex(),'outcome':outcome,
   'accesses':events,'memory_after':bytes(u.mem_read(0x200000,4)).hex()})
assert next(r for r in rows if r['mapping']=='read_only_RAM' and r['operation']=='ADD_mem_0')['outcome']!='completed'
assert next(r for r in rows if r['mapping']=='read_only_RAM' and r['operation']=='MOV_read_only')['outcome']=='completed'
# Ground the veto in all four existing slow-path instruction sequences per stock.
disk=json.loads((N/'Interlocked-disk-audit.json').read_text());sites=[]
for m in disk['modules']:
 for f in m['functions']:
  if f['name']=='InterlockedExchange':continue
  probes=[i for i in f['bounded_disassembly'] if i['bytes']=='830100']
  # Bounded suffixes can include later exports: select only the known nearest slow path.
  if probes:sites.append({'system':m['system'],'module_sha256':m['sha256'],'export':f['name'],
                        'slow_probe':probes[0],'existing_instruction_preserved':True})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'value_identity':{'result':'unsat','query':'ADD0-normal-value.smt2','sha256':hashlib.sha256(normal_query.encode()).hexdigest()},
 'page_permission_counterexample':{'result':'sat','model':permission_example,'query':'ADD0-write-permission-negative.smt2',
  'scope':'simplified present/user/write permission predicate, not a complete Windows page-fault model'},
 'machine_access_controls':rows,'grounded_slow_path_sites':sites,
 'decision':'Veto replacing ADD [ECX],0 with a pure read, TEST, NOP or omission without an independently closed write-permission/COW/exception contract. Keep this check before existing Ring0 service transfer.',
 'atomicity_claim':'ADD0 is not being promoted as a new synchronization primitive.',
 'CMPXCHG_reference':'https://www.felixcloutier.com/x86/cmpxchg',
 'emulator_scope':'Unicorn access controls supplement the instruction contract; they are not actual Windows COW or Ring0/Ring3 validation.',
 'new_binary_or_ISO_written':False}
(N/'Interlocked-write-probe-veto.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'grounded_existing_probes':len(sites),'access_controls':len(rows),'write_probe_removal':'rejected'}))
for r in rows:
 if r['mapping']=='read_only_RAM':print(r['operation'],r['outcome'])
