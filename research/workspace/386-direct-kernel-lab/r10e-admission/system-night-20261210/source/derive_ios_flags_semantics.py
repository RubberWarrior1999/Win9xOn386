"""Strengthen IOS endpoint proof by interpreting the decoded instructions.
Original local machine tests are reused; their bytes have not changed.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(P/'r10-performance-integration/tools/python'),str(D/'xp486-cpuid/tools/python')]
import z3,capstone as C
MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True
parent=json.loads((N/'IOS-FLAGS-local-contract.json').read_text())
OLD=bytes.fromhex(parent['sites'][0]['original']);NEW=bytes.fromhex(parent['sites'][0]['exact_size_alternative'])
F=z3.BitVec('ios_actual_input_EFLAGS',32);regs={k:z3.BitVec('ios_input_'+k,32) for k in ['eax','ecx','edx','ebx','esp','ebp','esi','edi']}
M=z3.Array('ios_input_memory',z3.BitVecSort(32),z3.BitVecSort(8));valid=z3.And(F&~0x7fd7==0,F&2==2)
def store32(m,p,v):
 for j in range(4):m=z3.Store(m,p+j,z3.Extract(8*j+7,8*j,v))
 return m
def load32(m,p):return z3.Concat(*[z3.Select(m,p+j) for j in [3,2,1,0]])
def execute(raw):
 r=dict(regs);flags=F;mem=M;trace=[];length=0
 for i in MD.disasm(raw,0):
  length+=i.size;trace.append({'offset':i.address,'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str})
  if i.mnemonic=='pushfd':
   r['esp']=r['esp']-4
   mem=store32(mem,r['esp'],flags&~0x30000) # PUSHFD image clears RF/VM.
  elif i.mnemonic=='popfd':
   image=load32(mem,r['esp']);r['esp']=r['esp']+4
   flags=(flags&~0x7fd5)|(image&0x7fd5) # Ring0 386 writable FLAGS; reserved bit1 stays1.
  elif i.mnemonic=='mov':
   a,b=i.operands;assert a.type==C.x86.X86_OP_REG and a.size==4 and b.type==C.x86.X86_OP_IMM
   r[i.reg_name(a.reg)]=z3.BitVecVal(b.imm,32)
  elif i.mnemonic=='lea':
   a,b=i.operands;assert a.type==C.x86.X86_OP_REG and a.size==4 and b.type==C.x86.X86_OP_MEM
   effective=z3.BitVecVal(b.mem.disp,32)
   if b.mem.base:effective+=r[i.reg_name(b.mem.base)]
   if b.mem.index:effective+=r[i.reg_name(b.mem.index)]*b.mem.scale
   r[i.reg_name(a.reg)]=effective # No memory read, no EFLAGS update.
  else:raise ValueError(('unsupported semantic operation',i.mnemonic))
 assert length==len(raw)
 return r,flags,mem,trace
a,af,am,at=execute(OLD);b,bf,bm,bt=execute(NEW)
def query(name,constraints,result):
 s=z3.Solver();s.add(valid,*constraints);q=s.to_smt2();p=N/(name+'.smt2');p.write_text(q,encoding='utf-8',newline='\n')
 got=str(s.check());assert got==result
 return {'query':p.name,'query_file_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'result':got,
  'counterexample':str(s.model()) if got=='sat' else None}
gpr=query('IOS-derived-registers-FLAGS',[z3.Or(*[a[k]!=b[k] for k in regs],af!=bf)],'unsat')
q=z3.BitVec('ios_observer_address',32)
outside=z3.And(*[q!=regs['esp']-4+j for j in range(4)])
memory=query('IOS-derived-live-memory',[outside,z3.Select(am,q)!=z3.Select(bm,q)],'unsat')
neg=query('IOS-derived-dead-stack-observer-negative',[z3.Select(am,regs['esp']-4)!=z3.Select(bm,regs['esp']-4)],'sat')
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent_report':'IOS-FLAGS-local-contract.json',
 'parent_report_SHA256':hashlib.sha256((N/'IOS-FLAGS-local-contract.json').read_bytes()).hexdigest(),
 'original_decoded_trace':at,'new_decoded_trace':bt,'queries':[gpr,memory,neg],
 'preconditions':['normal Ring0 80386 FLAGS value with reserved bit1 set; no VM/RF',
  'ordinary private readable/writable stack, no faults or asynchronous observers in this local model',
  'the4-byte stack residue below restored ESP is dead; no global lifetime/alias/fault claim'],
 'methodology_correction':'The earlier endpoint query directly stipulated equal output FLAGS/register expressions. Retain it as a local model assertion, but use this decoded PUSHFD/store/MOV/load/POPFD derivation for the semantic endpoint certificate.',
 'unchanged_machine_tests_reused':{'inputs':parent['normal_machine_inputs'],'alternative_pairs':parent['normal_machine_inputs']*parent['alternatives_per_input'],
  'reason':'Only the symbolic derivation was strengthened; no instruction bytes or machine harness changed.'},
 'new_binary_admission':False,'fault_and_async_contract_closed':False,'Windows_or_ISO_modified':False}
(N/'IOS-FLAGS-derived-semantic-proof.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'decoded_original_instructions':len(at),'decoded_new_instructions':len(bt),'UNSAT':2,'SAT_negative':1,'admitted':False}))
