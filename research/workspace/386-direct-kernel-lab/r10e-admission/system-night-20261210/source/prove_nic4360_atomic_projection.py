"""Close a caller-specific arithmetic/concurrency sub-contract, not admission.

An atomic OR may replace the retry loop when old/temporary returns are dead.
The actual successor overwrites EDX, ECX, EAX; CMP preserves success FLAGS.
"""
from pathlib import Path
import sys,json,hashlib,datetime,struct
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import pefile,capstone as C,z3 as Z
path=next((P/'full-audit/stock/me').glob('*/nic1394.sys'));raw=path.read_bytes();pe=pefile.PE(data=raw)
assert hashlib.sha256(raw).hexdigest()=='e898ef76287b0112b100edf8969c7622129dd44954a2e5e4b7e285ed79c5f416'
old=pe.get_data(0x4360,7);assert old.hex()=='5157e80d220000'
new=bytes.fromhex('f0094c27003bc9');assert len(new)==len(old)==7
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;X=C.x86
alternative=list(md.disasm(new,0x4360));assert [(i.mnemonic,i.op_str) for i in alternative]==[('lock or','dword ptr [edi], ecx'),('cmp','ecx, ecx')]
post=pe.get_data(0x4367,12);ins=list(md.disasm(post,0x4367))
assert [(i.mnemonic,i.op_str) for i in ins]==[('mov','edx, dword ptr [esi + 0x10]'),('mov','ecx, dword ptr [esi + 0xc]'),
 ('mov','edi, dword ptr [esi + 0x20]'),('lea','eax, [esi + 0xc]')]
BV=lambda x:Z.BitVecVal(x&0xffffffff,32)
def read(m,a):return Z.simplify(Z.Concat(*[Z.Select(m,a+BV(j)) for j in [3,2,1,0]]))
def write(m,a,v):
 for j in range(4):m=Z.Store(m,a+BV(j),Z.Extract(8*j+7,8*j,v))
 return m
def cmpflags(a,b,f):
 v=a-b;parity=Z.Extract(0,0,v)==1
 for bit in range(1,8):parity=Z.Xor(parity,Z.Extract(bit,bit,v)==1)
 conditions={0:Z.ULT(a,b),2:Z.Not(parity),4:((a^b^v)&BV(16))!=0,6:v==0,7:Z.Extract(31,31,v)==1,11:Z.Extract(31,31,(a^b)&(a^v))==1}
 for bit,condition in conditions.items():f=(f&~BV(1<<bit))|Z.If(condition,BV(1<<bit),BV(0))
 return Z.simplify(f)
REGS=['eax','ecx','edx','ebx','esp','ebp','esi','edi']
def successor(r,m):
 r=dict(r)
 for i in ins:
  dst,src=i.operands;assert dst.type==X.X86_OP_REG and src.type==X.X86_OP_MEM
  assert not src.mem.index and not src.mem.segment
  a=r[i.reg_name(src.mem.base)]+BV(src.mem.disp)
  r[i.reg_name(dst.reg)]=read(m,a) if i.mnemonic=='mov' else Z.simplify(a)
 return r
reports=[]
def solve(name,assumptions,diffs,want):
 s=Z.Solver();s.set(timeout=30000);s.add(*assumptions,Z.Or(*diffs));answer=str(s.check());assert answer==want,(name,answer)
 file=N/(name+'.smt2');file.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
 reports.append({'query':file.name,'SHA256':hashlib.sha256(file.read_bytes()).hexdigest(),'result':answer,
  'counterexample':str(s.model()) if answer=='sat' else None})
initial={r:Z.BitVec('input_'+r,32) for r in REGS};M=Z.Array('ordinary_RAM',Z.BitVecSort(32),Z.BitVecSort(8));F=Z.BitVec('input_EFLAGS',32)
target=initial['edi'];mask=initial['ecx'];value=Z.BitVec('value_at_linearization',32)
# A successful original CAS has comparand=value; any number of earlier failed
# attempts are state-preserving atomic observations in ordinary RAM. Mask is the
# immutable argument captured by PUSH ECX. No writer exclusion on target.
at=write(M,target,value);after=write(at,target,value|mask)
original=dict(initial);original.update(eax=value,edx=value|mask,ecx=target)
of=cmpflags(value,value,F)
replacement=dict(initial);rf=cmpflags(mask,mask,F)
ro=successor(original,after);rn=successor(replacement,after)
solve('NIC4360-caller-endpoint',[target==initial['esi']+BV(0x1c)],
 [ro[r]!=rn[r] for r in REGS]+[of!=rf], 'unsat')
# Derive the target update from the actual operation semantics at its atomic
# read/modify/write cut; initial target can be changed arbitrarily by writers.
cas_return=value;cas_mem=Z.If(cas_return==value,write(at,target,value|mask),at)
locked_mem=write(at,target,read(at,target)|mask)
solve('NIC4360-atomic-update-all-values',[],[cas_mem!=locked_mem],'unsat')
solve('NIC4360-live-return-negative',[],[original['eax']!=replacement['eax']],'sat')
changed_mask=Z.BitVec('mutable_mask_on_retry',32)
solve('NIC4360-mutable-operand-negative',[],[(value|mask)!=(value|changed_mask)],'sat')
# Original successful CMP always has ZF1. The restoring CMP is necessary if
# native OR result is nonzero and an observer still needs the original flags.
solve('NIC4360-missing-final-CMP-negative',[],[(value|mask)!=0],'sat')
relocs=[]
for block in pe.DIRECTORY_ENTRY_BASERELOC:
 for e in block.entries:
  if e.type and 0x4360<=e.rva<0x4367:relocs.append({'RVA':hex(e.rva),'type':e.type})
assert not relocs
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source':str(path),'source_SHA256':hashlib.sha256(raw).hexdigest(),
 'RVA':'0x4360','original':old.hex(),'alternative':new.hex(),'bytes_before':7,'bytes_after':7,
 'alternative_asm':[i.mnemonic+' '+i.op_str for i in alternative],
 'actual_successor':[{'RVA':hex(i.address),'bytes':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str} for i in ins],
 'observation_RVA':'0x4373','volatile_returns_overwritten_before_value_use':['EDX at4367','ECX at436A','EAX at4370'],
 'full_GPR_and_modeled_EFLAGS_endpoint_equal':True,'target_writer_exclusion_needed_for_atomic_OR_subcontract':False,
 'linearizability_scope':'fixed private argument mask, ordinary coherent RAM, successful finite CAS execution projected past dead volatile returns; not MMIO or code memory',
 'no_CLI_no_new_NOP_no_trampoline_no_per_operation_CPU_selector':True,'relocations_in_window':relocs,'proofs':reports,
 'remaining':['confirmed reachable caller/entries and all interior/code-read/copy references','private stack scratch liveness and disjointness',
  'actual target allocation, locking, permissions and memory type','exceptions and partial accesses before successor kills',
  'load-time CPU profile selection, native PIT, installed driver use and Windows regressions'],
 'old_NMI_counterexamples_retained_not_globally_dismissed':True,'admitted':False,'binary_or_ISO_modified':False}
(N/'NIC4360-atomic-projection-proof.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'UNSAT':sum(r['result']=='unsat' for r in reports),'SAT_negatives':sum(r['result']=='sat' for r in reports),'bytes':7,'admitted':False}))
