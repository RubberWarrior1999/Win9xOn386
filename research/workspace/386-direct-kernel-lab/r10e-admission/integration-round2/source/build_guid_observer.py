"""Capture actual QueryInterface IID bytes and API event order in Me fastpath."""
from pathlib import Path
import sys, json, subprocess, re
E = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(E/'source'))
from common import *
from resources import require, sample
I = E/'integration-round1'
root = E/'integration-round2/emulator-guid-bind'
assert not root.exists()
require('private-actual-QI-IID-observer', 140_000_000)
root.mkdir()
prior = read('integration-round2/emulator-app-bind/build.json')
source = E/'integration-round2/emulator-app-bind/automation.c'
assert sha(source) == prior['automation_source_sha256'] if 'automation_source_sha256' in prior else True
s = source.read_text(encoding='utf-8')
old = 'before[64],after[64];char s0[192],s1[192];} ea_record;'
new = 'before[64],after[64],iid[4],iid_valid;uint64_t entry_event,return_event,entry_ms,return_ms;char s0[192],s1[192];} ea_record;'
assert s.count(old) == 1
s = s.replace(old, new)
old = 'static unsigned ea_used,ea_dropped,ea_pending[128],ea_depth;static int ea_on;'
assert s.count(old) == 1
s = s.replace(old, old+'\nstatic uint64_t ea_observation_serial;')
old = 'uint32_t pc=cs+off;\n for(unsigned n=ea_depth;'
assert s.count(old) == 1
s = s.replace(old, 'uint32_t pc=cs+off;uint64_t event=++ea_observation_serial;\n for(unsigned n=ea_depth;')
old = 'r->returned=1;r->retval=EAX;'
assert s.count(old) == 1
s = s.replace(old, 'r->returned=1;r->return_event=event;r->return_ms=emu_ms;r->retval=EAX;')
old = 'r->id=id;r->selector_value=CS;'
assert s.count(old) == 1
s = s.replace(old, 'r->id=id;r->entry_event=event;r->entry_ms=emu_ms;r->selector_value=CS;')
old = 'if(t->s0>=0)ea_string(r->args[t->s0],r->s0,&r->unreadable);'
assert s.count(old) == 1
s = s.replace(old, 'if(id==4&&t->argc>=2){for(unsigned q=0;q<4;q++)if(ea_dword(r->args[1]+4*q,&r->iid[q]))r->iid_valid|=1u<<q;}'+old)
old = 'sb_printf(&resp,",\\\"args\\\":");w9m_array(r->args,10);'
assert s.count(old) == 1
new = r'''sb_printf(&resp,",\"entry_event\":%llu,\"return_event\":%llu,\"entry_ms\":%llu,\"return_ms\":%llu,\"iid_valid_mask\":%u,\"iid_dwords\":",(unsigned long long)r->entry_event,(unsigned long long)r->return_event,(unsigned long long)r->entry_ms,(unsigned long long)r->return_ms,r->iid_valid);w9m_array(r->iid,4);'''
s = s.replace(old, new+old)
src = root/'automation.c'
src.write_text(s, encoding='utf-8')
recipe = (I/'source/build_observer.py').read_text()
recipe = recipe[recipe.index('meta=json.loads'):]
recipe = recipe.replace("'integration-round1/emulator/build.json'", "'integration-round2/emulator-guid-bind/build.json'")
recipe = recipe.replace("'bounded_window_records':1024,'bounded_function_records':1024,'bounded_fault_records':32,", "'Me_actual_IID_and_API_order':True,")
recipe = recipe.replace("'historical_collectors_bypassed_when_w9a_enabled':True", "'API_reachable_in_Me_fastpath':True")
exec(compile(recipe, 'same-pinned-one-TU-IID-observer-builder', 'exec'))
write('integration-round2/IID-observer-contract.json', {
    'UTC': now(), 'prior_source_SHA256': sha(source), 'source_SHA256': sha(src),
    'exe_SHA256': sha(root/'app/86Box-win9x-profiler.exe'),
    'IID_target': 'Configured eapi target4=QueryInterface; arg1 read as four little-endian DWORDs',
    'read_contract': 'Existing nonfaulting physical-RAM page walker; no guest MMU writes or device reads',
    'IID_valid_mask_required': 15,
    'event_contract': 'Ordinal of enabled paged USE32 pre-instruction observation, not retired instructions or CPU cycles. Duplicate retries remain separate attempts; matches at the same return PC share one event.',
    'CPU_and_guest_code_unchanged': True, 'native_positive_control_still_required': True,
})
print('Built IID observer; native positive control and actual game evidence remain required.')
