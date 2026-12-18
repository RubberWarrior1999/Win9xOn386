"""Apply the preserved functional ROM harness to the new IOS instruction bank."""
from pathlib import Path
N=Path(__file__).resolve().parents[1]
s=(N/'source/qualify_flags_pit_in_memory.py').read_text()
s=s.replace('generated_flags_pit.py','generated_ios_flags_pit.py')
s=s.replace('FLAGS-PIT-in-memory-qualification.json','IOS-FLAGS-PIT-in-memory-qualification.json')
a=s.index('contracts={');z=s.index('result={',a)
controls='''controls=[]
for k,(name,old,new,alignment) in enumerate(ns['PAIRS']):
 snaps=[struct.unpack('<9I',bytes(u.mem_read(mail+0x3000+(k*2+v)*64,36))) for v in [0,1]]
 expected=(0x82003,0x80000,0x1337fffe,0x8fffc,0x1234ffff,0x2468abcd,0x1357ffff,1)
 assert snaps[0][:8]==expected and snaps[1][:8]==expected,(name,snaps)
 assert ((snaps[0][8]^snaps[1][8])&0x7fd7)==0
 assert (snaps[0][8]&0x7fd7)==0x8d7
 controls.append({'case':name,'snapshots':snaps,'passed':True})
'''
s=s[:a]+controls+s[z:]
exec(compile(s,'same-functional-ROM-qualification-IOS-bank','exec'),{'__file__':str(__file__),'__name__':'IOS_ROM_controls_only'})
