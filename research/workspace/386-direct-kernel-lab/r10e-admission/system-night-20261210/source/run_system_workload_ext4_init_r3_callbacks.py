"""Same sole guarded native run; add qualified read-only VWIN32 pointer snapshots."""
from pathlib import Path
import json
N=Path(__file__).resolve().parents[1]
w=(N/'source/run_system_workload_ext4_init_r2.py').read_text();prefix=w[:w.index("exec(compile(s,'native-init-observer-separated-boots'")]
ns={'__file__':str(__file__),'__name__':'prepare_ext4_r2_only'};exec(compile(prefix,'prepare-native-with-separated-init-records','exec'),ns);s=ns['s']
assert json.loads((N/'VWIN32-indirect-snapshot-qualification.json').read_text())['passed']==7
needle='def alive(pid):';assert s.count(needle)==1
helper="""def save_vwin32_observation(label,cr3,vbound=None):
 from vwin32_indirect_snapshot import capture
 try:
  live=vbound if vbound is not None else bind_vwin32(reader,cr3)
  data=capture(reader,cr3,live)
  write(case/(label+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'snapshot':data,'fresh_VWIN32_binding':live if vbound is None else None})
 except (AssertionError,ValueError) as ex:
  write(case/(label+'-instrument-negative.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'reason':str(ex),'read_only':True,'not_Windows_failure':True})

"""
s=s.replace(needle,helper+needle)
for needle,new in [
 ("  read_only_nmi_snapshot('NMI-after-basic-binding',cr3)","  save_vwin32_observation('VWIN32-first-boot-indirect',cr3,vb)\n  read_only_nmi_snapshot('NMI-after-basic-binding',cr3)"),
 ("  read_only_nmi_snapshot('NMI-before-native-reboot',cr3)","  save_vwin32_observation('VWIN32-before-native-reboot-indirect',cr3,vb)\n  read_only_nmi_snapshot('NMI-before-native-reboot',cr3)"),
 ("  read_only_nmi_snapshot('NMI-after-native-reboot',cr32)","  save_vwin32_observation('VWIN32-after-native-reboot-indirect',cr32)\n  read_only_nmi_snapshot('NMI-after-native-reboot',cr32)")]:
 assert s.count(needle)==1;s=s.replace(needle,new)
compile(s,'native-system-readonly-VWIN32-pointer-snapshots','exec')
exec(compile(s,'native-system-readonly-VWIN32-pointer-snapshots','exec'),{'__file__':str(__file__),'__name__':'system_native_ext4_r3'})
