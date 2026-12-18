"""Actual successor prefix closes EAX/arithmetic-flag liveness only.
Not a full initializer, memory, exception, or initialization admission proof.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import pefile,capstone as C,z3 as Z
report=json.loads((N/'Interlocked-init-selector-contract.json').read_text())
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
B=lambda x:Z.BitVecVal(x&0xffffffff,32)
regs=['eax','ecx','edx','ebx','esp','ebp','esi','edi']
ARITH=0x8d5

def subflags(a,b,f):
 v=a-b;p=Z.Extract(0,0,v)==1
 for bit in range(1,8):p=Z.Xor(p,Z.Extract(bit,bit,v)==1)
 cs={0:Z.ULT(a,b),2:Z.Not(p),4:((a^b^v)&B(16))!=0,6:v==0,7:Z.Extract(31,31,v)==1,11:Z.Extract(31,31,(a^b)&(a^v))==1}
 for bit,c in cs.items():f=(f&~B(1<<bit))|Z.If(c,B(1<<bit),B(0))
 return f

def store(m,a,v):
 for j in range(4):m=Z.Store(m,a+B(j),Z.Extract(8*j+7,8*j,v))
 return m

out=[]
for module in report['modules']:
 raw=Path(module['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==module['sha256'];pe=pefile.PE(data=raw)
 calls=[int(x,16) for x in module['raw_direct_call_matches']];assert len(calls)==1
 caller=calls[0];continuation=list(md.disasm(pe.get_data(caller+5,15),caller+5));assert len(continuation)==2
 assert continuation[0].mnemonic=='mov' and continuation[1].mnemonic=='call'
 callee=continuation[1].operands[0].imm
 prefix=list(md.disasm(pe.get_data(callee,14),callee))
 # Decode exactly through SUB; bytes after it are not part of this proof.
 prefix=prefix[:4]
 assert [(i.mnemonic,i.op_str) for i in prefix]==[('push','ebp'),('mov','eax, 4'),('mov','ebp, esp'),('sub','esp, 0xa8')]
 section=next(s for s in pe.sections if s.VirtualAddress<=caller<s.VirtualAddress+max(s.Misc_VirtualSize,s.SizeOfRawData))
 r={k:Z.BitVec(module['system']+'_'+k,32) for k in regs};f=Z.BitVec(module['system']+'_flags',32)
 a=dict(r);b=dict(r);b['eax']=Z.BitVec(module['system']+'_other_eax',32)
 fb=(f&~B(ARITH))|(Z.BitVec(module['system']+'_other_arith',32)&B(ARITH))
 def apply(r,f):
  r=dict(r);r['esp']=r['esp']-B(4);r['eax']=B(4);r['ebp']=r['esp'];old=r['esp'];r['esp']=old-B(0xa8)
  return r,subflags(old,B(0xa8),f)
 ra,fa=apply(a,f);rb,fb2=apply(b,fb)
 s=Z.Solver();s.add(Z.Or(*[ra[k]!=rb[k] for k in regs],fa!=fb2));answer=str(s.check());assert answer=='unsat'
 q=N/('init-successor-'+module['system']+'.smt2');q.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
 # S is caller ESP before calling initializer. The probe's lower differing
 # word S-12 survives the later CALL (S-4) and PUSH EBP (S-8).
 stack=Z.BitVec(module['system']+'_caller_SP',32);m=Z.Array(module['system']+'_stack',Z.BitVecSort(32),Z.BitVecSort(8));probe=Z.BitVec(module['system']+'_probe_residue',32)
 original=store(store(m,stack-B(4),B(callee)),stack-B(8),r['ebp'])
 modified=store(store(store(m,stack-B(12),probe),stack-B(4),B(callee)),stack-B(8),r['ebp'])
 t=Z.Solver();t.add(Z.UGE(stack,B(0x1000)),original!=modified);negative=str(t.check());assert negative=='sat'
 nq=N/('init-stack-residue-'+module['system']+'-negative.smt2');nq.write_text(t.to_smt2(),encoding='utf-8',newline='\n')
 out.append({'system':module['system'],'source':module['source'],'source_SHA256':module['sha256'],'caller_RVA':hex(caller),
 'caller_already_in_original_report':True,'caller_section':section.Name.rstrip(b'\0').decode(),'section_characteristics':hex(section.Characteristics),
 'has_CODE':bool(section.Characteristics&0x20),'has_MEM_EXECUTE':bool(section.Characteristics&0x20000000),'successor_RVA':hex(callee),
 'prefix':[{'RVA':hex(i.address),'hex':i.bytes.hex(),'asm':i.mnemonic+' '+i.op_str} for i in prefix],
 'GPR_and_FLAGS_projection':{'query':q.name,'SHA256':hashlib.sha256(q.read_bytes()).hexdigest(),'result':answer},
 'stack_residue_negative':{'query':nq.name,'SHA256':hashlib.sha256(nq.read_bytes()).hexdigest(),'result':negative,'counterexample':str(t.model())},
 'surviving_word_relative_to_successor_EBP':-4})
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':out,
 'proof_boundary':'Normal prefix after successful unchanged stage-store, CALL, PUSH EBP, and stack allocation; no instruction/data fault or asynchronous observer modeled.',
 'precondition':'Initializer changes only EAX, six arithmetic FLAGS, intended dispatch pointers, and documented private-stack residue; all other architectural state equal.',
 'new_closure':'Incoming EAX and arithmetic FLAGS dead at recorded normal caller before use.',
 'not_new_discovery':'All three calls were recorded by the original 06:13 audit. A later ad-hoc MEM_EXECUTE-only scan missed _INIT; that was a limitation of that ad-hoc scan, not evidence invalidating the original audit.',
 'remaining':['All reachable direct/indirect entries and code readers','Scratch word EBP-4 output initialization and failure paths','Stack alignment/residency, AC/AM and exception recovery','Native CPU probes, active pointer choices, timing and Windows regression'],
 'binary_or_ISO_changed':False,'integration_approved':False}
(N/'Interlocked-init-successor-liveness.json').write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps({'modules':len(out),'projection_UNSAT':3,'stack_negatives_SAT':3,'integration_approved':False}))
