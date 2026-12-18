"""Frame-alias arithmetic and exact REP source-flag propagation, including an overlap negative."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
import z3 as Z
sys.path.insert(0,str(B/'source'))
from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes()
sg=parse(raw)['segments'][2];body=raw[sg['file_start']:sg['file_start']+sg['file_body_size']]
assert body[0x2448:0x244b].hex()=='8b441c'
assert body[0x245b:0x2464].hex()=='66b908000000f366a5'
assert body[0x3c50:0x3c5c].hex()=='c576228dbebafe32ffe8ece7'
bp=Z.BitVec('BP',16)
address_results=[]
for frame,field in [(0x146,0x12a),(0xfa,0xde)]:
 s=Z.Solver();s.add((bp-frame+0x1c)!=(bp-field));assert s.check()==Z.unsat
 address_results.append({'frame_offset':hex(-frame),'field_offset':hex(-field),'status':'unsat'})
mem=Z.Array('ordinary_RAM',Z.BitVecSort(32),Z.BitVecSort(8))
source,dest=Z.BitVecs('source_linear destination_linear',32)
updated=mem
for i in range(8):
 values=[Z.Select(updated,source+4*i+j)for j in range(4)]
 for j,value in enumerate(values):updated=Z.Store(updated,dest+4*i+j,value)
# Only the original flag bytes need remain untouched until the eighth DWORD read.
no_prior_alias=[dest+k!=source+j for k in range(28)for j in [28,29]]
original=Z.Concat(Z.Select(mem,source+29),Z.Select(mem,source+28))
copied=Z.Concat(Z.Select(updated,dest+29),Z.Select(updated,dest+28))
s=Z.Solver();s.set(timeout=30000);s.add(*no_prior_alias,copied!=original)
status=s.check();assert status==Z.unsat,str(status)
model_mem=Z.K(Z.BitVecSort(32),Z.BitVecVal(0,8))
model_mem=Z.Store(model_mem,Z.BitVecVal(0x11d,32),Z.BitVecVal(0x20,8))
counter=Z.simplify(Z.substitute(copied,(mem,model_mem),(source,Z.BitVecVal(0x100,32)),(dest,Z.BitVecVal(0x104,32)))).as_long()
assert counter==0
write('integration-round2/P5-header-copy-alias-proof.json',{
 'UTC':now(),'source_SHA256':hashlib.sha256(raw).hexdigest(),
 'actual_copy_PC':'DIB3:2461, F3 66 A5; ECX=8 from245Bh',
 'initial_flag_load_PC':'DIB3:2448 reads word DS:[SI+1Ch] before copy',
 'source_header_frame_binding':'DIB3:3C53 sets DI=BP-146h, calls2448h at3C59h; ES=SS is a separate caller obligation',
 'frame_mod16_proofs':address_results,
 'ordinary_RAM_copy_flag_proof':str(status),
 'sufficient_alias_precondition':'No destination byte0..27 aliases original source flag byte28 or29 before the eighth DWORD read',
 'no_prior_alias_constraints':len(no_prior_alias),
 'overlap_counterexample':{'source':hex(0x100),'destination':hex(0x104),'initial_flags':hex(0x2000),'copied_flags':hex(counter),'DF':0,'memory_initialization':'Zero RAM except byte11Dh=20h'},
 'decision':'Flag fields are initialized through a copied header and are missed by direct BP-write scans. Do not equate copied flags with entry-time flags unless aliasing is excluded or the exact sequential copy is composed.',
 'not_proved':['All actual caller segment-base relationships','Exclusion of external header/frame aliasing on every legal entry','Faults or MMIO; model is fault-free ordinary RAM','All source/destination header initializers and legal2000h flag values','P5 Windows admission'],
 'Windows_integration':False,'catalogue_growth':0})
print('Two modular frame identities and scoped REP flag propagation UNSAT; overlap negative retained.')
