"""Keep Me9/Me4 observers intact; make the API hook reachable in Me mode."""
from pathlib import Path
import sys,json,subprocess,re
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
from resources import require,sample
I=E/'integration-round1';root=E/'integration-round2/emulator-app-bind';assert not(root/'build.json').exists();root.mkdir(exist_ok=True)
prior=read('integration-round1/emulator-me-bind/build.json')
for row in prior['link_inputs']:assert sha(row['path'])==row['sha256'],'Baseline CPU/link input changed: '+row['path']
s=(I/'emulator-me-bind/automation.c').read_text();needle='if(ml_mode){w9g_pre(off,pref);';assert s.count(needle)==1;s=s.replace(needle,'if(ml_mode){ea_pre(off,pref);w9g_pre(off,pref);',1)
src=root/'automation.c';src.write_text(s,encoding='utf-8')
recipe=(I/'source/build_observer.py').read_text();recipe=recipe[recipe.index('meta=json.loads'):];recipe=recipe.replace("'integration-round1/emulator/build.json'","'integration-round2/emulator-app-bind/build.json'").replace("'bounded_window_records':1024,'bounded_function_records':1024,'bounded_fault_records':32,","'Me_mode_API_hook_reachable':True,").replace("'historical_collectors_bypassed_when_w9a_enabled':True","'API_reachable_in_Me_fastpath':True")
require('private-Me-API-observer-fix',130_000_000);exec(compile(recipe,'same-pinned-one-TU-builder','exec'))
write('integration-round2/API-observer-defect.json',{'UTC':now(),'historical_source':str(I/'emulator-me-bind/automation.c'),'historical_sha256':sha(I/'emulator-me-bind/automation.c'),'defect':'ml_mode fast path returned before ea_pre, so eapi enabled metadata alone did not prove active call tracing.','old_zero_API_records_not_negative_evidence':True,'fix':'Call the existing read-only ea_pre inside ml_mode fast path; no CPU or guest patch','new_executable':str(root/'app/86Box-win9x-profiler.exe'),'new_sha256':sha(root/'app/86Box-win9x-profiler.exe'),'requires_native_positive_control':True,'Me4_game_not_launched_evidence':'Native report40: extraction failed/path not found,0files; noCreateProcess report90. Independent of the invalid API zero.'})
print('Built corrected Me+API observer; native positive control still required.',flush=True)
