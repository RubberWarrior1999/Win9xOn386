"""Build a separate guest instrument, without touching the prior disk/delta."""
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;E=D.parent;S=E/'system-session-20261210-185350';N=E/'system-night-20261210'
sha=lambda b:hashlib.sha256(b).hexdigest()
meta=json.loads((S/'guest-system-r3/build.json').read_text())
p=S/'source/system_probe_r3.c';assert sha(p.read_bytes())==meta['source_SHA256']
s=p.read_text()
for start,stop,fragment in [('static DWORD WINAPI worker(', 'static void memory(', 'worker-r4.inc'),('static DWORD close_pid,matched;', 'static void graphics(', 'apps-r4.inc')]:
 assert s.count(start)==1 and s.count(stop)==1
 s=s[:s.index(start)]+(D/fragment).read_text()+'\n'+s[s.index(stop):]
p=D/'probe_r4.c'
if p.exists():assert p.read_text()==s
else:p.open('x',newline='\n').write(s)
builder=(N/'source/build_system_probe.py').read_text()
a=builder.index('for system,case in');b=builder.index("for module in ['KERNEL32.DLL",a)
builder=builder[:a]+"""for system in ['98fe','98se','me']:
 files[system]={}
 for module in ['KERNEL32.DLL','USER32.DLL','GDI32.DLL']:
  candidates=list((P/'full-audit/stock'/system).glob('*/'+module))
  assert len(candidates)==1,(system,module,candidates)
  files[system][module]=candidates[0].read_bytes()
"""+builder[b:]
for a,b in [
 ('N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent;D=P.parent','N=Path('+repr(str(N))+');E=N.parent;P=E.parent;D=P.parent'),
 ("out=N/'guest-system-r1'",'out=Path('+repr(str(D/'guest-r4'))+')'),
 ("(N/'source/system_probe.c')",'Path('+repr(str(p))+')'),
 ("exports['98fe']&exports['me']","exports['98fe']&exports['98se']&exports['me']"),
 ("'actual_provider_checks'","'stock_export_name_checks'"),
 ("'256 two-thread ExchangeAdd results and uniqueness'","'256 two-thread ExchangeAdd results, uniqueness, monotonicity and bounded chunks'"),
 ('from checkpoint_view import fat_view',''),('from vm_support import fat_class','')]:
 assert builder.count(a)==1,a
 builder=builder.replace(a,b)
exec(compile(builder,'guest-R4-build-existing-compiler','exec'),{'__file__':__file__,'__name__':'guest_r4_builder'})
