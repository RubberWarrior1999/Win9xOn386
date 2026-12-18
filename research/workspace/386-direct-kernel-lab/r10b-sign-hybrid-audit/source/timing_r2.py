"""Second timing harness: the measured body owns every non-stack GPR.

The first hybrid attempt is retained, but invalidated: some bodies modified
EDI, which the inherited harness also used as its loop counter.
"""
from lab import *
import sys

def repair_harness(source):
    old="f'mov edi,{ITERATIONS}'"
    assert source.count(old)==1
    source=source.replace(old,"f'mov dword ptr [{MAIL+0x2000}],{ITERATIONS}'")
    assert "'dec edi'" in source
    source=source.replace("'dec edi'","f'dec dword ptr [{MAIL+0x2000}]'")
    old="label+':','mov eax,0x89abcdef'"
    assert old in source
    source=source.replace(old,"label+':','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov edi,0x11223344','push 2','popfd','mov eax,0x89abcdef'")
    return source

src=(BASE/'source/priority_timing.py').read_text(encoding='utf-8')
src=src.replace("O=P/'r10-performance-integration'",'O=Path('+repr(str(O))+')')
src=src.replace("O/'priority-catalogue.json'","O/'hybrid-input.json'")
src=src.replace("O/'USE16-timing'","O/'hybrid-timing-r2'")
needle=".read_text(encoding='utf-8');needle="
assert needle in src
src=src.replace(needle,".read_text(encoding='utf-8');source=repair_harness(source);needle=",1)
src=src.replace('inputs=[0x89abcdef,0,0,0x1234ffff,0x90000,0x1337fffe,0x87650001,1]', 'inputs=[0x89abcdef,0x1357ffff,0x2468abcd,0x1234ffff,0x90000,0x1337fffe,0x87650001,0x11223344]')
src=src.replace("ns['CUSTOM_SCOPE']=", "ns['CUSTOM_SCOPE']=")
src=src.replace('Upper halves are nonzero; GDI reads the loop DI and checksum uses the last call DI=1.', 'All seven non-stack GPRs and input flags are reset on every iteration. The loop counter is private RAM and is not accessible through body operands. The earlier EDI-counter attempt is excluded.')
sys.path.insert(0,str(BASE/'source'))
exec(compile(src,'R10b-hybrid-USE16-timing-r2','exec'),dict(__name__='__main__',__file__=__file__,repair_harness=repair_harness))
