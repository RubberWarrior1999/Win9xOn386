"""Functional ROM preflight only: synthetic I/O, no native time claim."""
from pathlib import Path
S=Path(__file__).resolve().parents[1];N=S.parent/'system-night-20261210'
s=(N/'source/qualify_flags_pit_in_memory.py').read_text().replace('generated_flags_pit.py','generated_pressure_loop_pit.py').replace('FLAGS-PIT-in-memory-qualification.json','pressure-loop-PIT-in-memory-qualification.json')
a=s.index('contracts={');z=s.index('result={',a)
controls='''controls=[]
for k,(name,old,new,alignment) in enumerate(ns['PAIRS']):
 snaps=[struct.unpack('<9I',bytes(u.mem_read(mail+0x3000+(k*2+v)*64,36))) for v in [0,1]]
 expected=(0xffffffff if '_ZERO_' in name else 0x82002,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef)
 assert snaps[0][:8]==snaps[1][:8]==expected,(name,snaps)
 assert snaps[0][8]==snaps[1][8]==(0x46 if '_ZERO_' in name else 6),(name,snaps)
 controls.append({'case':name,'full_GPR_FLAGS':True,'snapshots':snaps})
'''
s=s[:a]+controls+s[z:]
exec(compile(s,'pressure-loop-functional-ROM-preflight','exec'),dict(__file__=__file__,__name__='pressure_loop_RAM_ROM'))
