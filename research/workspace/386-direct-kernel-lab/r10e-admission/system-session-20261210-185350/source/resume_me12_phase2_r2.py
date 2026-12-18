"""Supply pinned executable in recovery namespace; no guest phase had advanced."""
from pathlib import Path
S=Path(__file__).resolve().parents[1]
s=(S/'source/resume_me12_phase2.py').read_text()
a='c=c,process=record,build=build,uid=uid,mailmod=mailmod,RESUME_MAIL=mail)'
b='c=c,process=record,build=build,uid=uid,mailmod=mailmod,RESUME_MAIL=mail,exe=Path(record["exe"]))'
assert s.count(a)==1;s=s.replace(a,b)
s=s.replace('recovery-evidence-r1','recovery-evidence-r2')
a="'API-interrupted.json.zlib','interrupted-current.png']"
b="'API-interrupted.json.zlib','interrupted-current.png','runtime-binding.json','initializer-first-boot.json','VWIN32-first-boot-indirect.json','NMI-after-basic-binding.json','instruction-counter-binding.json']"
assert s.count(a)==1;s=s.replace(a,b)
exec(compile(s,'same-instance-recovery-with-executable-identity-bound','exec'),{'__file__':str(__file__),'__name__':'Me12_phase2_recovery_r2'})
