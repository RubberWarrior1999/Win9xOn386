"""Fresh stream verification after the Me11 game test; no media writes."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
dest=E/'integration-round2/Me11-reference-preservation-after.json'
assert not dest.exists()
s=(E/'source/verify_protected_references.py').read_text(encoding='utf-8')
needle="write('reference-preservation.json',result)"
assert s.count(needle)==1
s=s.replace(needle,"write('integration-round2/Me11-reference-preservation-after.json',result)")
exec(compile(s,'Me11-read-only-protected-reference-stream-audit','exec'))
