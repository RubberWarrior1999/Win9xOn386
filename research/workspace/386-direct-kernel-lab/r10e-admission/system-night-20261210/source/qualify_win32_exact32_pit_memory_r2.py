"""Use correctly typed Win64 pseudo-handle for this own-process priority only."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_win32_exact32_pit_memory.py').read_text()
a='ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(),0x4000)'
b="k=ctypes.windll.kernel32;k.GetCurrentProcess.restype=ctypes.c_void_p;k.SetPriorityClass.argtypes=[ctypes.c_void_p,ctypes.c_uint];k.SetPriorityClass.restype=ctypes.c_int\nassert k.SetPriorityClass(k.GetCurrentProcess(),0x4000)"
assert s.count(a)==1;s=s.replace(a,b)
exec(compile(s,'exact32-RAM-fixture-with-typed-own-priority','exec'),{'__file__':str(__file__),'__name__':'exact32_RAM_r2'})
