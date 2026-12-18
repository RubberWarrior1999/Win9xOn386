"""Authorized deadline plus qualified read-only NMI snapshots; same sole VM."""
from pathlib import Path
import json,hashlib
N=Path(__file__).resolve().parents[1]
qualification=json.loads((N/'live-NMI-snapshot-qualification.json').read_text())
assert qualification['passed']==13 and all(t['passed'] for t in qualification['controls'])
s=(N/'source/run_system_workload.py').read_text()
needle="session=json.loads((N/'SESSION.json').read_text());closing=datetime.datetime.fromisoformat(session['closing_window_UTC']);deadline=datetime.datetime.fromisoformat(session['deadline_UTC'])"
assert s.count(needle)==1
s=s.replace(needle,"from effective_session import get_session\nsession=get_session();closing=datetime.datetime.fromisoformat(session['closing_window_UTC']);deadline=datetime.datetime.fromisoformat(session['deadline_UTC'])")
needle='def alive(pid):';assert s.count(needle)==1
helper='''def read_only_nmi_snapshot(label,cr3):
 from live_nmi_snapshot import capture
 try:
  data=capture(reader,cr3)
  write(case/(label+'.json'),{'UTC':now().isoformat(),'UID':uid.hex(),'snapshot':data,
   'native_NMI_or_handler_write':False,'read_only':True})
 except (AssertionError,ValueError) as ex:
  write(case/(label+'-instrument-negative.json'),{'UTC':now().isoformat(),'UID':uid.hex(),
   'reason':str(ex),'classification':'NMI binding not certified; not Windows failure',
   'no_automatic_handler_repair_or_NMI_injection':True})

'''
s=s.replace(needle,helper+needle)
needle="  targets=kb['targets']+vb['accepted']['targets'];arm(rpc,targets)"
assert s.count(needle)==1;s=s.replace(needle,"  read_only_nmi_snapshot('NMI-after-basic-binding',cr3)\n"+needle)
needle="  rows=save_api('API-first-boot');journal('journal-before-reboot',cr3)"
assert s.count(needle)==1;s=s.replace(needle,"  read_only_nmi_snapshot('NMI-before-native-reboot',cr3)\n"+needle)
needle="  journal('journal-second-boot',cr32);save_api('API-final')"
assert s.count(needle)==1;s=s.replace(needle,"  read_only_nmi_snapshot('NMI-after-native-reboot',cr32)\n"+needle)
compile(s,'native-system-extended-with-readonly-NMI-snapshots','exec')
exec(compile(s,'native-system-extended-with-readonly-NMI-snapshots','exec'),{'__file__':str(__file__),'__name__':'system_native_ext2'})
