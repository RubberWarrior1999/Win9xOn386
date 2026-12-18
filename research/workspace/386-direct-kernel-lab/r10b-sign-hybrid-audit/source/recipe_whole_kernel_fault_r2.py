"""A20-independent low-memory page tables; retain the timed-out first fixture."""
from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/recipe_whole_kernel_fault.py').read_text().replace('recipe-superopt/whole-kernel-fault','recipe-superopt/whole-kernel-fault-r2')
# All paging structures are below1MB and disjoint from code, mailbox, pixels
# and stack. This avoids depending on this386 board's fast-A20 implementation.
for a,b in [('0x101208','0x69208'),('0x101003','0x69003'),('0x103070','0x6a070'),('0x103074','0x6a074'),('0x103800','0x6b000'),('0x103802','0x6b002'),('0x103000','0x6a000'),('0x101000','0x69000'),('0x100000','0x68000')]:s=s.replace(a,b)
# Functional fault validation needs no long timing window.
s=s.replace("ns['run'](sys.argv[1])","ns['ITERATIONS']=100;ns['run'](sys.argv[1])")
exec(compile(s,'A20-independent-private-fault-fixture','exec'),dict(__name__='__main__',__file__=__file__))
