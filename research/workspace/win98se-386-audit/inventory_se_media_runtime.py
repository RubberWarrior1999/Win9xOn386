from pathlib import Path
import struct,json
R=Path(__file__).resolve().parent;O=R/'reports/se-runtime-media';O.mkdir(exist_ok=True)
targets={'sysdm.cpl','msxml.dll','msjava.dll','odbc32.dll','shlwapi.dll','msado15.dll','msadce.dll','msdatl2.dll','oledb32.dll','sqloledb.dll'}
rows=[];matches=[]
for p in sorted((R/'original/WIN98').glob('WIN98_*.CAB')):
 if not p.stem.split('_')[-1].isdigit():continue
 b=p.read_bytes();flags=struct.unpack_from('<H',b,30)[0];assert flags&~3==0;at=36;links=[]
 for _ in range(2*bool(flags&1)+2*bool(flags&2)):
  end=b.index(0,at);links.append(b[at:end].decode('cp1252'));at=end+1
 folders=[]
 for i in range(struct.unpack_from('<H',b,26)[0]):
  start,count,typ=struct.unpack_from('<IHH',b,at+i*8);pos=start;blocks=[]
  for j in range(count):
   ck,cd,cu=struct.unpack_from('<IHH',b,pos);blocks.append({'offset':pos,'compressed':cd,'uncompressed':cu});pos+=8+cd
  folders.append({'index':i,'type':typ,'blocks':blocks,'uncompressed_sum':sum(x['uncompressed']for x in blocks)})
 entries=[];pos=struct.unpack_from('<I',b,16)[0]
 for i in range(struct.unpack_from('<H',b,28)[0]):
  size,off,idx,date,time,attr=struct.unpack_from('<II4H',b,pos);end=b.index(0,pos+16);name=b[pos+16:end].decode('cp1252');pos=end+1
  row={'name':name,'size':size,'offset':off,'folder':idx,'metadata':[date,time,attr]};entries.append(row)
  if name.lower()in targets:matches.append({'cab':p.name,**row})
 rows.append({'cab':p.name,'flags':flags,'links':links,'folders':folders,'entries':entries,'file_table_end':pos})
(O/'original-cab-inventory.json').write_text(json.dumps(rows,indent=2));(O/'target-members.json').write_text(json.dumps(matches,indent=2));print(json.dumps(matches,indent=2))
