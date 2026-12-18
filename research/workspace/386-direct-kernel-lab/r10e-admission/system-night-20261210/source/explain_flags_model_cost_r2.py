"""Keep failed all-clones assumption; distinguish interpreters from no-charge clones."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/explain_flags_model_cost.py').read_text()
s=s.replace("assert len(charges)==1,(name,hex(address),charges)",
 "assert len(charges) in (0,1),(name,hex(address),charges)\n assert (len(body)<100)==(len(charges)==0), 'unexpected clone classification'")
s=s.replace("'cycle_charges':charges,", "'cycle_charges':charges,'classification':('CPU-cycle-charging interpreter clone' if charges else 'short no-cycle-charge clone; not used to infer interpreter timing'),")
s=s.replace("'all_linked_LAHF_SAHF_interpreter_copies':rows", "'all_six_named_clones_four_cycle_charging_two_short':rows")
s=s.replace("The pinned binary charges3 for LAHF and3 for SAHF on its non-overlapped CPU-budget path.",
 "All four cycle-charging interpreter clones in the pinned binary charge3 for LAHF/SAHF. Two additional short named clones do not contain a CPU-budget subtraction and are explicitly excluded from this inference.")
s=s.replace("'linked_interpreter_functions':len(rows)", "'named_clones':len(rows),'cycle_charging_clones':sum(bool(r['cycle_charges']) for r in rows)")
s=s.replace("FLAGS-model-cost-explanation.json", "FLAGS-model-cost-explanation-r2.json")
exec(compile(s,'preserved-cost-inspection-with-clone-classification','exec'),{'__file__':str(__file__),'__name__':'cost_r2'})
