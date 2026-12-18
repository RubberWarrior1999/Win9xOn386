"""Actual worker instruction SSA, with byte-array memory and precise arithmetic
flags. Fault-free disjoint private-layout contract only; no concurrency claim.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P/'r10-performance-integration/tools/python'),str(P.parent/'xp486-cpuid/tools/python')]
import z3 as Z,capstone as C
MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True;X=C.x86
BV=lambda x:Z.BitVecVal(x&0xffffffff,32)
REGS=['eax','ecx','edx','ebx','esp','ebp','esi','edi']
FLAGS=['CF','PF','AF','ZF','SF','OF']
STACK=0x301000;FRAME=0x220000;TARGET=0x210000;RETURN=0x11f000
def read32(mem,at):return Z.simplify(Z.Concat(*[Z.Select(mem,Z.simplify(at+BV(j))) for j in [3,2,1,0]]))
def write32(mem,at,value):
 for j in range(4):mem=Z.Store(mem,Z.simplify(at+BV(j)),Z.Extract(j*8+7,j*8,value))
 return mem
def flags(a,b,result,sub=False):
 bits=[Z.Extract(j,j,result)==1 for j in range(8)];parity=bits[0]
 for bit in bits[1:]:parity=Z.Xor(parity,bit)
 of=(((a^b)&(a^result)) if sub else (~(a^b)&(a^result)))
 return {'CF':Z.ULT(a,b) if sub else Z.ULT(result,a),'PF':Z.Not(parity),
  'AF':((a^b^result)&BV(16))!=0,'ZF':result==0,'SF':Z.Extract(31,31,result)==1,
  'OF':Z.Extract(31,31,of)==1}
def address(i,op,regs):
 a=BV(op.mem.disp)
 if op.mem.base:a=a+regs[i.reg_name(op.mem.base)]
 if op.mem.index:a=a+regs[i.reg_name(op.mem.index)]*BV(op.mem.scale)
 assert op.mem.segment==0,'explicit segments require a separate model'
 return Z.simplify(a)
def operand(i,op,state):
 if op.type==X.X86_OP_REG:return state['r'][i.reg_name(op.reg)]
 if op.type==X.X86_OP_IMM:return BV(op.imm)
 assert op.type==X.X86_OP_MEM and op.size==4
 return read32(state['m'],address(i,op,state['r']))
def assign(i,op,value,state):
 if op.type==X.X86_OP_REG:state['r'][i.reg_name(op.reg)]=Z.simplify(value)
 else:
  assert op.type==X.X86_OP_MEM and op.size==4
  state['m']=write32(state['m'],address(i,op,state['r']),value)
def execute(worker,mem,initial):
 instructions={}
 for r in worker['instructions']:
  at=int(r['offset'],16);instructions[at]=next(MD.disasm(bytes.fromhex(r['bytes']),at))
 start=worker['target'][1]
 todo=[{'pc':start,'r':dict(initial),'m':mem,'f':{f:Z.Bool('input_'+f) for f in FLAGS},'path':Z.BoolVal(True),'trace':[]}]
 ends=[]
 while todo:
  state=todo.pop();assert len(state['trace'])<64
  i=instructions[state['pc']];state['trace']=state['trace']+[i.address];nextpc=i.address+i.size
  if i.mnemonic=='mov':assign(i,i.operands[0],operand(i,i.operands[1],state),state)
  elif i.mnemonic in ['add','cmp']:
   a=operand(i,i.operands[0],state);b=operand(i,i.operands[1],state)
   result=a-b if i.mnemonic=='cmp' else a+b;state['f']=flags(a,b,result,i.mnemonic=='cmp')
   if i.mnemonic=='add':assign(i,i.operands[0],result,state)
  elif i.mnemonic=='jne':
   for condition,pc in [(Z.Not(state['f']['ZF']),i.operands[0].imm),(state['f']['ZF'],nextpc)]:
    todo.append({'pc':pc,'r':dict(state['r']),'m':state['m'],'f':dict(state['f']),
                 'path':Z.And(state['path'],condition),'trace':list(state['trace'])})
   continue
  elif i.mnemonic=='ret':
   state['return_PC']=read32(state['m'],state['r']['esp'])
   state['r']['esp']=state['r']['esp']+BV(4+(i.operands[0].imm if i.operands else 0));ends.append(state);continue
  else:raise ValueError(('unsupported actual instruction',i.mnemonic))
  state['pc']=nextpc;todo.append(state)
 return ends
contract=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text())
reports=[]
for module in contract['modules']:
 for worker in module['workers']:
  v,d,c=Z.BitVecs('old_value delta_or_replacement comparand',32)
  M=Z.Array('initial_bytes',Z.BitVecSort(32),Z.BitVecSort(8));M=write32(M,BV(TARGET),v)
  args=[BV(RETURN),BV(FRAME),Z.BitVec('VM_handle',32),BV(TARGET),d]
  if worker['DWORD_parameters']==3:args.append(c)
  for j,arg in enumerate(args):M=write32(M,BV(STACK+4*j),arg)
  initial={r:Z.BitVec('input_'+r,32) for r in REGS};initial['esp']=BV(STACK)
  ordinal=int(worker['ordinal'],16);new=Z.If(v==c,d,v) if ordinal==0x5a else v+d
  result=new if ordinal==0x59 else v
  expected_memory=Z.If(v==c,write32(M,BV(TARGET),d),M) if ordinal==0x5a else write32(M,BV(TARGET),new)
  expected_memory=write32(expected_memory,BV(FRAME+0x1c),result)
  expected_regs=dict(initial);expected_regs.update(eax=result,edx=BV(FRAME),esi=BV(TARGET),
    ecx=c if ordinal==0x5a else v+d if ordinal==0x5b else d,
    esp=BV(STACK+4+4*(worker['DWORD_parameters']+2)))
  if ordinal==0x5a:expected_regs['ebx']=d
  expected_flags=flags(v,c,v-c,True) if ordinal==0x5a else flags(v,d,v+d)
  paths=[]
  for number,end in enumerate(execute(worker,M,initial)):
   differences=[end['r'][r]!=expected_regs[r] for r in REGS]
   differences += [end['f'][f]!=expected_flags[f] for f in FLAGS]
   differences += [end['m']!=expected_memory,end['return_PC']!=BV(RETURN)]
   s=Z.Solver();s.set(timeout=30000);s.add(end['path'],Z.Or(*differences));answer=str(s.check());assert answer=='unsat',(module['system'],worker['ordinal'],number,answer)
   text=s.to_smt2();name=f"Win32-worker-{module['system']}-{ordinal:x}-path{number}.smt2"
   (N/name).write_text(text,encoding='utf-8',newline='\n')
   feasible=Z.Solver();feasible.add(end['path']);assert str(feasible.check())=='sat'
   paths.append({'path':number,'result':answer,'path_feasible':True,'actual_instruction_offsets':[hex(x) for x in end['trace']],
     'query':name,'query_file_sha256':hashlib.sha256((N/name).read_bytes()).hexdigest()})
  reports.append({'system':module['system'],'source_sha256':module['source_sha256'],
   'ordinal':worker['ordinal'],'object_and_offset':worker['target'],'paths':paths,
   'all8_private_GPRs_all6_defined_arithmetic_flags_complete_byte_array_memory_and_return_PC':True})
v,d=Z.BitVecs('aliased_old aliased_delta',32)
s=Z.Solver();s.add(d!=0,v!=v+d);assert str(s.check())=='sat'
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'workers':reports,
 'UNSAT_paths':sum(len(w['paths']) for w in reports),
 'preconditions':['fault-free ordinary RAM, no asynchronous target/context writers',
  'private Ring0 stack, client-register frame and user target are disjoint',
  'fixed disjoint layout witnesses establish value/byte-array semantics; actual address/protection provenance remains separate',
  'no TF/RF/VM event-equivalence or segment/page-fault proof is inferred'],
 'alias_negative':{'case':'ExchangeAdd target aliases private Client_EAX slot',
  'worker_final_target':'old value, because final client-result store overwrites target',
  'required_public_target_after':'old+delta','counterexample_exists':True,
  'actual_accessibility_of_private_frame_from_Ring3':'not asserted; existing Ring3 write probe is preserved'},
 'atomicity_and_fault_recovery_closed':False,'new_binary_admission':False,'Windows_or_ISO_modified':False}
(N/'Win32-worker-SSA-proofs.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print('Actual-instruction SSA:9 workers;',out['UNSAT_paths'],'feasible paths UNSAT; memory/atomicity conditions remain explicit.')
