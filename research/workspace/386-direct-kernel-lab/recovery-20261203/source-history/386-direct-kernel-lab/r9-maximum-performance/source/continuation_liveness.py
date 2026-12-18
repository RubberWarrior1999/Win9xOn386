"""Conservative overwrite-before-use in one straight-line continuation."""
import full_ssa as S
C=S.C;A=S.A;Q=S.Q
def mask(name):
 parent,w,shift=Q.aliases[name];return A.REG[parent],((1<<w)-1)<<shift
def live(continuation,mode):
 read={k:0 for k in A.REG};dead={k:0 for k in A.REG};readflags=set();deadflags=set();witness=[];barrier='bounded continuation ended'
 for at,raw in continuation:
  i=next(A.MDS[mode].disasm(raw,at),None)
  if i is None or i.mnemonic not in S.SUPPORTED:barrier='control/unsupported instruction';break
  if any(o.type==C.X86_OP_MEM for o in i.operands)and i.mnemonic!='lea':barrier='potential operand memory fault or side effect';break
  if any(o.type==C.X86_OP_REG and i.reg_name(o.reg)not in Q.aliases for o in i.operands):barrier='segment/control/other architectural state';break
  m=i.mnemonic;ops=i.operands;self_sub=m=='sub'and len(ops)==2 and ops[0].type==ops[1].type==C.X86_OP_REG and ops[0].reg==ops[1].reg
  for r in i.regs_access()[0]:
   name=i.reg_name(r)
   if name in Q.aliases and not(self_sub and r==ops[0].reg):p,bits=mask(name);read[p]|=bits&~dead[p]
  for r in i.regs_access()[1]:
   name=i.reg_name(r)
   if name in Q.aliases:p,bits=mask(name);dead[p]|=bits&~read[p]
  defined=set()
  if m in['add','sub','cmp','neg']:defined=set(S.FLAGS)
  elif m in['inc','dec']:defined=set(S.FLAGS)-{'CF'}
  elif m in['and','or','xor','test']:defined=set(S.FLAGS)-{'AF'}
  elif m in['mul','imul']:defined={'CF','OF'}
  elif m in['shl','sal','shr','sar','rol','ror','shld','shrd']:
   count=ops[-1];w=ops[0].size*8
   if count.type==C.X86_OP_IMM:
    n=count.imm&31
    if 0<n<w:
     defined={'CF'}if m in['rol','ror']else{'CF','SF','ZF','PF'}
     if n==1 and m not in['shld','shrd']:defined.add('OF')
  for f in S.FLAGS:
   testbit=getattr(C,'X86_EFLAGS_TEST_'+f,0)
   if i.eflags&testbit and f not in deadflags:readflags.add(f)
  deadflags|=defined-readflags
  witness.append({'at':at,'bytes':raw.hex(),'instruction':m+' '+i.op_str,'dead_register_bits_so_far':{k:hex(v)for k,v in dead.items()if v},'defined_flag_overwrites_so_far':sorted(deadflags)})
 dead['esp']=0 # Interrupt/exception and call-frame stack integrity is mandatory.
 return {'register_masks':{k:(~dead[k])&0xffffffff for k in A.REG},'flags':[f for f in S.FLAGS if f not in deadflags],'witness':witness,'barrier':barrier,'exception_precondition':'Instruction-fetch residency or separately proved handler recovery up to these overwrites; not certified by this dataflow pass.','all_indirect_entries_closed':False}
