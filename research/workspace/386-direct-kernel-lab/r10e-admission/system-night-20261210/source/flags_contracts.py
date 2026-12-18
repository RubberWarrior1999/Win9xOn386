"""Flag-only equivalence and deliberate negative controls; not binary admission."""
from pathlib import Path
import sys,json,hashlib,datetime,random,struct
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(P/'r10-performance-integration/tools/python'),str(D/'nt4-386-audit/tools/python'),str(D/'xp486-cpuid/tools/python')]
import z3
from unicorn import Uc,UC_ARCH_X86,UC_MODE_32,UcError,UC_HOOK_MEM_INVALID
from unicorn.x86_const import *
from keystone import Ks,KS_ARCH_X86,KS_MODE_32
K=Ks(KS_ARCH_X86,KS_MODE_32)
def asm(s):return bytes(K.asm(s)[0])
def swap(x):return z3.Concat(*[z3.Extract(i+7,i,x) for i in [0,8,16,24]])
FIVE=0xd5;CF=1;OF=0x800;DEFINED=0xcd5
f=z3.BitVec('input_flags',32);body=z3.BitVec('body_flags',32);eax=z3.BitVec('input_eax',32)
restored=(body & z3.BitVecVal(~FIVE & 0xffffffff,32))|(f&FIVE)
proofs=[]
def check(name,conditions,difference,expected):
 s=z3.Solver();s.add(*conditions,difference);result=str(s.check());assert result==expected,(name,result)
 text=s.to_smt2();path=N/(name+'.smt2');path.write_text(text)
 r={'name':name,'result':result,'query':path.name,'sha256':hashlib.sha256(text.encode()).hexdigest()}
 if result=='sat':r['counterexample']={str(v):str(s.model().eval(v,model_completion=True)) for v in [f,body,eax]}
 proofs.append(r)
preserved_other_than_CF_OF=((body^f)&z3.BitVecVal(~(CF|OF)&0xffffffff,32))==0
check('flags-LAHF-five-live',[preserved_other_than_CF_OF],((restored^f)&(DEFINED&~OF))!=0,'unsat')
check('flags-LAHF-OF-live-negative',[preserved_other_than_CF_OF],((restored^f)&DEFINED)!=0,'sat')
lahf_eax=(eax&0xffff00ff)|((f&FIVE)<<8)|0x200
check('flags-LAHF-AH-live-negative',[],lahf_eax!=eax,'sat')
check('flags-LAHF-AH-dead',[],((lahf_eax^eax)&0xffff00ff)!=0,'unsat')
check('flags-LAHF-BSWAP-EAX-negative',[],swap(lahf_eax)!=swap(eax),'sat')
clobbered_ah=z3.BitVec('clobbered_AH',8)
wrong=(body&z3.BitVecVal(~FIVE&0xffffffff,32))|(z3.ZeroExt(24,clobbered_ah)&FIVE)
check('flags-LAHF-snapshot-clobbered-negative',[preserved_other_than_CF_OF],((wrong^f)&FIVE)!=0,'sat')
check('flags-LAHF-IF-changed-negative',[(body^f)==0x200],((restored^f)&0x200)!=0,'sat')
original='pushfd;xchg dl,dh;rol edx,16;xchg dl,dh;popfd'
variants=[('LAHF_AH_and_OF_dead','lahf;xchg dl,dh;rol edx,16;xchg dl,dh;sahf',0xffff00ff,DEFINED&~OF),
 ('no_save_CF_OF_dead','xchg dl,dh;rol edx,16;xchg dl,dh',0xffffffff,DEFINED&~(CF|OF)),
 ('LAHF_save_EAX_OF_dead','push eax;lahf;xchg dl,dh;rol edx,16;xchg dl,dh;sahf;pop eax',0xffffffff,DEFINED&~OF),
 ('LAHF_SETO_full_arithmetic','push eax;seto al;lahf;xchg dl,dh;rol edx,16;xchg dl,dh;add al,0x7f;sahf;pop eax',0xffffffff,DEFINED)]
REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
uc=Uc(UC_ARCH_X86,UC_MODE_32);uc.mem_map(0x100000,0x10000);uc.mem_map(0x200000,0x2000)
ret=0x10f000;stack=0x201000
def execute(code,value,flags):
 uc.mem_write(0x100000,code+b'\xc3');uc.mem_write(stack,struct.pack('<I',ret))
 for j,r in enumerate(REGS):uc.reg_write(r,0x13579bdf+j*0x1020304)
 uc.reg_write(UC_X86_REG_EDX,value);uc.reg_write(UC_X86_REG_ESP,stack);uc.reg_write(UC_X86_REG_EFLAGS,flags|2)
 uc.emu_start(0x100000,ret,count=64)
 return [uc.reg_read(r) for r in REGS],uc.reg_read(UC_X86_REG_EFLAGS)
rng=random.Random(0x386486);values=[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678]+[rng.getrandbits(32) for _ in range(10)]
flagbits=[1,4,16,64,128,2048];tests=[];old=asm(original)
for name,source,amask,fmask in variants:
 new=asm(source);count=0
 for mask in range(64):
  flags=2|sum(v for j,v in enumerate(flagbits) if mask>>j&1)
  for control in [0,0x200,0x400,0x600]:
   for value in values:
    a,fa=execute(old,value,flags|control);b,fb=execute(new,value,flags|control)
    assert ((a[0]^b[0])&amask)==0 and a[1:]==b[1:]
    assert ((fa^fb)&(fmask|0x600))==0,(name,value,flags,fa,fb)
    count+=1
 tests.append({'name':name,'original_hex':old.hex(),'alternative_hex':new.hex(),
  'pairs':count,'EAX_live_mask':hex(amask),'arithmetic_flags_live_mask':hex(fmask),
  'IF_DF_preserved_in_machine_cases':True,'TF_RF_exception_contract':'not certified by Unicorn normal execution'})
# A concrete missing-stack counterexample, independent of endpoint arithmetic.
faults=[]
for label,code in [('PUSHFD_reference',old),('LAHF_no_stack',asm(variants[0][1]))]:
 v=Uc(UC_ARCH_X86,UC_MODE_32);v.mem_map(0x100000,0x10000);v.mem_map(0x200000,0x1000)
 v.mem_write(0x100000,code+b'\xc3');v.mem_write(0x200000,struct.pack('<I',ret));v.reg_write(UC_X86_REG_ESP,0x200000)
 accesses=[]
 def invalid(u,access,address,size,value,user):
  accesses.append({'access':access,'address':hex(address),'size':size});return False
 v.hook_add(UC_HOOK_MEM_INVALID,invalid)
 try:v.emu_start(0x100000,ret,count=64);outcome='completed'
 except UcError as e:outcome=str(e)
 faults.append({'variant':label,'outcome':outcome,'invalid_accesses':accesses})
assert faults[0]['invalid_accesses'] and faults[1]['outcome']=='completed'
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'SMT':proofs,'machine_tests':tests,
 'machine_pair_count':sum(x['pairs'] for x in tests),'stack_frontier_negative':faults,
 'Intel_documented_saver_cycles':{'PUSHFD_POPFD':9,'LAHF_SAHF':5,'conditional_saving':4,
  'excludes':'payload, waits, prefixes, stack/fault and decoding effects; not a Windows speedup'},
 'manual_sources':[
  'https://www.scs.stanford.edu/nyu/04fa/lab/i386/LAHF.htm',
  'https://www.ardent-tool.com/CPU/docs/Intel/386/manuals/prref386/SAHF.htm',
  'https://www.scs.stanford.edu/nyu/04fa/lab/i386/PUSHF.htm',
  'https://www.scs.stanford.edu/nyu/04fa/lab/i386/POPF.htm'],
 'remaining_gates':['actual caller AH/CF/OF liveness in every entry','saved AH not consumed or overwritten by payload',
  'stack footprint/aliases/exception recovery and asynchronous observers','TF/RF/debugger operation on modified code',
  'actual profile PIT and Windows workload frequency'],
 'integration_approved':False,'Windows_or_ISO_modified':False}
(N/'FLAGS-contract-matrix.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'SMT_cases':len(proofs),'machine_pairs':out['machine_pair_count'],'stack_negative_preserved':True,'admitted':0}))
