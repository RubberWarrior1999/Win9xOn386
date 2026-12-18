from pathlib import Path
import json,sys,struct
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'xp486-cpuid/tools/python'))
import capstone
meta=json.loads((root/'98fe/sysdm-ne-metadata.json').read_text());b=(root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16);md.skipdata=True
lines=[]
for seg in meta['segments']:
    if seg['flags']&1:continue
    ins=list(md.disasm(b[seg['file_offset']:seg['file_offset']+seg['size']],0))
    calls={off:r['name'] for r in meta['relocations'] if r['segment']==seg['index'] for off in r['offsets']}
    relevant=[idx for idx,i in enumerate(ins) if (seg['index']==1 and i.mnemonic=='call' and i.op_str=='0xf90') or calls.get(i.address+1)=='KERNEL!#225' and not(seg['index']==1 and 0xf90<=i.address<0x1568)]
    for idx in relevant:
        lines.append('\nSEGMENT '+str(seg['index']))
        for i in ins[max(0,idx-20):idx+20]:lines.append(f'{i.address:04x} {i.mnemonic} {i.op_str} ; '+calls.get(i.address+1,''))
    for idx in range(seg['size']):
        if b[seg['file_offset']+idx:seg['file_offset']+idx+11]==b'Identifier\0':lines.append('IDENTIFIER STRING '+str(seg['index'])+':'+hex(idx))
(root/'98fe/sysdm-consumers.txt').write_text('\n'.join(lines))
print('\n'.join(lines))
