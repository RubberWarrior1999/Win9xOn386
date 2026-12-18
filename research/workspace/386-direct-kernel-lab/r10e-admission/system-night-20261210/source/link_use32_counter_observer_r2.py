"""Use completed COFF R3 qualification; keep initial link recipe unchanged."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/link_use32_counter_observer.py').read_text()
assert s.count('observer-USE32-COFF-qualification-r2.json')==2
s=s.replace('observer-USE32-COFF-qualification-r2.json','observer-USE32-COFF-qualification-r3.json')
exec(compile(s,'one-TU-link-after-complete-COFF-qualification','exec'),{'__file__':str(__file__),'__name__':'link_r2'})
