"""A conditional existing overwrite can absorb SI divergence without an added repair instruction."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
sys.path.insert(0,str(B/'source'))
from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();sg=parse(raw)['segments'][4]
b=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
assert b[0xf46:0xf53].hex()=='b8e7000000c1e01066b866eaab'
assert b[0x3bbb:0x3bc8].hex()=='b8e7000000c1e01066b866eaab'
assert b[0x7f:0x95].hex()=='83f80074748b55e2f7c2000000207406c5b542ffffff'
word,di=Z.BitVecs('loaded_word DI_at_final_fixup',16)
ax=word-di
dx=Z.If(Z.Extract(15,15,ax)==1,Z.BitVecVal(65535,16),Z.BitVecVal(0,16))
ax=(ax&~dx)+di
eax=Z.Concat(Z.BitVecVal(0xe7,16),ax)
s=Z.Solver();s.add(eax==0);assert s.check()==Z.unsat
oldSI,newSI,pointer=Z.BitVecs('old_ESI new_ESI common_loaded_source_pointer',32)
old_after=pointer;new_after=pointer
s=Z.Solver();s.add(old_after!=new_after);assert s.check()==Z.unsat
write('integration-round2/P5-generator-source-entry-SI-kill.json',{'UTC':now(),'source_SHA256':hashlib.sha256(raw).hexdigest(),
 'constructor_finish_PC':['F46h','3BBBh'],'constructor_EAX_nonzero':'UNSAT for all16bit final lookup words and DI; upperEAX=00E7h survives final AX operations',
 'caller_path':'7Fh CMP EAX,0 is nonzero; source-present flag at87h selects existing LDS ESI,[EBP-BEh] at8Fh',
 'normal_ESI_after_common_successful_LDS':'Equal for arbitrary divergent input ESI values; no added repair instruction is needed in this conditional entry path',
 'preconditions':['Actual caller returns to7Fh','Common frame flag bit20000000h is set at87h','The source far pointer is equal and LDS succeeds normally','All preceding constructor paths have not consumed the changedSI; separate liveness audit still has unresolved dispatch/return contexts'],
 'not_proved':['Source-absent entry paths','All indirect switch ranges and caller roots','Frame aliasing/publication/layout preservation','Memory-fault or asynchronous context equivalence','Full Windows admission or unconditional generator-cost savings'],
 'generator_SI_audit':'P5-generator-SI-liveness.json','Windows_integration':False,'catalogue_growth':0})
print('Constructor nonzero return and conditional source-present existing SI overwrite proved; global contracts remain open.')
