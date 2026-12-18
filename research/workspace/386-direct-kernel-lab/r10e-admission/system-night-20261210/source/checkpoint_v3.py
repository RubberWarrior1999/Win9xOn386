"""Preserve v2; use authorized effective deadline and pin closed small binaries."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/checkpoint_v2.py').read_text()
needle='from resources import sample';assert s.count(needle)==1
s=s.replace(needle,needle+'\nsys.path.insert(0,str(N/"source"))\nfrom effective_session import get_session')
needle="'session':json.loads((N/'SESSION.json').read_text())";assert s.count(needle)==1
s=s.replace(needle,"'session':get_session()")
needle="['.py','.json','.md','.txt','.smt2','.c','.asm']";assert s.count(needle)==1
s=s.replace(needle,"['.py','.json','.md','.txt','.smt2','.c','.asm','.h','.exe','.obj','.a','.zlibpack','.zlib']")
exec(compile(s,'append-only-checkpoint-with-authorized-extension','exec'),{'__file__':str(__file__),'__name__':'checkpoint_v3'})
