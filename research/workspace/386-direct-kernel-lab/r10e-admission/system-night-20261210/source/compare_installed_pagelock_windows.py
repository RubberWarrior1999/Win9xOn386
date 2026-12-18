"""Only newly studied windows; reuse read-only W4 method, not prior tests."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
parent=N/'source/compare_installed_heap0_windows.py';s=parent.read_text()
a=s.index('regions=[');b=s.index('\nrows=[]',a)
s=s[:a]+"regions=[('PageCommit_post_frame_in',7,0x15c2,0x4c),('PageLock_actual_helper',1,0xd288,0x59),('pressure_worker',1,0xe35b,0x44),('two_mask_initializers',21,0x13677,0x27),('two_mask_partial_writes',21,0x15fc1,0xe)]"+s[b:]
s=s.replace('Me11-readonly-heap0-witness-identity','Me11-readonly-new-PageLock-witness-identity')
s=s.replace('Me11-heap0-witness-identity.json','Me11-PageLock-witness-identity.json')
ns={'__file__':str(parent),'__name__':'new_installed_PageLock_windows'}
exec(compile(s,'read-only-Me11-new-PageLock-windows','exec'),ns)
assert ns['report']['all_witness_bytes_and_semantic_fixups_equal']
