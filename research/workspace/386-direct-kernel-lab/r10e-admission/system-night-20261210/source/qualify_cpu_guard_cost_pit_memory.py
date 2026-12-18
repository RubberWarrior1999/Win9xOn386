"""RAM-only guard ROM preflight; synthetic I/O is not a timing measurement."""
from pathlib import Path
import textwrap
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_flags_pit_in_memory.py').read_text();s=s.replace('generated_flags_pit.py','generated_cpu_guard_cost_pit.py').replace('FLAGS-PIT-in-memory-qualification.json','CPU-guard-cost-PIT-in-memory-qualification.json')
a=s.index('contracts={');z=s.index('result={',a)
generated=(N/'source/generated_cpu_guard_cost_pit.py').read_text();a0=generated.index('    for k,(name,old,new,alignment)',generated.index("if raw[:4]"));z0=generated.index('    rows=',a0)
controls='controls=[]\n'+textwrap.dedent(generated[a0:z0]).replace('snapshots.append','controls.append').replace('read(MAIL+','bytes(u.mem_read(mail+')
# Build directly to avoid transforming nested read parentheses in generated assertions.
controls="""controls=[]
for k,(name,old,new,alignment) in enumerate(ns['PAIRS']):
 snaps=[struct.unpack('<9I',bytes(u.mem_read(mail+0x3000+(k*2+v)*64,36))) for v in [0,1]]
 expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,0x89abcdef)
 assert snaps[0][:8]==snaps[1][:8]==expected,(name,snaps)
 assert snaps[0][8]==snaps[1][8]==0x8d7,(name,snaps)
 controls.append({'case':name,'full_GPR_FLAGS':True,'snapshots':snaps})
"""
s=s[:a]+controls+s[z:]
exec(compile(s,'actual-guard-functional-ROM-preflight','exec'),{'__file__':str(__file__),'__name__':'guard_ROM_preflight'})
