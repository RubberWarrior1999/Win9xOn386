"""Scoped P3 proof: state at the second data-access boundary, not Windows handler admission."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'));import z3 as Z
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import capstone as C
old=bytes.fromhex('26890783c704c1eb030facd805c1eb080facd8058b1e83c604')
new=bytes.fromhex('abc1eb030facd805c1eb080facd8058b1e83c604')
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);a=list(md.disasm(old,0x972));b=list(md.disasm(new,0x972))
assert len(b)==len(a)-1 and a[0].mnemonic=='mov' and b[0].mnemonic=='stosd'
oldread=next(i for i in a if i.mnemonic=='mov' and i.op_str=='ebx, dword ptr [esi]')
newread=next(i for i in b if i.mnemonic=='mov' and i.op_str=='ebx, dword ptr [esi]')
g={n:Z.BitVec(n,32) for n in ['eax','ebx','ecx','edx','esi','edi','ebp','esp']}
es,ds,flags=Z.BitVecs('ES_base DS_base EFLAGS',32)
mem=Z.Array('memory_before',Z.BitVecSort(32),Z.BitVecSort(8))
def parity(x):
 v=Z.Extract(7,0,x);p=Z.BitVecVal(0,1)
 for k in range(8):p=p^Z.Extract(k,k,v)
 return Z.If(p==0,Z.BitVecVal(4,32),Z.BitVecVal(0,32))
def evaluate(stos):
 r=dict(g);address=es+r['edi'];m=mem
 for k in range(4):m=Z.Store(m,address+k,Z.Extract(k*8+7,k*8,r['eax']))
 r['edi']=r['edi']+Z.If((flags&0x400)!=0,Z.BitVecVal(-4,32),Z.BitVecVal(4,32)) if stos else r['edi']+4
 r['ebx']=Z.LShR(r['ebx'],3)
 r['eax']=Z.LShR(r['eax'],5)|(r['ebx']<<27)
 r['ebx']=Z.LShR(r['ebx'],8)
 previous=r['eax'];r['eax']=Z.LShR(previous,5)|(r['ebx']<<27)
 # SHRD count=5 defines CF/SF/ZF/PF; AF and OF are undefined.
 f=(flags&~Z.BitVecVal(0x8d5,32))|Z.ZeroExt(31,Z.Extract(4,4,previous))|parity(r['eax'])|Z.If(r['eax']==0,Z.BitVecVal(0x40,32),Z.BitVecVal(0,32))|(Z.LShR(r['eax'],24)&0x80)
 return r,m,f,ds+r['esi']
ra,ma,fa,pa=evaluate(False);rb,mb,fb,pb=evaluate(True)
conditions=[ra[n]!=rb[n] for n in g]+[ma!=mb,((fa^fb)&~Z.BitVecVal(0x810,32))!=0,pa!=pb]
s=Z.Solver();s.set(timeout=30000);s.add((flags&0x400)==0,Z.Or(*conditions));result=s.check();assert result==Z.unsat
# Keep the known DF=1 counterexample as an explicit negative, not a discarded test.
negative=Z.Solver();negative.add((flags&0x400)!=0,ra['edi']!=rb['edi']);assert negative.check()==Z.sat
write('integration-round2/P3-second-data-read-boundary-proof.json',{'UTC':now(),'old_bytes':old.hex(),'new_bytes':new.hex(),'old_instructions':[(i.address,i.bytes.hex(),i.mnemonic,i.op_str)for i in a],'new_instructions':[(i.address,i.bytes.hex(),i.mnemonic,i.op_str)for i in b],'mode':32,'preconditions':['DF=0','ordinary byte-addressable RAM model; no MMIO or banked-memory claim','same committed first ES dword store and same memory mapping'],'proof_result':str(result),'all_8_full_GPR_equal':True,'defined_EFLAGS_mask':hex(0xfffff7ef),'undefined_flags_excluded':['AF','OF'],'memory_array_equal':True,'second_read_address_width_order_equal':True,'arbitrary_segment_bases_and_data_aliasing':True,'old_second_read_PC':oldread.address,'new_second_read_PC':newread.address,'DF1_counterexample_preserved':str(negative.model()),'does_not_close':['Windows fault-handler applicability to shifted PC','code fetch and code observers','indirect entries and publication/lifetime','MMIO/banked-memory access equivalence'],'Windows_admission':False,'ISO_modified':False})
print('P3 second-read boundary: UNSAT difference under DF=0; actual Windows recovery and other obligations remain open.')
