"""Measure full automatically synthesized sequences, never individual sums."""
import beam_superopt as G
from pathlib import Path
import sys,json
sys.path.insert(0,str(G.S.R8/'source'));import lea67_timing as T
cpu=sys.argv[1];T.O=G.S.O/'generated-timing-v2';T.O.mkdir(exist_ok=True);T.PROFILES['am5x86_160']=('am5x86',160000000,4,'486sp3c');rows=json.loads((G.O/'generated-examples.json').read_text())['examples'];T.PAIRS=[];selection=[]
inputs=[0x89abcdef,0,6,0x1234ffff,0x90000,0x1337fffe,0x87650001,1000]
for row in rows:
 valid=[a for a in row['alternatives']if a['proof'].get('equivalence')=='unsat'];assert valid
 a=min(valid,key=lambda a:(sum(G.estimate(bytes.fromhex(x),32,cpu)for x in a['parts']),a['bytes'],a['parts']))
 old=[bytes.fromhex(x)for x in row['original_parts']];new=[bytes.fromhex(x)for x in a['parts']];before=[];after=[]
 if row['fixture']=='signed-binary-multiple-input':before=[bytes(G.L.KS[32].asm('mov edx,6')[0])];after=[bytes(G.L.KS[32].asm('mov eax,ecx')[0])]
 expr=G.S.evaluate(before+old+after,32)['registers'][0];value=G.z3.simplify(G.z3.substitute(expr,*[(G.z3.BitVec(k,32),G.z3.BitVecVal(v,32))for k,v in zip(G.A.REG,inputs)]));assert G.z3.is_bv_value(value)
 assert sum(map(len,before+old+after))<63 and sum(map(len,before+new+after))<63
 T.PAIRS.append((row['fixture'],b''.join(before+old+after).hex(),b''.join(before+new+after).hex(),value.as_long()));selection.append({'fixture':row['fixture'],'local_proof':a['proof'],'original_parts':row['original_parts'],'selected_parts':a['parts'],'selection':'estimated cost for target CPU, then bytes; whole-sequence measurement is final gate','common_wrapper':[x.hex()for x in before+after]})
T.CUSTOM_SCOPE='Automatically synthesized USE32 register-only fixtures, including 16-bit operands. Exact full-input functional proofs are recorded separately. Whole sequences, common wrappers and call/RET/loop measured with PIT, AB/BA. Not actual Windows sites, not physical CPU measurements and not a Windows benchmark.';T.CUSTOM_COSTS={name:{'scope':'Whole-sequence PIT, not sum of instruction costs.'}for name,*_ in T.PAIRS};folder=T.O/cpu;folder.mkdir(exist_ok=True);(folder/'selection.json').write_text(json.dumps(selection,indent=2));T.run(cpu)
