"""Specialize the existing proof to actual public RegOpenKey flags=0.
Verify the local flag store dominates its later test before using that invariant.
"""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
w=(N/'source/prove_registry_output_dominance_r5.py').read_text();prefix=w[:w.index("exec(compile(s,'registry-output-with-conditional-helper-nonretention-r5'")]
ns={'__file__':str(__file__),'__name__':'prepare_r5_only'};exec(compile(prefix,'prepare-public-registry-case','exec'),ns);s=ns['s']
needle='assert ins[0x4273].bytes.hex()' # exact existing text has semicolon preceding assertion
assert needle not in s
needle="assert ins[0x4273].bytes.hex()=='8938'";assert s.count(needle)==1
extra="""
# No normal predecessor to the tested flag local bypasses its sole store.
pre={a:set() for a in ins}
for a,i in ins.items():
 if i.mnemonic=='ret':continue
 if i.group(C.CS_GRP_JUMP):
  pre[i.operands[0].imm].add(a)
  if i.mnemonic=='jmp':continue
 if a+i.size in pre:pre[a+i.size].add(a)
reach={start};change=True
while change:
 change=False
 for a,parents in pre.items():
  if a not in reach and parents&reach:reach.add(a);change=True
dom={a:({start} if a==start else set(reach)) for a in reach};change=True
while change:
 change=False
 for a in reach-{start}:
  parents=pre[a]&reach;value={a}|set.intersection(*(dom[x] for x in parents))
  if value!=dom[a]:dom[a]=value;change=True
assert 0x3cb0 in dom[0x3ebd] and pre[0x3cad]=={0x3caa}
assert ins[0x3caa].op_str=='eax, dword ptr [ebp + 0x14]' and ins[0x3cad].op_str=='eax, 1'
assert ins[0x3cb0].op_str=='dword ptr [ebp - 0x38], eax'
assert not [i for i in decoded for op in i.operands if op.type==X.X86_OP_MEM and op.mem.base==X.X86_REG_EBP and op.mem.disp==0x14 and op.access&C.CS_AC_WRITE]
assert [i.address for i in decoded for op in i.operands if op.type==X.X86_OP_MEM and op.mem.base==X.X86_REG_EBP and op.mem.disp==-0x38 and op.access&C.CS_AC_WRITE]==[0x3cb0]
"""
s=s.replace(needle,needle+extra)
needle=" if a==0x4273:s=setbit(s,10,Z.BoolVal(True))";assert s.count(needle)==1
s=s.replace(needle," if a==0x3cad:s=setbit(setbit(s,0,Z.BoolVal(True)),9,Z.BoolVal(True)) # actual public flag0 AND1\n if a==0x3ebd:s=setbit(s,9,Z.BoolVal(True)) # sole dominating store to local-38 was zero\n"+needle)
s=s.replace('output-dominance-r5.smt2','output-dominance-r7.smt2').replace('output-dominance-r5.json','output-dominance-r7.json')
s=s.replace("'Normal successful instruction fetch/data access; no asynchronous observer or exception modeled'","'Actual public RegOpenKey wrapper supplies fourth internal argument0; verified sole local store and dominance; no aliasing writes from callees','Normal successful instruction fetch/data access; no asynchronous observer or exception modeled'")
exec(compile(s,'registry-output-public-flags-zero-r7','exec'),{'__file__':str(__file__),'__name__':'registry_output_r7'})
