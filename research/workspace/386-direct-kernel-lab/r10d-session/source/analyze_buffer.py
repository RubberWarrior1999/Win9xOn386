"""Extend the finite buffer audit, requiring same base and CR3 for reset witnesses."""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');C=P/'r10c-generated-code-contracts';O=P/'r10d-session'
tag=sys.argv[1];assert tag in ['fe-A2','fe-A3','me-A3']
s=(C/'source/analyze_contract_trial.py').read_text().replace("O=P/'r10c-generated-code-contracts';case=O/'windows/original-am386'","O=P/'r10d-session';case=O/'windows'/"+repr(tag))
s=s.replace("result['completed_phases']==8","result['completed_phases']==12")
s=s.replace("(case/'matrix-report.bin')","(case/'matrix-result.bin')")
s=s.replace("s['completed'] and s['write_start']<=lo", "s['completed'] and s['before'][16]==c['context'][13] and s['before'][11]==c['context'][11] and s['write_start']<=lo")
s=s.replace("(O/'runtime-buffer-contract-analysis.json')","(case/'runtime-buffer-contract-analysis.json')")
exec(compile(s,'extended-buffer-analysis-with-alias-guard','exec'),{'__name__':'__main__','__file__':__file__})
