"""Machine regressions for every newly modelled instruction family."""
import full_ssa as S
from pathlib import Path
import random,json,sys
z3=S.z3;sys.path.insert(0,r'C:\Users\user\Downloads\xp486-cpuid\tools\python');import unicorn
from unicorn.x86_const import *
K=S.L.KS[32];REGS=[UC_X86_REG_EAX,UC_X86_REG_ECX,UC_X86_REG_EDX,UC_X86_REG_EBX,UC_X86_REG_ESP,UC_X86_REG_EBP,UC_X86_REG_ESI,UC_X86_REG_EDI]
def asm(s):return bytes(K.asm(s)[0])
def main():
 cases=['mul bl','imul bl','mul bx','imul bx','mul ebx','imul ebx','imul ax,bx,-7','imul eax,ebx,9','movzx eax,bh','movsx ax,bl','add ah,bl','sub al,bh','shl al,1','shr ax,3','sar eax,cl','shld ax,bx,4','shld eax,ebx,cl','shrd ax,bx,17','shrd eax,ebx,4','rol al,1','ror ax,8','rol ax,16','ror eax,cl','and ax,0xff','or ah,0x80','xor eax,ebx','not ah','neg ax']
 rng=random.Random(0x38648664);uc=unicorn.Uc(unicorn.UC_ARCH_X86,unicorn.UC_MODE_32);uc.mem_map(0x1000,0x1000);rows=[];checked=skipped=0
 for text in cases:
  raw=asm(text);model=S.evaluate([raw],32);nchecked=nskipped=0
  for n in range(64):
   values=[rng.getrandbits(32)for _ in REGS]
   if n<4:values=[0 if n==0 else 0xffffffff if n==1 else 0x80000000 if n==2 else 0x7fffffff for _ in REGS]
   flags=2|(rng.getrandbits(12)&0xcd5);subs=[(z3.BitVec(k,32),z3.BitVecVal(v,32))for k,v in zip(S.A.REG,values)]+[(z3.Bool('initial_'+k),z3.BoolVal(bool(flags&(1<<S.BITS[k]))))for k in S.FLAGS]
   uc.mem_write(0x1100,raw)
   for r,v in zip(REGS,values):uc.reg_write(r,v)
   uc.reg_write(UC_X86_REG_EFLAGS,flags);uc.emu_start(0x1100,0x1100+len(raw),count=1);actual=[uc.reg_read(r)for r in REGS];af=uc.reg_read(UC_X86_REG_EFLAGS)
   for j,expr in enumerate(model['registers']):
    value=z3.simplify(z3.substitute(expr,*subs))
    if z3.is_bv_value(value):assert value.as_long()==actual[j],(text,n,S.A.REG[j],hex(value.as_long()),hex(actual[j]));nchecked+=1
    else:
     for bit in range(32):
      v=z3.simplify(z3.Extract(bit,bit,value))
      if z3.is_bv_value(v):assert v.as_long()==((actual[j]>>bit)&1),(text,n,j,bit);nchecked+=1
      else:nskipped+=1
   for k,expr in model['flags'].items():
    value=z3.simplify(z3.substitute(expr,*subs))
    if z3.is_true(value)or z3.is_false(value):assert z3.is_true(value)==bool(af&(1<<S.BITS[k])),(text,n,k,flags,af,value);nchecked+=1
    else:nskipped+=1
  rows.append({'instruction':text,'bytes':raw.hex(),'states':64,'defined_comparisons':nchecked,'undefined_bits_flags_not_asserted':nskipped});checked+=nchecked;skipped+=nskipped
 # A low-half-only rewrite must fail on the full EDX:EAX product.
 old=[asm('mov ecx,2'),asm('mul ecx')];bad=[asm('mov ecx,2'),asm('shl eax,1'),asm('xor edx,edx')];negative=S.compare(old,bad,32,live_flags=['CF','OF']);assert negative['equivalence']=='sat'
 old_one=[asm('mov ecx,1'),asm('mul ecx')];new_one=[asm('mov ecx,1'),asm('xor edx,edx')];positive=S.compare(old_one,new_one,32,live_flags=['CF','OF']);assert positive['equivalence']=='unsat'
 # Double shifts reconstruct both halves of a 64-bit value.
 shift=S.evaluate([asm('shld edx,eax,1'),asm('shl eax,1')],32);initial=z3.Concat(z3.BitVec('edx',32),z3.BitVec('eax',32));result=z3.Concat(shift['registers'][2],shift['registers'][0]);q=z3.Solver();q.add(result!=(initial<<1));assert q.check()==z3.unsat
 report={'instruction_cases':rows,'defined_state_comparisons':checked,'undefined_bits_flags_not_asserted':skipped,'states_per_case':64,'full64_positive':positive,'full64_counterexample_regression':negative,'SHLD_SHL_full64_identity':'unsat','failures':[],'scope':'Independent Unicorn data/defined-flag comparisons plus SMT. Undefined 386 effects remain uncertified; they are not silently equated. Positive MUL-by-one requires only CF/OF live under the explicit unit-test contract, not a Windows liveness certificate.'};(S.O/'full-SSA-tests.json').write_text(json.dumps(report,indent=2));print('SSA machine tests passed',len(rows)*64,'states;',checked,'defined comparisons',flush=True)
if __name__=='__main__':main()
