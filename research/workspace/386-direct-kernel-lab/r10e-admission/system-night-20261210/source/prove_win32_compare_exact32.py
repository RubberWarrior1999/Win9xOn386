"""Exact32 variant: retain all data-access PCs using a four-byte MOV encoding."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/prove_win32_compare_compaction.py').read_text()
a="compact=original[:20]+bytes.fromhex('7502891e')+original[26:];assert len(compact)==30"
b="compact=original[:16]+bytes.fromhex('8b4426003bc17502891e')+original[26:];assert len(compact)==32"
assert s.count(a)==1;s=s.replace(a,b)
s=s.replace("Win32-compact-","Win32-exact32-").replace("Win32-compare-compaction-local-proof.json","Win32-compare-exact32-local-proof.json")
s=s.replace("'bytes_saved':2","'bytes_saved':0").replace("'bytes_saved_per_system':2","'bytes_saved_per_system':0")
s=s.replace("assert x['kind']==y['kind']","assert x['kind']==y['kind'] and x['pc']==y['pc']")
s=s.replace("same ordered data-access widths/addresses/values and pre-access architectural states under a PC mapping","same ordered data-access widths/addresses/values, exact PCs and pre-access architectural states; no PC mapping")
s=s.replace("Windows fault/recovery EIP mapping and kernel instrumentation expectations","Windows decoder/recovery handling of the longer but equivalent MOV encoding and kernel instrumentation expectations")
s=s.replace("Instruction-fetch/recovery-PC and observer closure stay open.","Instruction-fetch/decoder and observer closure stay open. Data-access PCs are unchanged.")
s=s.replace("This proves data-fault stuttering under identical access permissions; it does","This proves equal local pre-data-access states at identical PCs; it does")
s=s.replace("not establish that Windows' recovery dispatcher tolerates the changed EIP.","not establish the complete native Windows fault/decoder contract.")
exec(compile(s,'exact32-load-encoding-and-redundant-MOV-removal','exec'),{'__file__':str(__file__),'__name__':'win32_exact32'})
