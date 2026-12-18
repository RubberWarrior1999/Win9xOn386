from pathlib import Path
import sys,json
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2]
sys.path.insert(0,str(ROOT/'xp486-cpuid/tools/python'))
from capstone import Cs,CS_ARCH_X86,CS_MODE_16
meta=json.loads((OUT/'sysdm-ne-metadata.json').read_text());b=(OUT/'installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()
seg=meta['segments'][0];md=Cs(CS_ARCH_X86,CS_MODE_16)
imports={off-1:r['name'] for r in meta['relocations'] if r['segment']==1 and r['source_type']==3 for off in r['offsets']}
lines=[]
for lo,hi in [(0xb80,0xe00),(0xee0,0x1340)]:
    for i in md.disasm(b[seg['file_offset']+lo:seg['file_offset']+hi],lo):
        lines.append(f'{i.address:04x} {i.bytes.hex():18} {i.mnemonic:8} {i.op_str:28} '+imports.get(i.address,''))
(OUT/'cpu-code.txt').write_text('\n'.join(lines))
print('\n'.join(lines[110:]))
