"""Conditional summary of actual helper3C24: output value may vary, no retention.
R4's adversarial retained-pointer countermodel remains separately preserved.
"""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
w=(N/'source/prove_registry_output_dominance_r4.py').read_text();prefix=w[:w.index("exec(compile(s,'registry-output-escaped-status-r4'")]
ns={'__file__':str(__file__),'__name__':'prepare_r4_only'};exec(compile(prefix,'prepare-zero-domain-with-escape','exec'),ns);s=ns['s']
changes={
"  s=Z.If(bit(state,11),unknown(s,8),s)":"  s=Z.If(bit(state,11),unknown(s,8),s)\n  if a==0x4191:s=setbit(s,11,Z.BoolVal(False)) # Explicit conditional helper3C24 nonretention summary",
"'VMM-RegOpenKey-output-dominance-r4.smt2'":"'VMM-RegOpenKey-output-dominance-r5.smt2'",
"'VMM-RegOpenKey-output-dominance-r4.json'":"'VMM-RegOpenKey-output-dominance-r5.json'",
"'C callees preserve nonvolatile registers; after LEA of private status its value is unconstrained across calls'":"'C callees preserve nonvolatile registers; helper3C24 may write arbitrary status but does not retain its output pointer after return; disjoint inputs and ordinary private stack required'",
"'LEA of status marks it escaped; subsequent callees may mutate it arbitrarily'":"'LEA of status marks it escaped; call4191 receives an explicit helper3C24 nonretention summary; R4 without this summary remains SAT'"
}
for a,b in changes.items():assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
exec(compile(s,'registry-output-with-conditional-helper-nonretention-r5','exec'),{'__file__':str(__file__),'__name__':'registry_dominance_r5'})
