"""Preserve Ext4; distinguish initializer records from the two native boots."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
w=(N/'source/run_system_workload_ext4_init.py').read_text()
prefix=w[:w.index("exec(compile(s,'native-system-counted-NMI-and-early-init'")]
ns={'__file__':str(__file__),'__name__':'prepare_ext4_source_only'};exec(compile(prefix,'prepare-early-init-source-only','exec'),ns)
s=ns['s']
changes={
 'def save_initializer_observation(label,cr3):':'def save_initializer_observation(label,cr3,first_index=0):',
 " rows=[r for r in events() if r['id']==30]":" rows=[r for r in events() if r['id']==30 and r['index']>=first_index]",
 "  command(14);mail=None;":"  reboot_initializer_first_index=metadata()['records']\n  command(14);mail=None;",
 "save_initializer_observation('initializer-after-native-reboot',cr32)":"save_initializer_observation('initializer-after-native-reboot',cr32,reboot_initializer_first_index)"
}
for a,b in changes.items():assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
compile(s,'native-init-observer-separated-boots','exec')
exec(compile(s,'native-init-observer-separated-boots','exec'),{'__file__':str(__file__),'__name__':'system_native_ext4_r2'})
