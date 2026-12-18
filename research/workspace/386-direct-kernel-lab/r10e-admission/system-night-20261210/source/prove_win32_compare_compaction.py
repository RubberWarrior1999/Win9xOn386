"""Performance local stuttering proof, arbitrary aliases and per-data-access states.

No kernel binary written. Instruction-fetch/recovery-PC and observer closure stay open.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python'),str(N/'source')]
import z3 as Z,capstone as C
from le_readonly_v3 import LE
X=C.x86;MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True
REGS=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];BV=lambda x:Z.BitVecVal(x&0xffffffff,32)
def read(m,a):return Z.simplify(Z.Concat(*[Z.Select(m,a+BV(j)) for j in [3,2,1,0]]))
def store(m,a,v):
 for j in range(4):m=Z.Store(m,a+BV(j),Z.Extract(j*8+7,j*8,v))
 return m
def ea(i,op,s):
 a=BV(op.mem.disp)
 if op.mem.base:a+=s['r'][i.reg_name(op.mem.base)]
 if op.mem.index:a+=s['r'][i.reg_name(op.mem.index)]*BV(op.mem.scale)
 assert not op.mem.segment
 return Z.simplify(a)
def event(s,i,kind,a,value=None):
 s['events'].append({'pc':i.address,'kind':kind,'address':a,'value':value,
  'r':dict(s['r']),'f':s['f'],'m':s['m']})
def operand(i,op,s):
 if op.type==X.X86_OP_REG:return s['r'][i.reg_name(op.reg)]
 if op.type==X.X86_OP_IMM:return BV(op.imm)
 assert op.type==X.X86_OP_MEM and op.size==4
 a=ea(i,op,s);event(s,i,'read32',a);return read(s['m'],a)
def assign(i,op,v,s):
 if op.type==X.X86_OP_REG:s['r'][i.reg_name(op.reg)]=Z.simplify(v)
 else:
  assert op.type==X.X86_OP_MEM and op.size==4
  a=ea(i,op,s);event(s,i,'write32',a,v);s['m']=store(s['m'],a,v)
def cmpflags(a,b,f):
 v=a-b;parity=Z.Extract(0,0,v)==1
 for j in range(1,8):parity=Z.Xor(parity,Z.Extract(j,j,v)==1)
 conditions={0:Z.ULT(a,b),2:Z.Not(parity),4:((a^b^v)&BV(16))!=0,
  6:v==0,7:Z.Extract(31,31,v)==1,11:Z.Extract(31,31,(a^b)&(a^v))==1}
 for bit,condition in conditions.items():f=(f&~BV(1<<bit))|Z.If(condition,BV(1<<bit),BV(0))
 return Z.simplify(f)
def execute(raw,start):
 ins={i.address:i for i in MD.disasm(raw,start)}
 initial={'r':{r:Z.BitVec('input_'+r,32) for r in REGS},'m':Z.Array('initial_memory',Z.BitVecSort(32),Z.BitVecSort(8)),
  'f':Z.BitVec('input_EFLAGS',32),'path':Z.BoolVal(True),'pc':start,'events':[],'trace':[]}
 todo=[initial];ends=[]
 while todo:
  s=todo.pop();assert len(s['trace'])<32
  i=ins[s['pc']];s['trace'].append(i.address);n=i.address+i.size
  if i.mnemonic=='mov':assign(i,i.operands[0],operand(i,i.operands[1],s),s)
  elif i.mnemonic=='cmp':s['f']=cmpflags(operand(i,i.operands[0],s),operand(i,i.operands[1],s),s['f'])
  elif i.mnemonic=='jne':
   eq=(s['f']&BV(0x40))!=0
   for cond,pc in [(eq,n),(Z.Not(eq),i.operands[0].imm)]:
    todo.append({'r':dict(s['r']),'m':s['m'],'f':s['f'],'path':Z.And(s['path'],cond),'pc':pc,
     'events':list(s['events']),'trace':list(s['trace'])})
   continue
  elif i.mnemonic=='ret':
   event(s,i,'read32',s['r']['esp']);s['return']=read(s['m'],s['r']['esp'])
   s['r']['esp']+=BV(4+i.operands[0].imm);ends.append(s);continue
  else:raise ValueError((i.mnemonic,i.op_str))
  s['pc']=n;todo.append(s)
 return ends
def differences(a,b):return [a['r'][r]!=b['r'][r] for r in REGS]+[a['f']!=b['f'],a['m']!=b['m']]
def check(name,assumptions,diffs):
 s=Z.Solver();s.set(timeout=30000);s.add(*assumptions,Z.Or(*diffs));ans=str(s.check());assert ans=='unsat',(name,ans)
 q=N/(name+'.smt2');q.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
 return {'query':q.name,'SHA256':hashlib.sha256(q.read_bytes()).hexdigest(),'result':ans}
contracts=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text());rows=[]
for module in contracts['modules']:
 w=next(w for w in module['workers'] if w['ordinal']=='0x5a');system=module['system'];start=w['target'][1]
 original=bytes.fromhex(''.join(i['bytes'] for i in w['instructions']));assert len(original)==32
 assert original[20:26]==bytes.fromhex('75048bc1891e')
 compact=original[:20]+bytes.fromhex('7502891e')+original[26:];assert len(compact)==30
 le=LE(Path(module['source']).read_bytes());assert hashlib.sha256(le.raw).hexdigest()==module['source_sha256']
 assert le.at(1,start,32)==original
 assert not any((1,start+j) in le.fields for j in range(32))
 old=execute(original,start);new=execute(compact,start);proofs=[];paths=[]
 for k,(a,b) in enumerate(zip(old,new)):
  assert len(a['events'])==len(b['events'])
  feasible=Z.Solver();feasible.add(a['path'],b['path']);assert feasible.check()==Z.sat
  proofs.append(check(f'Win32-compact-{system}-path{k}-endpoint',[a['path'],b['path']],differences(a,b)+[a['return']!=b['return']]))
  # Every real data access has equal pre-state and address/value, including RET.
  # This proves data-fault stuttering under identical access permissions; it does
  # not establish that Windows' recovery dispatcher tolerates the changed EIP.
  event_rows=[]
  for j,(x,y) in enumerate(zip(a['events'],b['events'])):
   assert x['kind']==y['kind']
   d=differences(x,y)+[x['address']!=y['address']]
   if x['value'] is not None:d.append(x['value']!=y['value'])
   proofs.append(check(f'Win32-compact-{system}-path{k}-event{j}',[a['path'],b['path']],d))
   event_rows.append({'original_PC':hex(x['pc']),'compact_PC':hex(y['pc']),'operation':x['kind'],
    'all_GPR_full_EFLAGS_entire_pre_memory_address_and_write_value_equal':True})
  paths.append({'path':k,'feasible':True,'original_trace':[hex(x) for x in a['trace']],
   'compact_trace':[hex(x) for x in b['trace']],'data_accesses':event_rows})
 rows.append({'system':system,'source_SHA256':module['source_sha256'],'object':1,'offset':hex(start),
  'original_bytes':original.hex(),'compact_bytes':compact.hex(),'bytes_saved':2,'executed_removed_instruction':'MOV EAX,ECX only on equality path',
  'fixup_fields_in_window':0,'paths':paths,'proofs':proofs})
# Without the equality branch guard, the removed move is not an identity.
x,y=Z.BitVecs('negative_EAX negative_ECX',32);s=Z.Solver();s.add(x!=y);assert s.check()==Z.sat
negative={'result':'sat','EAX':s.model()[x].as_long(),'ECX':s.model()[y].as_long(),'guard_required':True}
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,'UNSAT_queries':sum(len(r['proofs']) for r in rows),
 'proof_scope':['actual decoded instructions; arbitrary byte-array memory and symbolic stack/frame/target addresses, no disjointness assumption',
  'full32bit GPRs and full modeled EFLAGS including preserved bits; modulo32bit linear offsets',
  'same ordered data-access widths/addresses/values and pre-access architectural states under a PC mapping',
  'no access removed or strengthened; original ordinary load/compare/store concurrency contract is not upgraded'],
 'guard_negative':negative,
 'still_open':['all direct/indirect entries and code read/copy observers','segment and page residency, instruction-fetch and partial-store exceptions',
  'Windows fault/recovery EIP mapping and kernel instrumentation expectations','asynchronous code observers and scheduling equivalence',
  'per-profile timing, dynamic match frequency and private Windows regressions'],
 'strict_TF_DB_sequence_equivalence':False,'Performance_local_contract_only':True,'admitted':False,
 'kernel_or_ISO_or_disk_written':False}
(N/'Win32-compare-compaction-local-proof.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'systems':len(rows),'UNSAT':out['UNSAT_queries'],'bytes_saved_per_system':2,'admitted':False}))
