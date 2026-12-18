from lab import *
rows=json.loads((O/'timing-input.json').read_text())['distinct_sequences']
for row in rows:
    row['original_bytes']=len(''.join(row['original_parts']))//2
    row['alternative_bytes']=len(''.join(row['alternative_parts']))//2
    row['gross_bytes_recovered']=row['original_bytes']-row['alternative_bytes']
    row['certified_reusable_bytes']=0
    row['measurements']={}
    for cpu in ['386','dx2','dx4','am5x86','am5x86_160']:
        j=json.loads((O/'USE16-timing'/cpu/'results.json').read_text())
        t=next(t for t in j['tests'] if t['name']==row['id'])
        row['measurements'][cpu]={'old_PIT_median':t['old_median'],'new_PIT_median':t['new_median'],'approx_86Box_interpreter_cycles_saved':t['approx_interpreter_cycles_saved_per_call'],'samples_per_variant':j['samples_per_variant'],'iterations':j['iterations_per_sample']}
    row['Performance_Pareto_frontier']=True
    row['production_integration_approved']=False
    row['formal_scope']='Complete GPR parents and final arithmetic flags; instruction stepping is allowed to differ in Performance.'
save('Pareto-DIBENG-09C3.json',{'site':'DIBENG.DLL NE segment 1:09C3','alternatives':rows,'strict_original_retained':True,'original_raw_hex':'f7d86bc00603f0','original_ISOs_unchanged':True,'integration_gate':'The compact sequence relocates ADD SI,AX to09C6 and ends at09C8. The original ADD at09C8 remains unless the block is safely relaid out. Writing only five bytes would execute ADD twice. Indirect-entry, fixup, exception and whole-block continuation gates remain open. Neither two saved bytes nor the longer fast body is certified deployable space.'})
save('hybrid-timing/INVALID-MEASUREMENTS.json',{'status':'excluded','reason':'Inherited harness used EDI as loop counter although some measured bodies modify DI. It did not reset ECX/EDX for bodies that observe them. All 30 hybrid-timing results are excluded conservatively.','replacement':'hybrid-timing-r2: private RAM loop counter, all seven non-stack GPRs and input flags reset per iteration','mandatory_compact_and_ADD_LEA_USE16_timing_affected':False})
print('Both nondominated Performance alternatives retained; old hybrid timing excluded.')
