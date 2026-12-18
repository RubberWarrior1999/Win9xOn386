"""Actual guard instruction fixtures with explicitly modeled CPU capabilities.
Not native CPU timing or whole Windows/stack/fault equivalence.
"""
from pathlib import Path
import sys,json,struct,random,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import unicorn as U
from unicorn.x86_const import *
prep=json.loads((N/'CPU-guard-cost-PIT-preparation.json').read_text());body=bytes.fromhex(prep['pairs'][0][1]);CODE=0x100000;RET=CODE+0x1000
REG=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
cases=[('386',False,False,0,0,'fallback'),('486_no_CPUID',False,True,0,0,'native'),('CPUID_family4',True,True,1,0x400,'native'),('CPUID_family5',True,True,1,0x500,'native'),('CPUID_max0_AC',True,True,0,0,'native'),('CPUID_family3',True,True,1,0x300,'fallback'),('ID_max0_noAC',True,False,0,0,'fallback')]
rng=random.Random(0x83000);rows=[]
for name,idbit,ac,maxleaf,signature,expected in cases:
 for flags in [2,0x8d7,0x202,0x602]:
  u=U.Uc(U.UC_ARCH_X86,U.UC_MODE_32);u.mem_map(CODE,0x2000);u.mem_write(CODE,body);u.mem_map(0x300000,0x4000);sp=0x302000
  before=[rng.getrandbits(32) for _ in REG];before[4]=sp
  for reg,val in zip(REG,before):u.reg_write(reg,val)
  u.reg_write(UC_X86_REG_EFLAGS,flags);u.mem_write(sp,struct.pack('<I',RET));ip=CODE;route=None;cpuid=0;steps=0
  while ip!=RET and steps<256:
   steps+=1
   if ip==CODE+0x56:route='native'
   if ip==CODE+0x5a:route='fallback'
   op=bytes(u.mem_read(ip,2))
   if op==b'\x0f\xa2':
    assert idbit;leaf=u.reg_read(UC_X86_REG_EAX);u.reg_write(UC_X86_REG_EAX,maxleaf if leaf==0 else signature)
    for reg in [UC_X86_REG_EBX,UC_X86_REG_ECX,UC_X86_REG_EDX]:u.reg_write(reg,rng.getrandbits(32))
    cpuid+=1;ip+=2;u.reg_write(UC_X86_REG_EIP,ip);continue
   if op[0]==0x9d:
    esp=u.reg_read(UC_X86_REG_ESP);value=struct.unpack('<I',u.mem_read(esp,4))[0]
    if not idbit:value&=~0x200000
    if not ac:value&=~0x40000
    u.mem_write(esp,struct.pack('<I',value))
   u.emu_start(ip,0,count=1);ip=u.reg_read(UC_X86_REG_EIP)
  assert ip==RET and route==expected,(name,flags,route,hex(ip))
  after=[u.reg_read(reg) for reg in REG];want=list(before);want[4]+=4
  assert after==want and u.reg_read(UC_X86_REG_EFLAGS)==flags,(name,flags,after,want,u.reg_read(UC_X86_REG_EFLAGS))
  assert idbit or cpuid==0
  rows.append({'case':name,'flags':hex(flags),'route':route,'CPUID_count':cpuid,'instruction_steps':steps,'full_GPR_FLAGS_and_return_cleanup_match':True})
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'passed':len(rows),'controls':rows,
 'capability_model':'POPF ID/AC masking and CPUID leaves explicitly supplied at individual instruction cuts. All other actual guard instructions execute in Unicorn.',
 'not_native_CPU_or_stack_memory_or_fault_certificate':True,'VM_started':False,'Windows_or_ISO_modified':False}
p=N/'CPU-guard-capability-controls.json';assert not p.exists();p.write_text(json.dumps(r,indent=2));print(json.dumps({'passed':len(rows),'VM_started':False}))
