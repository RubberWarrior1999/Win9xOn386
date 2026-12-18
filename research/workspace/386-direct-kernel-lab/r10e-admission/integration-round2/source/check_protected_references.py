"""Run existing stream audit with a distinct round2 output, preserving earlier evidence."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
s=(E/'source/verify_protected_references.py').read_text()
needle="write('reference-preservation.json',result)";assert s.count(needle)==1
s=s.replace(needle,"write('integration-round2/reference-preservation-after.json',result)")
exec(compile(s,'round2-fresh-protected-reference-audit','exec'))
