"""Exact-size IOS FLAGS roundtrip: local contract, never a blanket admission.
No device predicate or diagnostic is removed; the PGCDVSD check stays intact.
"""
from pathlib import Path
import sys,json,struct,hashlib,datetime,itertools,collections
N=Path(__file__).resolve().parents[1];P=N.parent.parent;D=P.parent
sys.path[:0]=[str(N/'source'),str(P/'r10-performance-integration/tools/python'),str(D/'xp486-cpuid/tools/python')]
import z3,capstone as C
from unicorn import *
from unicorn.x86_const import *
from le_readonly_v2 import LE
MD=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);MD.detail=True
OLD=bytes.fromhex('9cb8010000009d');EXACT=bytes.fromhex('8d042501000000');COMPACT=bytes.fromhex('b801000000')
assert len(list(MD.disasm(EXACT,0)))==1 and next(MD.disasm(EXACT,0)).mnemonic=='lea'
def sha(b):return hashlib.sha256(b).hexdigest()
def solver(name,s,expected):
 q=s.to_smt2();path=N/(name+'.smt2');path.write_text(q,encoding='utf-8',newline='\n')
 result=str(s.check());assert result==expected
 return {'query':path.name,'query_file_sha256':sha(path.read_bytes()),'result':result,
         'counterexample':str(s.model()) if result=='sat' else None}
F,SP,Q=z3.BitVecs('ios_FLAGS ios_ESP observer_address',32);M=z3.Array('ios_initial_bytes',z3.BitVecSort(32),z3.BitVecSort(8))
oldM=M
for j in range(4):oldM=z3.Store(oldM,SP-4+j,z3.Extract(8*j+7,8*j,F))
s=z3.Solver();s.add(z3.And(*[Q!=SP-4+j for j in range(4)]),z3.Select(oldM,Q)!=z3.Select(M,Q))
memory=solver('IOS-flags-live-memory-excluding-dead-stack-word',s,'unsat')
s=z3.Solver();s.add(z3.Select(oldM,SP-4)!=z3.Select(M,SP-4))
negative=solver('IOS-flags-inactive-stack-is-observable-negative',s,'sat')
# EAX becomes1; other GPRs, ESP and admissible FLAGS are the same at the end.
regs=z3.BitVecs('EAX ECX EDX EBX ESP EBP ESI EDI',32)
oldregs=[z3.BitVecVal(1,32),*regs[1:]];newregs=[z3.BitVecVal(1,32),*regs[1:]]
s=z3.Solver();s.add(z3.Or(*[a!=b for a,b in zip(oldregs,newregs)],F!=F))
endpoint=solver('IOS-flags-endpoint-registers-and-FLAGS',s,'unsat')
u=Uc(UC_ARCH_X86,UC_MODE_32);u.mem_map(0x100000,0x1000);u.mem_map(0x200000,0x2000)
R=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
stack=0x201000;cases=0
def machine(code,flags,value):
 u.mem_write(0x100000,code);u.ctl_remove_cache(0x100000,0x101000)
 initial=bytearray(range(64));struct.pack_into('<I',initial,28,0x1000abcd)
 u.mem_write(stack-32,bytes(initial))
 for i,r in enumerate(R):u.reg_write(r,(value+i*0x1020304)&0xffffffff)
 u.reg_write(UC_X86_REG_ESP,stack);u.reg_write(UC_X86_REG_EFLAGS,flags)
 u.emu_start(0x100000,0x100000+len(code),count=8)
 return [u.reg_read(r) for r in R],u.reg_read(UC_X86_REG_EFLAGS),bytes(u.mem_read(stack-32,64))
for bits,ifdf,iopl,nt,value in itertools.product(range(64),range(4),range(4),range(2),[0,1,0xffffffff,0x80000000,0x7fffffff,0x12345678,0xa5a55a5a,0xff00ff00]):
 ar=sum(((bits>>j)&1)<<shift for j,shift in enumerate([0,2,4,6,7,11]));flags=2|ar|((ifdf&1)<<9)|((ifdf>>1)<<10)|(iopl<<12)|(nt<<14)
 a,af,am=machine(OLD,flags,value)
 for code in [EXACT,COMPACT]:
  b,bf,bm=machine(code,flags,value);assert a==b and af==bf
  assert am[:28]==bm[:28] and am[32:]==bm[32:]
 cases+=1
rows=[]
index=json.loads((N/'core-LE-qualified-index.json').read_text())
for system in ['98fe','98se','me']:
 entry=next(r for r in index['qualified_modules'] if r['system']==system and r['name']=='ios.vxd')
 graph=json.loads(Path(entry['path']).read_text());raw=Path(graph['source']).read_bytes();assert sha(raw)==graph['source_sha256']
 le=LE(raw);d=le.ddb_info();so,sa=d['service_table'];obj,start=le.target(so,sa+4*0x14)
 hits=[(o,b.find(OLD)) for o,b in le.buffers.items() if OLD in b];assert len(hits)==1
 o,a=hits[0];assert o==obj
 assert any(p['object']==o and int(p['push_offset'],16)==a for p in graph['local_FLAGS_pairs'])
 call=next(MD.disasm(le.buffers[o][a-5:a],a-5));assert call.mnemonic=='call' and call.size==5
 rr=[r for k,r in le.fixups.items() if k[0]==o and a-5<=k[1]<a]
 callee=rr[0]['target'] if rr else (o,call.operands[0].imm)
 assert callee[0]==o
 # Superset CFG stack-depth proof: all normal callee exits are plain RET,
 # no outgoing calls/unknown transfers or hidden ESP adjustment are accepted.
 work=[(callee[1],0)];seen=set();returns=[];decoded=[]
 while work:
  pc,depth=work.pop()
  if (pc,depth) in seen:continue
  seen.add((pc,depth));assert len(seen)<256 and 0<=depth<=16
  i=next(MD.disasm(le.buffers[o][pc:pc+15],pc),None);assert i
  decoded.append({'offset':pc,'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str,'stack_depth':depth})
  if i.mnemonic=='ret':assert not i.op_str and depth==0;returns.append(pc);continue
  assert not i.group(C.CS_GRP_CALL) and i.mnemonic not in ['int','iret','iretd','ljmp','lcall','leave','enter']
  _,writes=i.regs_access()
  if i.mnemonic=='push':depth+=4
  elif i.mnemonic=='pop':depth-=4
  else:assert C.x86.X86_REG_ESP not in writes
  if i.group(C.CS_GRP_JUMP):
   assert i.operands[0].type==C.x86.X86_OP_IMM;work.append((i.operands[0].imm,depth))
   if i.mnemonic=='jmp':continue
  work.append((pc+i.size,depth))
 assert returns
 interior_fixups=[r for r in le.records if r['target'] and r['target'][0]==o and a<=r['target'][1]<a+7]
 interior_direct=[]
 for t in graph['indirect_and_direct_transfers']:
  for target in t['targets']:
   if target[0]==o and a<target[1]<a+7:interior_direct.append(t)
 rows.append({'system':system,'source_SHA256':sha(raw),'normal_service_ordinal':'0x14',
  'service_name_not_inferred':True,'function_entry':(obj,start),'site':(o,a),
  'original':OLD.hex(),'exact_size_alternative':EXACT.hex(),'compact_alternative':COMPACT.hex(),
  'preceding_call':{'offset':a-5,'bytes':call.bytes.hex(),'callee':callee},
  'callee_superset_CFG':decoded,'callee_plain_RET_depth0_exits':sorted(set(returns)),
  'preceding_call_uses_same_stack_word_when_normal_RET_completes':True,
  'known_fixup_targets_in_span':interior_fixups,'known_rooted_direct_interior_entries':interior_direct,
  'all_global_indirect_or_code_observer_contracts_closed':False,
  'device_predicate_and_PGCDVSD_comparison_unchanged':True,
  'TF_individual_instruction_events_differ':True,'Strict_candidate':False,
  'remaining':['live private stack word must be dead/resident/writable with legitimate async/fault recovery',
    'all relevant indirect/interior/code-copy observers','PIT per CPU and actual invocation frequency',
    'installed/live code identity and native Windows regression'],
  'binary_admitted':False})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sites':rows,
 'SMT':[memory,negative,endpoint],'normal_machine_inputs':cases,'alternatives_per_input':2,
 'normal_endpoint_GPR_FLAGS_and_live_stack_agree':True,
 'not_full_memory_equivalence':'The inactive4-byte stack residue differs; its liveness and async/fault contracts remain mandatory.',
 'manual_80386_theory':{'PUSHFD':4,'MOV_reg_imm':2,'POPFD':5,'LEA':2,'original_sum':11,'alternative_sum':2,'nominal_saved':9,
   'caveat':'Instruction table only; exact SIB encoding/fetch/prefetch and emulator/Windows costs not measured.'},
 'new_binary_admissions':0,'Windows_or_ISO_modified':False}
(N/'IOS-FLAGS-local-contract.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'systems':len(rows),'machine_inputs':cases,'alternative_pairs':2*cases,'new_admissions':0}))
