"""Remove erroneous preparatory substring assertion; keep R7 preflight failure."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/prove_registry_output_dominance_r7.py').read_text();assert s.count('assert needle not in s')==1;s=s.replace('assert needle not in s','')
s=s.replace('output-dominance-r7.smt2','output-dominance-r8.smt2').replace('output-dominance-r7.json','output-dominance-r8.json')
exec(compile(s,'public-RegOpenKey-specialization-correct-preflight','exec'),{'__file__':str(__file__),'__name__':'registry_r8'})
