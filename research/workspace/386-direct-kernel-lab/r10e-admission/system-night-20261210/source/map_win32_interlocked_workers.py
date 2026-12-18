"""Resolve actual Win32 registration, distinct from the normal DDB services.
Worker tests deliberately do not assert dispatcher atomicity or fault recovery.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime,importlib.util,itertools
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(D/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import z3,capstone as C
from unicorn import *
from unicorn.x86_const import *
from le_readonly_v2 import LE
sp=importlib.util.spec_from_file_location('preserved_core',N/'source/audit_core_le.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True
values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
rows=[]
for system in ['98fe','98se','me']:
 path=next((P/'full-audit/stock'/system).glob('*/vwin32.vxd'));raw=path.read_bytes();le=LE(raw);graph=m.audit(le)
 registrations=[]
 for svc in graph['inline_services']:
  if svc['device']!=1 or svc['ordinal']!=0x129:continue
  obj,pc=svc['object'],int(svc['offset'],16);b=le.buffers[obj]
  assert b[pc-10]==0x68 and b[pc-5]==0x68
  table=le.target(obj,pc-9);ddb=le.target(obj,pc-4);assert ddb==le.ddb and table
  to,ta=table;count=struct.unpack('<I',le.at(to,ta,4))[0];assert count>0x5b and ta+8*(count+1)<=len(le.buffers[to])
  registrations.append({'object':obj,'offset':hex(pc),'service':'0x00010129',
   'table':table,'DDB':ddb,'count':count,'table_is_DWORD_aligned':ta%4==0,
   'context_hex':b[pc-10:pc+9].hex()})
 assert len(registrations)==1;registration=registrations[0];to,ta=registration['table']
 workers=[]
 for ordinal,name in [(0x59,'add_return_new'),(0x5a,'compare_exchange_return_old'),(0x5b,'add_return_old')]:
  cell=ta+8*(ordinal+1);target=le.target(to,cell);assert target
  params=struct.unpack('<I',le.at(to,cell+4,4))[0];assert params==(3 if ordinal==0x5a else 2)
  o,a=target;buf=le.buffers[o];instructions=[];end=None
  for ins in MD.disasm(buf[a:a+128],a):
   instructions.append({'offset':hex(ins.address),'bytes':ins.bytes.hex(),'asm':ins.mnemonic+' '+ins.op_str})
   if ins.mnemonic=='ret':end=ins.address+ins.size;break
  assert end and not any((o,at) in le.fields for at in range(a,end))
  assert all(not any(k in i['asm'] for k in ['xadd','cmpxchg','bswap','cli','sti']) for i in instructions)
  u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x100000,0x20000);u.mem_write(0x100000,buf)
  u.mem_map(0x200000,0x40000);u.mem_map(0x300000,0x20000)
  FRAME=0x220000;DATA=0x210000;STACK=0x301000;RET=0x11f000
  fired=[]
  def run(value,delta,comparand,ifbit,injection=None):
   frame=bytearray((i*7+3)&255 for i in range(256));u.mem_write(FRAME,bytes(frame))
   u.mem_write(DATA,struct.pack('<I',value));args=[RET,FRAME,0x76543210,DATA,delta]
   if params==3:args.append(comparand)
   u.mem_write(STACK,struct.pack('<'+'I'*len(args),*args))
   for j,r in enumerate(REG):u.reg_write(r,0x13579bdf+j*0x1020304)
   u.reg_write(UC_X86_REG_ESP,STACK);u.reg_write(UC_X86_REG_EFLAGS,2|ifbit)
   fired.clear();handle=None
   if injection:
    stores=[int(i['offset'],16) for i in instructions if i['bytes'] in ['8906','891e','890e']]
    assert len(stores)==1;point=0x100000+stores[0]
    def before(uc,pc,size,user):
     if pc!=point or fired:return
     enabled=bool(uc.reg_read(UC_X86_REG_EFLAGS)&0x200)
     if injection=='IRQ' and not enabled:return
     prior=struct.unpack('<I',uc.mem_read(DATA,4))[0];uc.mem_write(DATA,struct.pack('<I',(prior+5)&0xffffffff))
     fired.append({'kind':injection,'target_before':prior,'target_after':(prior+5)&0xffffffff,'IF':enabled})
    handle=u.hook_add(UC_HOOK_CODE,before)
   u.ctl_remove_cache(0x100000,0x120000)
   try:u.emu_start(0x100000+a,RET,count=64)
   finally:
    if handle is not None:u.hook_del(handle)
   after=bytes(u.mem_read(FRAME,256));expected=bytearray(frame)
   result=struct.unpack_from('<I',after,0x1c)[0];struct.pack_into('<I',expected,0x1c,result)
   assert bytes(expected)==after,'worker wrote other client context fields'
   assert u.reg_read(UC_X86_REG_ESP)==STACK+4+4*(params+2)
   return {'client_EAX':result,'memory':struct.unpack('<I',u.mem_read(DATA,4))[0],
           'GPR_after':[u.reg_read(r) for r in REG],'private_flags_after':u.reg_read(UC_X86_REG_EFLAGS),
           'events':list(fired)}
  count_cases=0
  inputs=itertools.product(values,values,values) if params==3 else ((v,d,0) for v,d in itertools.product(values,values))
  for value,delta,comparand in inputs:
   for ifbit in [0,0x200]:
    got=run(value,delta,comparand,ifbit)
    expected_mem=(delta if value==comparand else value) if params==3 else (value+delta)&0xffffffff
    expected_ret=expected_mem if ordinal==0x59 else value
    assert got['memory']==expected_mem and got['client_EAX']==expected_ret,(system,name,got)
    count_cases+=1
  countermodels=[]
  for kind,ifbit in [('IRQ',0),('IRQ',0x200),('NMI',0)]:
   got=run(10,20 if params==3 else 3,10,ifbit,kind)
   countermodels.append({'injection_model':kind,'entry_IF':bool(ifbit),'observed':got,
    'actual_Windows_writer_reachability_proven':False,
    'interpretation':'No event for IRQ with IF0; delivered writers between load/compare and store invalidate an unconditional atomicity claim.'})
  workers.append({'ordinal':hex(ordinal),'operation':name,'table_cell':(to,cell),'target':target,'DWORD_parameters':params,
   'hidden_parameters':['client-register-frame pointer','VM handle'],'instructions':instructions,
   'normal_machine_cases':count_cases,'target_and_Client_EAX_and_cleanup_verified':True,
   'other_client_context_bytes_unchanged':True,
   'private_R0_GPRs_are_not_the_public_Win32_return_context':True,
   'workers_have_no_local_CLI_or_LOCK':True,'interruption_models':countermodels,
   'atomicity_or_fault_recovery_certified':False,'dynamically_executed_this_session':False})
 rows.append({'system':system,'source':str(path),'source_sha256':hashlib.sha256(raw).hexdigest(),
  'normal_DDB_service_count':le.ddb_info()['service_count'],'Win32_registration':registration,'workers':workers})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'normal_machine_cases':sum(w['normal_machine_cases'] for r in rows for w in r['workers']),
 'closed':'Exact registered table, function target, parameter count, endpoint arithmetic, client EAX slot and RET cleanup for9 workers.',
 'remaining':['common VMM dispatcher interrupt/preemption contract','reachable target writers including NMI/private hooks',
  'Ring3 write-probe through Ring0 memory/page-fault recovery','resident table and path frequencies in Windows',
  'CPU-profile timing and integration regressions'],
 'veto':'Do not identify a Win32 service by indexing the normal DDB service table, or call a private worker as an ordinary public stdcall function.',
 'new_binary_admissions':0,'Windows_or_ISO_modified':False,
 'reference_for_ordinal0129':'https://fd.lod.bz/rbil/interrup/windows/20_vx0001.html'}
(N/'Win32-Interlocked-worker-contracts.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'registered_workers':9,'normal_cases':out['normal_machine_cases'],'atomicity_still_requires_dispatcher':True}))
