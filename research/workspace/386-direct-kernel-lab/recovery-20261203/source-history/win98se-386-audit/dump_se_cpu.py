from pathlib import Path
import sys,json,struct
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R.parent/'xp486-cpuid/tools/python'))
from capstone import *
b=(R/'cpu-detection/original/sysdm.cpl').read_bytes();m=json.loads((R/'cpu-detection/sysdm-ne-metadata.json').read_text())
s=m['segments'][0];d=m['segments'][7];md=Cs(CS_ARCH_X86,CS_MODE_16);md.skipdata=True
calls={o-1:r['name'] for r in m['relocations'] if r['segment']==1 and r['source_type']==3 for o in r['offsets']}
lines=[]
for i in md.disasm(b[s['file_offset']:s['file_offset']+s['size']],0):
 if 0xb60<=i.address<0xd20 or 0xf20<=i.address<0x15c8:
  note=calls.get(i.address,'')
  if i.mnemonic=='push' and i.op_str.startswith('0x'):
   p=int(i.op_str,16)
   for seg,label in [(s,'CS'),(d,'DS')]:
    if p<seg['size']:
     raw=b[seg['file_offset']+p:seg['file_offset']+min(p+100,seg['size'])].split(b'\0')[0]
     if raw and all(32<=x<=126 for x in raw):note+=' '+label+' '+repr(raw.decode())
  lines.append(f'{i.address:04x} {i.bytes.hex():18} {i.mnemonic} {i.op_str} ; {note}')
(R/'cpu-detection/sysdm-cpu-code.txt').write_text('\n'.join(lines))
for line in lines:
 if int(line[:4],16)<0xd20 or 0xf20<=int(line[:4],16)<0xf65 or 0x1110<=int(line[:4],16)<0x1148 or 0x12ca<=int(line[:4],16)<0x1360:print(line)
v=(R/'cpu-detection/original/vmm32.vxd').read_bytes()
print('VMM AC helper')
for i in md.disasm(v[0x12e0:0x1340],0x12e0):print(hex(i.address),i.bytes.hex(),i.mnemonic,i.op_str)
print('Calls of AC helper relative')
for i in range(0x1000,0xcf00):
 if v[i]==0xe8 and (i+3+struct.unpack_from('<h',v,i+1)[0]) in range(0x12e0,0x1340):print(hex(i),hex(i+3+struct.unpack_from('<h',v,i+1)[0]),v[i-8:i+25].hex())
for name in ['WIN98_25.CAB','WIN98_26.CAB']:
 p=R/'original/WIN98'/name;raw=p.read_bytes();print(name,'folders,files,flags',struct.unpack_from('<3H',raw,26))
