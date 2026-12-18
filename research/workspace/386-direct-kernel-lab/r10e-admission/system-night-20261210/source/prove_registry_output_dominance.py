"""Finite over-approximate CFG proof: zero return must follow output write.
Conditional on ordinary disjoint registry/heap/stack memory and callees not
mutating the private caller return-status slot unless explicitly passed it.
This is not full memory, exception or initializer admission.
"""
from pathlib import Path
import sys,json,hashlib,datetime,time
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from le_readonly_v3 import LE,modules
import capstone as C,z3 as Z
r=json.loads((N/'core-LE/me-VMM.json').read_text());raw=Path(r['source']).read_bytes();le=LE(raw,dict(modules(raw))['VMM'])
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;X=C.x86
start,end=0x3c6b,0x4290;buf=le.at(18,start,end-start);decoded=list(md.disasm(buf,start));ins={i.address:i for i in decoded};assert sum(i.size for i in decoded)==len(buf)
assert ins[0x4273].bytes.hex()=='8938'
regnames=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];index={r:i for i,r in enumerate(regnames)}
# State bits: register zero predicates, local status zero, ZF, output committed.
SZ=Z.BitVecSort(11);state=Z.BitVec('state',11);fresh=Z.BitVec('fresh',11)
fp=Z.Fixedpoint();fp.set(engine='datalog',timeout=180000);fp.declare_var(state,fresh)
ps={a:Z.Function('pc_'+format(a,'x'),SZ,Z.BoolSort()) for a in ins};bad=Z.Function('zero_return_without_output',Z.BoolSort());fp.register_relation(*ps.values(),bad)
mask=lambda x:Z.BitVecVal(x,11)
def bit(s,k):return (s&mask(1<<k))!=mask(0)
def setbit(s,k,v):return (s&~mask(1<<k))|Z.If(v,mask(1<<k),mask(0))
def unknown(s,k):return setbit(s,k,bit(fresh,k))
def slot(op):return op.type==X.X86_OP_MEM and op.mem.base==X.X86_REG_EBP and op.mem.index==0 and op.mem.disp==-0x10

def reg(op):
 if op.type!=X.X86_OP_REG:return None
 name=md.reg_name(op.reg);return index.get(name)

calls=[];status_writes=[];unsupported=[]
for a,i in ins.items():
 s=state;ops=i.operands;nextpc=a+i.size;zfhandled=False
 if i.mnemonic=='ret':
  fp.rule(bad(),[ps[a](state),bit(state,0),Z.Not(bit(state,10))]);continue
 if i.mnemonic=='call':
  # No output pointer is passed before its sole local write; any aliasing
  # through other arguments remains an explicit assumption, not a theorem.
  for k in [0,1,2,9]:s=unknown(s,k)
  calls.append({'offset':hex(a),'target':i.op_str})
 elif i.mnemonic in ['mov','movzx','movsx'] and len(ops)==2:
  d,v=ops;dr=reg(d);vr=reg(v)
  if slot(d):
   s=setbit(s,8,bit(s,vr)) if vr is not None else setbit(s,8,Z.BoolVal(v.imm==0)) if v.type==X.X86_OP_IMM else unknown(s,8)
   status_writes.append({'offset':hex(a),'asm':i.mnemonic+' '+i.op_str})
  elif dr is not None:
   if vr is not None:s=setbit(s,dr,bit(s,vr))
   elif v.type==X.X86_OP_IMM:s=setbit(s,dr,Z.BoolVal(v.imm==0))
   elif slot(v):s=setbit(s,dr,bit(s,8))
   else:s=unknown(s,dr)
  # Partial-register writes are conservatively unconstrained full-register zero.
  elif d.type==X.X86_OP_REG:
   name=md.reg_name(d.reg);parent={'ax':'eax','al':'eax','ah':'eax','cx':'ecx','cl':'ecx','ch':'ecx','dx':'edx','dl':'edx','dh':'edx','bx':'ebx','bl':'ebx','bh':'ebx','si':'esi','di':'edi','bp':'ebp','sp':'esp'}.get(name)
   assert parent is not None,name;s=unknown(s,index[parent])
 elif i.mnemonic=='lea':
  d,v=ops;dr=reg(d);assert dr is not None
  # A valid private EBP-relative local address is nonzero in this contract.
  s=setbit(s,dr,Z.BoolVal(False)) if v.mem.base==X.X86_REG_EBP and not v.mem.index else unknown(s,dr)
 elif i.mnemonic=='pop':
  dr=reg(ops[0]);assert dr is not None;s=unknown(s,dr)
 elif i.mnemonic in ['push','leave','nop']:
  if i.mnemonic=='leave':s=unknown(s,5)
 elif i.group(C.CS_GRP_JUMP):
  assert ops[0].type==X.X86_OP_IMM
  target=ops[0].imm;assert target in ins,(hex(a),hex(target))
  if i.mnemonic=='jmp':fp.rule(ps[target](s),ps[a](state));continue
  if i.mnemonic in ['je','jz','jne','jnz']:
   cond=bit(state,9) if i.mnemonic in ['je','jz'] else Z.Not(bit(state,9))
   fp.rule(ps[target](s),[ps[a](state),cond]);fp.rule(ps[nextpc](s),[ps[a](state),Z.Not(cond)]);continue
  # Other condition flags are not modeled: both successors remain reachable.
  fp.rule(ps[target](s),ps[a](state));fp.rule(ps[nextpc](s),ps[a](state));continue
 else:
  # Conservatively model all destination registers written by arithmetic,
  # including partial registers, while preserving source-only TEST/CMP.
  if i.mnemonic not in ['test','cmp'] and ops:
   d=ops[0];dr=reg(d)
   knownzero=(i.mnemonic in ['xor','sub'] and len(ops)==2 and d.type==ops[1].type==X.X86_OP_REG and d.reg==ops[1].reg)
   knownzero|=(i.mnemonic=='and' and len(ops)==2 and ops[1].type==X.X86_OP_IMM and ops[1].imm==0)
   knownnonzero=(i.mnemonic=='or' and len(ops)==2 and ops[1].type==X.X86_OP_IMM and ops[1].imm!=0)
   if slot(d):
    s=setbit(s,8,Z.BoolVal(True)) if knownzero else setbit(s,8,Z.BoolVal(False)) if knownnonzero else unknown(s,8)
    status_writes.append({'offset':hex(a),'asm':i.mnemonic+' '+i.op_str})
   elif dr is not None:s=setbit(s,dr,Z.BoolVal(True)) if knownzero else setbit(s,dr,Z.BoolVal(False)) if knownnonzero else unknown(s,dr)
   elif d.type==X.X86_OP_REG:
    _,writes=i.regs_access()
    for w in writes:
     name=md.reg_name(w)
     if name in index:s=unknown(s,index[name])
  if i.mnemonic in ['test','cmp'] and len(ops)==2:
   d,v=ops;dr=reg(d)
   if i.mnemonic=='test' and dr is not None and v.type==X.X86_OP_REG and d.reg==v.reg:s=setbit(s,9,bit(s,dr));zfhandled=True
   elif i.mnemonic=='cmp' and v.type==X.X86_OP_IMM and v.imm==0 and (dr is not None or slot(d)):s=setbit(s,9,bit(s,dr if dr is not None else 8));zfhandled=True
  if not zfhandled and i.eflags&(C.X86_EFLAGS_MODIFY_ZF|C.X86_EFLAGS_UNDEFINED_ZF|C.X86_EFLAGS_SET_ZF|C.X86_EFLAGS_RESET_ZF):s=unknown(s,9)
 if a==0x4273:s=setbit(s,10,Z.BoolVal(True))
 assert nextpc in ins,(hex(a),i.mnemonic)
 fp.rule(ps[nextpc](s),ps[a](state))
# Initially all registers, status and ZF may vary; output-write bit is clear.
fp.rule(ps[start](state),Z.Not(bit(state,10)))
q=N/'VMM-RegOpenKey-output-dominance.smt2';q.write_text(fp.sexpr()+'\n(query zero_return_without_output)\n',encoding='utf-8',newline='\n')
t=time.monotonic();answer=str(fp.query(bad()));elapsed=time.monotonic()-t
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stock_source':r['source'],'SHA256':r['source_sha256'],
 'object':18,'range':[hex(start),hex(end)],'instructions':len(ins),'abstract_state_bits':11,'calls':calls,'return_status_writes':status_writes,
 'query':q.name,'query_SHA256':hashlib.sha256(q.read_bytes()).hexdigest(),'result':answer,'solver_host_seconds':elapsed,
 'conditional_32bit_return_zero_dominance_proved':answer=='unsat',
 'assumptions':['Valid disjoint private stack/registry/heap regions; arbitrary indirect heap writes do not alias the local return status','C callees preserve nonvolatile registers and do not mutate unpassed private status slot','Normal successful instruction fetch/data access; no asynchronous observer or exception modeled'],
 'limitations':['Not a full provider/initializer equivalence certificate','Outer CWDE returns AX: a separate return-range contract is still required','No live residency, output pointer validation, fault recovery, or global entry closure'],
 'integration_approved':False,'Windows_or_ISO_modified':False}
if answer!='unsat':out['answer_excerpt']=str(fp.get_answer())[:8000]
(N/'VMM-RegOpenKey-output-dominance.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'instructions':len(ins),'result':answer,'seconds':elapsed,'integration_approved':False}))
