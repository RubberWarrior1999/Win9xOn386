"""Ext3 same sole guarded VM plus read-only early stock initializer observation."""
from pathlib import Path
import json
N=Path(__file__).resolve().parents[1]
w=(N/'source/run_system_workload_ext3_counts.py').read_text()
prefix=w[:w.index("exec(compile(s,'native-system-with-USE32-counts-and-NMI'")]
ns={'__file__':str(__file__),'__name__':'prepare_ext3_source_only'};exec(compile(prefix,'prepare-counted-native-source-only','exec'),ns)
s=ns['s'];assert json.loads((N/'early-initializer-observer-qualification.json').read_text())['passed']==11
needle="arm(rpc,[{'id':31,'address':build['symbols']['_entry@0'],'argc':0}])"
assert s.count(needle)==2
s=s.replace(needle,"arm(rpc,[{'id':30,'address':0xbffb9f58,'argc':0},{'id':31,'address':build['symbols']['_entry@0'],'argc':0}])")
needle='def alive(pid):';assert s.count(needle)==1
helper="""def save_initializer_observation(label,cr3):
 from early_initializer_observer import capture
 rows=[r for r in events() if r['id']==30]
 result=capture(reader,cr3,rows)
 write(case/(label+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'observation':result,'raw_records':rows})
 rpc('eapi target 30 0 0 -1 -1 -1')

"""
s=s.replace(needle,helper+needle)
for needle,new in [
 ("  read_only_nmi_snapshot('NMI-after-basic-binding',cr3)","  save_initializer_observation('initializer-first-boot',cr3)\n  read_only_nmi_snapshot('NMI-after-basic-binding',cr3)"),
 ("  read_only_nmi_snapshot('NMI-after-native-reboot',cr32)","  save_initializer_observation('initializer-after-native-reboot',cr32)\n  read_only_nmi_snapshot('NMI-after-native-reboot',cr32)")]:
 assert s.count(needle)==1;s=s.replace(needle,new)
compile(s,'native-system-counted-NMI-and-early-init','exec')
exec(compile(s,'native-system-counted-NMI-and-early-init','exec'),{'__file__':str(__file__),'__name__':'system_native_ext4'})
