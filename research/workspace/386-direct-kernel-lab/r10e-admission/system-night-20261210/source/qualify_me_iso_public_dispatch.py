"""Actual Me ISO vs stock public dispatch, explicit CPU capability cuts.
No VxD gateway is mocked into a success: slow routes stop at their real entry.
"""
from pathlib import Path
import sys,json,struct,hashlib,random,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import pefile,unicorn as U
from unicorn.x86_const import *
m=next(x for x in json.loads((N/'Interlocked-init-selector-contract.json').read_text())['modules'] if x['system']=='me')
iso=next(x for x in json.loads((N/'KERNEL32-active-ISO-native-route-review.json').read_text())['modules'] if x['system']=='me')
paths=[Path(iso['payload_content_reference']),Path(m['source'])]
raws=[x.read_bytes() for x in paths];assert [hashlib.sha256(x).hexdigest() for x in raws]==[iso['payload_SHA256'],m['sha256']]
pes=[pefile.PE(data=x) for x in raws];base=pes[0].OPTIONAL_HEADER.ImageBase
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
names=['InterlockedIncrement','InterlockedDecrement','InterlockedCompareExchange','InterlockedExchangeAdd']
exports={s.name.decode():s.address for s in pes[1].DIRECTORY_ENTRY_EXPORT.symbols if s.name}
caps=[('386',False,False,0,0,4),('486_no_CPUID',False,True,0,0,0),
 ('family4_CPUID',True,True,1,0x400,0),('family5_CPUID',True,True,1,0x500,0),
 ('386_wrong_WF',False,False,0,0,0),('486_conservative_WF',False,True,0,0,4)]
RET=0x700000;STACK=0x300000;TARGET=0x500000

def run(variant,cap,name,value,protection,short_stack=False):
 label,idbit,ac,maxleaf,signature,wf=cap;pe=pes[variant];image=pe.get_memory_mapped_image()
 u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(base,(len(image)+4095)&~4095);u.mem_write(base,image)
 u.mem_map(RET,4096);u.mem_map(STACK,0x4000);u.mem_map(TARGET,4096);u.mem_write(TARGET,struct.pack('<I',value))
 if protection=='RO':u.mem_protect(TARGET,4096,U.UC_PROT_READ)
 if protection=='absent':u.mem_unmap(TARGET,4096)
 faults=[];trace=[];cpuid=0;helper_steps=0
 def invalid(uc,access,address,size,val,data):
  faults.append(dict(access=access,address=address,size=size,EIP=uc.reg_read(UC_X86_REG_EIP),
   registers=[uc.reg_read(r) for r in REG],FLAGS=uc.reg_read(UC_X86_REG_EFLAGS)));return False
 u.hook_add(U.UC_HOOK_MEM_INVALID,invalid)
 # Execute actual original initializer, with only GetWinFlags supplied explicitly.
 init=base+int(m['entry_RVA'],16);getwf=init+5+int.from_bytes(bytes(u.mem_read(init+1,4)),'little',signed=True)
 u.reg_write(UC_X86_REG_ESP,STACK+0x3000);u.mem_write(STACK+0x3000,struct.pack('<I',RET));ip=init
 for step in range(100):
  if ip==RET:break
  if ip==getwf:
   sp=u.reg_read(UC_X86_REG_ESP);ip=struct.unpack('<I',u.mem_read(sp,4))[0]
   u.reg_write(UC_X86_REG_EAX,wf);u.reg_write(UC_X86_REG_ESP,sp+4);u.reg_write(UC_X86_REG_EIP,ip);continue
  u.emu_start(ip,0,count=1);ip=u.reg_read(UC_X86_REG_EIP)
 assert ip==RET
 slots=[struct.unpack('<I',u.mem_read(base+p['pointer_RVA'],4))[0] for p in m['pointers']]
 assert slots==[p['initial_slow_VA'] if wf&4 else p['native_VA'] for p in m['pointers']]
 if short_stack:
  u.mem_unmap(STACK,0x4000);u.mem_map(STACK+0x2000,0x1000);sp=STACK+0x2000
 else:sp=STACK+0x2000
 args=([TARGET,0x12345678,value] if name==names[2] else [TARGET,0x12345678] if name==names[3] else [TARGET])
 u.mem_write(sp,struct.pack('<'+'I'*(len(args)+1),RET,*args))
 initial=[0x89abcdef,0x1234ffff,0x2468abcd,0x76543210,sp,0xaabbccdd,0x13579bdf,0xfdb97531]
 for reg,val in zip(REG,initial):u.reg_write(reg,val)
 u.reg_write(UC_X86_REG_EFLAGS,0x8d7);ip=base+exports[name];status=None
 slow={p['initial_slow_VA'] for p in m['pointers']}
 for step in range(500):
  if ip==RET:status='returned';break
  if ip in slow:status='slow_entry';break
  op=bytes(u.mem_read(ip,2));trace.append(ip-base)
  if ip>=base+0x83000:helper_steps+=1
  if label.startswith('386') and op in [b'\x0f\xc1',b'\x0f\xb1']:
   status='unsupported_native_on_386';break
  if op==b'\x0f\xa2':
   assert idbit;leaf=u.reg_read(UC_X86_REG_EAX);u.reg_write(UC_X86_REG_EAX,maxleaf if leaf==0 else signature)
   for reg in [UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:u.reg_write(reg,0xf0f00f0f)
   cpuid+=1;ip+=2;u.reg_write(UC_X86_REG_EIP,ip);continue
  if op[0]==0x9d:
   esp=u.reg_read(UC_X86_REG_ESP);v=struct.unpack('<I',u.mem_read(esp,4))[0]
   if not idbit:v&=~0x200000
   if not ac:v&=~0x40000
   u.mem_write(esp,struct.pack('<I',v))
  try:u.emu_start(ip,0,count=1)
  except U.UcError:
   assert faults;status='memory_fault';break
  ip=u.reg_read(UC_X86_REG_EIP)
 assert status is not None
 return dict(status=status,endpoint_RVA=hex(ip-base),registers=[u.reg_read(r) for r in REG],
  FLAGS=u.reg_read(UC_X86_REG_EFLAGS),target=bytes(u.mem_read(TARGET,4)).hex() if protection!='absent' else None,
  faults=faults,CPUID_count=cpuid,helper_instruction_steps=helper_steps,instruction_count=len(trace),slots=slots)

rows=[];negative=[]
for cap in caps:
 for name in names:
  for value in [0,0x7fffffff,0x80000000,0xffffffff]:
   for protection in ['RW','RO','absent']:
    a=run(0,cap,name,value,protection);b=run(1,cap,name,value,protection)
    row=dict(capability=cap[0],name=name,value=hex(value),protection=protection,active_ISO=a,stock=b)
    if cap[0]=='386_wrong_WF':
     assert a['status']=='slow_entry' and b['status']=='unsupported_native_on_386';negative.append(row);continue
    assert a['status']==b['status'] and a['registers']==b['registers'] and a['FLAGS']==b['FLAGS'] and a['target']==b['target'],row
    if a['faults']:
     assert len(a['faults'])==len(b['faults'])==1
     assert all(a['faults'][0][k]==b['faults'][0][k] for k in ['access','address','size','registers','FLAGS'])
     row['fault_PC_moved_by_existing_ISO_helpers']=a['faults'][0]['EIP']!=b['faults'][0]['EIP']
    row['endpoint_equivalent_under_explicit_preconditions']=True;rows.append(row)
stack=[]
for name in names:
 a=run(0,caps[1],name,1,'RW',True);b=run(1,caps[1],name,1,'RW',True)
 assert a['status']=='memory_fault' and b['status']=='returned'
 stack.append(dict(name=name,active_ISO=a,stock=b,classification='old guard consumes unmapped private stack; stock does not. Not unconditional exception equivalence.'))
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'active_ISO_K32_SHA256':iso['payload_SHA256'],'stock_SHA256':m['sha256'],
 'paired_controls':len(rows),'controls':rows,'wrong_CPU_flag_counterexamples':negative,'private_stack_exception_differences':stack,
 'model':'Actual initializer, exported API prefix and helpers execute in Unicorn. GetWinFlags, ID/AC writable bits and CPUID leaves are explicit inputs; 386 unsupported instructions trapped by fixture. Slow gateway is not simulated.',
 'limits':['No native 86Box/Windows run','No complete stack-memory equivalence','Fault PCs differ on native atomic operation because current ISO moved it',
 'No global entry, computed slot-writer, init-publication or CPU-flag lifetime proof','No memory permission/COW/async recovery admission'],
 'admitted':False,'Windows_disks_ISOs_modified':False}
p=N/'Me-ISO-public-Interlocked-dispatch-controls.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps({'paired_controls':len(rows),'CPU_flag_negatives':len(negative),'stack_negatives':len(stack)}))
