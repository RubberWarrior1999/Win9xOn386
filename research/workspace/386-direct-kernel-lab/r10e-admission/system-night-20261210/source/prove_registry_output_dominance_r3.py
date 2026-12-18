"""Preserve Datalog resource failure; sparse engine and bounded solver memory."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
w=(N/'source/prove_registry_output_dominance_r2.py').read_text()
prefix=w[:w.index("exec(compile(s,'registry-output-zero-domain-overapproximation-r2'")]
ns={'__file__':str(__file__),'__name__':'prepare_zero_domain_only'};exec(compile(prefix,'prepare-qualified-abstract-transfer-rules','exec'),ns)
s=ns['s']
changes={
"fp=Z.Fixedpoint();fp.set(engine='datalog',timeout=180000)":"Z.set_param('memory_max_size',512)\nassert Z.get_param('memory_max_size')=='512'\nfp=Z.Fixedpoint();fp.set(engine='spacer',timeout=120000)",
"'VMM-RegOpenKey-output-dominance.smt2'":"'VMM-RegOpenKey-output-dominance-r3.smt2'",
"'VMM-RegOpenKey-output-dominance.json'":"'VMM-RegOpenKey-output-dominance-r3.json'",
"answer=str(fp.query(bad()));elapsed=time.monotonic()-t":"\ntry:answer=str(fp.query(bad()))\nexcept Z.Z3Exception as ex:answer='unknown: '+str(ex)\nelapsed=time.monotonic()-t",
"if answer!='unsat':out['answer_excerpt']=str(fp.get_answer())[:8000]":"out['solver_limits']={'memory_MB':512,'timeout_ms':120000,'engine':'spacer'}\nif answer=='sat':out['answer_excerpt']=str(fp.get_answer())[:8000]"
}
for a,b in changes.items():assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
exec(compile(s,'registry-output-sparse-bounded-proof-r3','exec'),{'__file__':str(__file__),'__name__':'registry_dominance_r3'})
