"""Same guarded native workload: qualified USE32 counts plus read-only NMI."""
from pathlib import Path
import json
N=Path(__file__).resolve().parents[1]
wrapper=(N/'source/run_system_workload_ext2_nmi.py').read_text()
prefix=wrapper[:wrapper.index("compile(s,'native-system-extended-with-readonly-NMI-snapshots'")]
ns={'__file__':str(__file__),'__name__':'prepare_ext2_source_only'};exec(compile(prefix,'prepare-native-source-with-NMI-only','exec'),ns)
s=ns['s'];qualification=json.loads((N/'system-instruction-profile-qualification.json').read_text());assert qualification['passed']==10
replacements={
 " case,prep=prepare(owned,guard)":
 " from run_use32_counter_control import run_control\n run_control(owned,guard)\n guard.assert_host_vm_available()\n assert now()+datetime.timedelta(seconds=9000)<closing,'Native control consumed minimum boot budget'\n case,prep=prepare(owned,guard)",
 "manifest=json.loads((N/'FLAGS-PIT-preparation.json').read_text());exe=Path(manifest['pinned_exe']);assert sha(exe)==manifest['pinned_exe_sha256']":
 "manifest=json.loads((N/'emulator-use32-counters/build.json').read_text());exe=Path(manifest['exe']);assert sha(exe)==manifest['exe_SHA256']",
 "  targets=kb['targets']+vb['accepted']['targets'];arm(rpc,targets)":
 "  from system_instruction_profile import prepare as prepare_counts,delta as count_delta,compare_public_api\n  count_sites=prepare_counts(reader,cr3,kb,vb,rpc)\n  write(case/'instruction-counter-binding.json',{'UTC':now().isoformat(),'UID':uid.hex(),'sites':count_sites,'emulator_SHA256':sha(exe)})\n  targets=kb['targets']+vb['accepted']['targets'];arm(rpc,targets)",
 "   start_index=metadata()['records'];command(p)":
 "   start_index=metadata()['records'];count_before=rpc('w9p stats');command(p)",
 "   if struct.unpack_from('<I',data,390*4)[0]:raise RuntimeError":
 """   count_after=rpc('w9p stats');count_report=count_delta(count_before,count_after)
   if p==2:
    current=events();phase_rows=[r for r in current if start_index<=r['index']<metadata()['records']]
    count_report['native_public_entry_crosscheck']=compare_public_api(count_report,phase_rows,count_sites)
    count_report['functional_probe_errors']=struct.unpack_from('<I',data,24)[0]
   write(case/('instruction-counts-phase'+str(p)+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'phase':p,'counts':count_report,'inclusive_phase_scope':True})
   if struct.unpack_from('<I',data,390*4)[0]:raise RuntimeError""",
 "  rows=save_api('API-first-boot');journal('journal-before-reboot',cr3)":
 "  rpc('w9p off')\n  rows=save_api('API-first-boot');journal('journal-before-reboot',cr3)"
}
for old,new in replacements.items():
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
compile(s,'native-system-with-USE32-counts-and-NMI','exec')
exec(compile(s,'native-system-with-USE32-counts-and-NMI','exec'),{'__file__':str(__file__),'__name__':'system_native_ext3'})
