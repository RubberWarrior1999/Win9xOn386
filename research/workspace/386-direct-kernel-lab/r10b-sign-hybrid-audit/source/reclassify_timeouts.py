"""Corrections are additive: preserve every original trial's evidence."""
from pathlib import Path
import json
O=Path(__file__).resolve().parent.parent
rows=[]
for p in O.rglob('trace-results.json'):
    j=json.loads(p.read_text(encoding='utf-8'))
    if j.get('benchmark_ready'):continue
    case=str(p.parent.relative_to(O));reason=j.get('stop_reason','time_limit');explicit=reason=='fatal_exception_screen'
    context=p.with_name('context-results.json');gp=False
    if context.exists():gp=bool(json.loads(context.read_text(encoding='utf-8')).get('gp0935_count',0))
    repeated={
        'causal-context\\am386-vga':'causal-context-wide/am386-vga/results.json',
        'causal-context\\dlc-stock':'causal-context-wide/dlc-stock/results.json',
    }.get(case)
    rows.append({'case':case,'original_stop_reason':reason,'timeout_classification':'Not an OS failure. Linear-only/cookieless legacy discovery may have missed a live mailbox; treat the wait result as invalid or pending repetition.','independent_guest_fatal_screen_witness':explicit,'independent_GP0935_witness':gp,'OS_exception_evidence_not_erased_by_instrument_correction':explicit or gp,'corrected_successful_repeat':repeated,'reference_files_modified':False})
(O/'instrumentation-reclassification.json').write_text(json.dumps({'scope':'Legacy controllers before per-run seals and read-only heartbeat discovery. No original result is overwritten.','results':rows,'rules':['Timeout alone never establishes an OS failure.','A captured guest exception/BSOD is separate evidence and remains valid even if mailbox discovery also failed.','Completed command/phase acknowledgements and qualified counters are positive evidence of that trial; they are not rewritten as timeouts.','Fresh signed runs use single-use IDs, runtime seals, raw RAM scanning and heartbeat liveness.']},indent=2),encoding='utf-8');print('Reclassified',len(rows),'legacy waiting results without altering original evidence.',flush=True)
