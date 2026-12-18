"""Same guarded native protocol, with the user-authorized effective deadline."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/run_system_workload.py').read_text()
needle="session=json.loads((N/'SESSION.json').read_text());closing=datetime.datetime.fromisoformat(session['closing_window_UTC']);deadline=datetime.datetime.fromisoformat(session['deadline_UTC'])"
assert s.count(needle)==1
s=s.replace(needle,"from effective_session import get_session\nsession=get_session();closing=datetime.datetime.fromisoformat(session['closing_window_UTC']);deadline=datetime.datetime.fromisoformat(session['deadline_UTC'])")
exec(compile(s,'native-system-workload-authorized-extension','exec'),{'__file__':str(__file__),'__name__':'system_workload_extension'})
