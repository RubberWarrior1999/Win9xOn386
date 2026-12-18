"""Use exact w9c_fill code-page tuple38..41, preserving read-only R1 failure."""
from pathlib import Path
import json,datetime
S=Path(__file__).resolve().parents[1]
p=S/'Me12-entry-PDE-r1-field-index-negative.json';assert not p.exists()
p.write_text(json.dumps(dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 error='R1 guessed code-page PDE at before33/34; actual w9c_fill code stores CR2 tuple34..37 and code-page tuple38..41.',
 failed_before_any_step_or_RAM_write=True,no_Windows_failure=True),indent=2))
source=(S/'source/inspect_recorded_parent_tables.py').read_text().replace('b[33]','b[38]').replace('b[34]','b[39]')
source=source.replace('Me12-entry-PDE-context-diagnostic.json','Me12-entry-PDE-context-diagnostic-r2.json')
exec(compile(source,'read-only-correct-code-page-snapshot-indices','exec'),{'__file__':str(__file__),'__name__':'parent_table_readonly_r2'})
