from pathlib import Path
import json,sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'xp486-cpuid/tools/python'))
import capstone
meta=json.loads((root/'98fe/sysdm-ne-metadata.json').read_text())
b=(root/'98fe/installed/WINDOWS/SYSTEM/SYSDM.CPL').read_bytes()
s=meta['segments'][0];ds=meta['segments'][7]
calls={off:r['name'] for r in meta['relocations'] if r['segment']==1 for off in r['offsets']}
md=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16)
lines=[]
for low,high in [(0x019e,0x0230),(0x0f10,0x1575),(0x1d00,0x1f00)]:
    for i in md.disasm(b[s['file_offset']+low:s['file_offset']+high],low):
        annotation=calls.get(i.address+1,'')
        if i.mnemonic=='push' and i.op_str.startswith('0x'):
            off=int(i.op_str,16)
            if off<ds['size']:
                raw=b[ds['file_offset']+off:ds['file_offset']+min(off+90,ds['size'])].split(b'\0')[0]
                if raw and all(32<=x<=126 for x in raw):annotation+=' DS? '+repr(raw.decode())
            if off<s['size']:
                raw=b[s['file_offset']+off:s['file_offset']+min(off+90,s['size'])].split(b'\0')[0]
                if raw and all(32<=x<=126 for x in raw):annotation+=' CS? '+repr(raw.decode())
        lines.append(f'{i.address:04x} {i.bytes.hex():18} {i.mnemonic} {i.op_str} ; {annotation}')
(root/'98fe/sysdm-cpu-code.txt').write_text('\n'.join(lines))
print('\n'.join(line for line in lines if 0xf10<=int(line[:4],16)<0x1130 or 0x12b6<=int(line[:4],16)<0x1360))
