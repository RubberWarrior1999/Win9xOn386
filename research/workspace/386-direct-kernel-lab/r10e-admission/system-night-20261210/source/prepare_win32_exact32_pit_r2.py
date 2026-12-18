"""Match only the three code-generation loops, not the indented result parser."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/prepare_win32_exact32_pit.py').read_text()
a="needle=' for k,(name,old,new,alignment) in enumerate(PAIRS):'"
b="needle='\\n for k,(name,old,new,alignment) in enumerate(PAIRS):'"
assert s.count(a)==1;s=s.replace(a,b)
exec(compile(s,'prepare-exact32-PIT-with-precise-loop-boundaries','exec'),{'__file__':str(__file__),'__name__':'prepare_exact32_r2'})
