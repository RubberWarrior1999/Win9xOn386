"""Keep source-boundary preflight failure; match the actual one-newline source."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/prepare_nic4360_pit.py').read_text()
needle="s.index('\\n\\ndef farcall',start)";assert s.count(needle)==1
s=s.replace(needle,"s.index('\\ndef farcall',start)")
exec(compile(s,'NIC-caller-PIT-with-exact-source-boundary','exec'),{'__file__':str(__file__),'__name__':'prepare_nic_r2'})
