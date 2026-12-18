"""Bounded symbolic execution of actual selector bytes, not a Windows proof."""
from pathlib import Path
import sys,json,hashlib,datetime,ctypes
from ctypes import wintypes
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import capstone as C,z3 as Z
Z.set_param('memory_max_size',512)
k=ctypes.WinDLL('kernel32');k.GetCurrentProcess.restype=wintypes.HANDLE;k.SetPriorityClass.argtypes=[wintypes.HANDLE,wintypes.DWORD];k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
prep=json.loads((N/'CPU-guard-cost-PIT-preparation.json').read_text());code=bytes.fromhex(prep['pairs'][0][1])
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;decoded={i.address:i for i in md.disasm(code,0)}
R=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];initial={r:Z.BitVec('initial_'+r,32) for r in R}
F0=Z.BitVec('initial_FLAGS',32);M0=Z.Array('initial_stack_bytes',Z.BitVecSort(32),Z.BitVecSort(8));SP=initial['esp']
ID=Z.Bool('ID_writable');AC=Z.Bool('AC_writable');MAX=Z.BitVec('CPUID_max_leaf',32);SIG=Z.BitVec('CPUID_signature',32)
BV=lambda x:Z.BitVecVal(x&0xffffffff,32)
def read(m,a):return Z.Concat(*[Z.Select(m,a+BV(j)) for j in [3,2,1,0]])
def write(m,a,v):
 for j in range(4):m=Z.Store(m,a+BV(j),Z.Extract(j*8+7,j*8,v))
 return m
MEM=write(M0,SP,BV(0x700000))
assumptions=[(F0&BV(~0x247fd7))==0,(F0&2)==2,Z.Implies(Z.Not(ID),(F0&0x200000)==0),
 Z.Implies(Z.Not(AC),(F0&0x40000)==0),Z.UGE(SP,BV(256)),Z.ULE(SP,BV(0xfffffe00))]
seq=0;checked=[];terminal=[]
def solver(path):
 s=Z.Solver();s.set(timeout=30000);s.add(*assumptions,*path);return s
def push(st,v):st['r']['esp']-=BV(4);st['m']=write(st['m'],st['r']['esp'],v)
def pop(st):
 v=read(st['m'],st['r']['esp']);st['r']['esp']+=BV(4);return v
def operand(st,o):
 if o.type==C.x86.X86_OP_REG:return st['r'][md.reg_name(o.reg)]
 assert o.type==C.x86.X86_OP_IMM;return BV(o.imm)
def arithmetic(st,a,b,result,kind):
 global seq
 seq+=1
 cf=Z.ULT(a,b) if kind=='cmp' else Z.BoolVal(False)
 of=Z.Extract(31,31,(a^b)&(a^result))==1 if kind=='cmp' else Z.BoolVal(False)
 af=Z.Extract(4,4,a^b^result)==1 if kind=='cmp' else Z.Bool('undefined_AF_'+str(seq))
 pf=Z.Not(__import__('functools').reduce(Z.Xor,[Z.Extract(j,j,result)==1 for j in range(8)]))
 bits=BV(0)
 for mask,cond in [(1,cf),(4,pf),(16,af),(64,result==0),(128,Z.Extract(31,31,result)==1),(2048,of)]:bits|=Z.If(cond,BV(mask),BV(0))
 st['f']=(st['f']&BV(~0x8d5))|bits
def copy(st):return {'r':dict(st['r']),'f':st['f'],'m':st['m'],'ip':st['ip'],'path':list(st['path']),'trace':list(st['trace']),'route':st['route'],'cpuid':st['cpuid']}
todo=[{'r':dict(initial),'f':F0,'m':MEM,'ip':0,'path':[],'trace':[],'route':None,'cpuid':0}]
while todo:
 st=todo.pop();assert len(st['trace'])<128
 ip=st['ip'];i=decoded[ip];st['trace'].append(ip);nxt=ip+i.size;op=i.mnemonic;args=i.operands
 if ip==0x56:st['route']='native'
 if ip==0x5a:st['route']='fallback'
 if op=='pushfd':push(st,st['f']&BV(~0x30000))
 elif op=='popfd':
  v=pop(st);st['f']=v&Z.If(ID,BV(-1),BV(~0x200000))&Z.If(AC,BV(-1),BV(~0x40000))
 elif op=='pushal':
  oldsp=st['r']['esp']
  for r in R:push(st,oldsp if r=='esp' else st['r'][r])
 elif op=='popal':
  for r in reversed(R):
   v=pop(st)
   if r!='esp':st['r'][r]=v
 elif op=='push':push(st,operand(st,args[0]))
 elif op=='pop':st['r'][md.reg_name(args[0].reg)]=pop(st)
 elif op=='mov':st['r'][md.reg_name(args[0].reg)]=operand(st,args[1])
 elif op in ['xor','and','test','cmp']:
  a=operand(st,args[0]);b=operand(st,args[1]);v=a^b if op=='xor' else a-b if op=='cmp' else a&b
  arithmetic(st,a,b,v,'cmp' if op=='cmp' else 'logic')
  if op in ['xor','and']:st['r'][md.reg_name(args[0].reg)]=v
 elif op=='cpuid':
  s=solver(st['path']);s.add(Z.Not(ID));assert s.check()==Z.unsat,'Reachable CPUID without ID capability'
  leaf=Z.simplify(st['r']['eax']);assert Z.is_bv_value(leaf) and leaf.as_long() in [0,1]
  st['cpuid']+=1;st['r']['eax']=MAX if leaf.as_long()==0 else SIG
  for r in ['ebx','ecx','edx']:st['r'][r]=Z.BitVec('CPUID_'+str(len(st['trace']))+'_'+r,32)
 elif op in ['je','jz','jb']:
  cond=(st['f']&BV(64 if op in ['je','jz'] else 1))!=0
  for taken in [False,True]:
   branch=copy(st);branch['path'].append(cond if taken else Z.Not(cond));s=solver(branch['path']);answer=s.check()
   assert answer!=Z.unknown,('path feasibility unknown',s.reason_unknown())
   if answer==Z.sat:branch['ip']=args[0].imm if taken else nxt;todo.append(branch)
  continue
 elif op=='jmp':nxt=args[0].imm
 elif op=='ret':
  ret=pop(st);assert st['route'] in ['native','fallback'];terminal.append(st)
  expected_native=Z.If(Z.And(ID,MAX!=0),Z.UGE(SIG&BV(0xf00),BV(0x400)),AC)
  bad=Z.Or(ret!=BV(0x700000),st['r']['esp']!=SP+4,st['f']!=F0,
   *[st['r'][r]!=initial[r] for r in R if r!='esp'], expected_native if st['route']=='fallback' else Z.Not(expected_native))
  s=solver(st['path']);s.add(bad);answer=s.check();assert answer==Z.unsat,(st['trace'],answer,s.model() if answer==Z.sat else s.reason_unknown())
  name='CPU-guard-symbolic-endpoint-'+str(len(terminal));q=N/(name+'.smt2');assert not q.exists();q.write_text(s.to_smt2(),newline='\n')
  checked.append({'name':name,'result':str(answer),'query':q.name,'SHA256':hashlib.sha256(q.read_bytes()).hexdigest(),
   'route':st['route'],'CPUID_count':st['cpuid'],'instruction_RVAs':[hex(a) for a in st['trace']]})
  # The saved return address and incoming arguments remain unchanged, independent
  # of private spill bytes. This is a separate memory obligation.
  a=Z.BitVec('live_stack_address_'+str(len(terminal)),32);s=solver(st['path']);s.add(Z.UGE(a,SP),Z.ULE(a,SP+0x40),Z.Select(st['m'],a)!=Z.Select(MEM,a))
  answer=s.check();assert answer==Z.unsat,(st['route'],answer)
  q=N/('CPU-guard-symbolic-live-stack-'+str(len(terminal))+'.smt2');assert not q.exists();q.write_text(s.to_smt2(),newline='\n')
  checked.append({'name':q.stem,'result':str(answer),'query':q.name,'SHA256':hashlib.sha256(q.read_bytes()).hexdigest()})
  continue
 else:raise AssertionError(('Unsupported actual instruction',hex(ip),op,i.op_str))
 st['ip']=nxt;todo.append(st)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actual_fixture_code_SHA256':hashlib.sha256(code).hexdigest(),
 'source_manifest_SHA256':hashlib.sha256((N/'CPU-guard-cost-PIT-preparation.json').read_bytes()).hexdigest(),
 'reachable_terminal_paths':len(terminal),'UNSAT_queries':len(checked),'queries':checked,
 'closed':['All GPR and full modeled FLAGS restored, ESP increases by near RET only','Return address and incoming argument bytes unchanged',
 'CPUID cannot execute on modeled ID-unwritable CPU','Native/fallback route matches ID/maxleaf/family/AC predicate'],
 'assumptions':['Ordinary readable/writable private stack, no asynchronous mutation or faults during guard','Protected-mode guard-entry RF/VM clear; reserved flag bits constrained',
 'POPF ID/AC capability masking and CPUID leaves modeled explicitly; other privilege behavior is not certified','Actual fixture redirects both native/fallback exits to a local RET; no native atomic worker or VxD executed'],
 'not_proven':['Private dead stack residue equivalence','Native decoder or timing','Intermediate exceptions, TF/#DB behavior or Windows recovery',
 'Correctness of current runtime CPU flags and external/private entries'],
 'admitted':False,'VM_started':False,'Windows_disks_ISOs_modified':False}
p=N/'CPU-guard-symbolic-stack-and-dispatch-proof.json';assert not p.exists();p.write_text(json.dumps(out,indent=2));print(json.dumps({'paths':len(terminal),'UNSAT':len(checked),'admitted':False}))
