from pathlib import Path
import struct,json
root=Path(__file__).resolve().parent;entries=[]
for p in sorted((root/'original/WIN9X').glob('*.CAB')):
 with p.open('rb') as f:d=f.read(262144)
 if d[:4]!=b'MSCF':
  print('Non-MSCF container:',p.name,d[:8].hex());continue
 at=struct.unpack_from('<I',d,16)[0];n=struct.unpack_from('<H',d,28)[0]
 for i in range(n):
  size,offset,folder,date,time,flags=struct.unpack_from('<II4H',d,at);at+=16
  end=d.index(0,at);name=d[at:end].decode('cp1252');at=end+1
  x={'cab':p.name,'name':name,'size':size,'folder':hex(folder)};entries.append(x)
  if any(t in name.upper() for t in ['VMM','KERNEL32','SHDOCVW','KRNL386','EXPLORER.EXE']):print(x)
(root/'reports/cab-index.json').write_text(json.dumps(entries,indent=2))
