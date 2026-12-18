"""Exact32 independent machine controls; compare original fault PCs directly."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_win32_compare_compaction.py').read_text()
for a,b in {
 'Win32-compare-compaction-local-proof.json':'Win32-compare-exact32-local-proof.json',
 'Win32-compare-compaction-machine-controls.json':'Win32-compare-exact32-machine-controls.json',
 'return old_start+off+(2 if compact and off>=22 else 0)':'return old_start+off',
 'pre-access states and fault states under instruction-PC map':'pre-access states and fault states at identical instruction PCs, with no mapping'
}.items():assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
exec(compile(s,'same-PC-machine-controls-for-exact32-worker','exec'),{'__file__':str(__file__),'__name__':'qualify_exact32'})
