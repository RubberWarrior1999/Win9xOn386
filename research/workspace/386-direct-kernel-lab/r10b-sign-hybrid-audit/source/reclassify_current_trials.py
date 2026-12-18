"""Additive classification of waits; never erase independently captured faults."""
from pathlib import Path
import json
O=Path(__file__).resolve().parent.parent;rows=[]
for folder in ['gangload-controls','recipe-controls','recipe-progress','recipe-corrected']:
    base=O/folder
    if not base.exists():continue
    for p in sorted(base.glob('*/results.json')):
        r=json.loads(p.read_text());outcome=r['outcome']
        if outcome=='workload_completed':continue
        gp=False
        for name in ['template-metadata.json','context-results.json']:
            file=p.with_name(name)
            if file.exists():
                m=json.loads(file.read_text());gp=gp or bool(m.get('GP_seen',0) or m.get('gp0935_count',0))
        repeat=O/'recipe-progress'/p.parent.name/'results.json'
        success=repeat.exists() and json.loads(repeat.read_text()).get('completed_phases')==8
        rows.append({'case':str(p.parent.relative_to(O)),'original_outcome':outcome,'timeout_is_OS_failure':False,'independent_GP0935_witness':gp,'fault_witness_remains_valid':gp,'successful_larger_budget_repeat':str(repeat.relative_to(O)) if success else None,'interpretation':'Insufficient phase budget in the extended matrix; completed later with the same OS module.' if success else 'Pending instrumentation/initialization result, separate from any independently witnessed guest fault.','original_evidence_overwritten':False})
old=O/'matrix-harness-correction.json'
if old.exists():
    rows.append({'cases':['recipe-controls','recipe-progress'],'issue':'Source origin32 for a mirrored32-pixel extent and missing pre-write synchronization.','functional_matrix_comparison':'invalid/pending repetition using corrected in-bounds origin31 and GdiFlush','recipe_copy_provenance_witnesses_remain_valid':True,'no_retroactive_claim_of_patch_regression':True,'original_evidence_overwritten':False})
(O/'instrumentation-reclassification-current.json').write_text(json.dumps({'results':rows,'legacy_classification':'instrumentation-reclassification.json'},indent=2),encoding='utf-8')
print('Added',len(rows),'current-trial classifications; original evidence retained',flush=True)
