from pathlib import Path
import json,subprocess,struct
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1];tool=ROOT/'winme-386-audit/tools/patcher9x/patcher9x.exe'
rows=json.loads((OUT/'cab-targets.json').read_text())
for row in rows:
 if row['system']=='98fe' and not any(e['name'].lower()=='sysdm.cpl' for e in row['targets']):continue
 folder=row['targets'][0]['folder'];entries=[e for e in row['entries'] if e['folder']==folder]
 dest=OUT/row['system']/Path(row['iso_path']).stem;dest.mkdir(exist_ok=True)
 cab=OUT/row['system']/Path(row['iso_path']).name
 # patcher9x's Windows argument parser treats apostrophes as quoting.
 # Use a scratch cabinet with same-length safe names only for extraction;
 # the output cabinet retains all original names and metadata.
 raw=bytearray(cab.read_bytes());at=struct.unpack_from('<I',raw,16)[0]
 for item in row['entries']:
  at+=16;end=raw.index(0,at)
  if item['folder']==folder:raw[at:end]=raw[at:end].replace(b"'",b'_')
  at=end+1
 scratch=cab.with_name(cab.stem+'-extract.CAB');scratch.write_bytes(raw)
 missing=[e for e in entries if not (dest/e['name']).exists() or (dest/e['name']).stat().st_size!=e['size']]
 logs=[]
 for first in range(0,len(missing),32):
  result=subprocess.run([str(tool),'--cab-extract',str(scratch),*[e['name'].replace("'",'_') for e in missing[first:first+32]]],cwd=dest,capture_output=True,text=True)
  logs.append(result.stdout+result.stderr)
  assert result.returncode==0,(result.returncode,result.stdout[-1000:],result.stderr)
  for e in missing[first:first+32]:
   if "'" in e['name']:(dest/e['name'].replace("'",'_')).rename(dest/e['name'])
 (dest/'extract-log.txt').write_text(''.join(logs))
 files={p.name.lower():p for p in dest.iterdir() if p.is_file()}
 for e in entries:assert e['name'].lower() in files and files[e['name'].lower()].stat().st_size==e['size'],e
 (dest/'folder-entries.json').write_text(json.dumps(entries,indent=2))
 ordered=sorted(entries,key=lambda e:e['offset']);cursor=0
 for e in ordered:assert e['offset']==cursor,(row['iso_path'],e['name'],e['offset'],cursor);cursor+=e['size']
 print(row['iso_path'],'folder',folder,'files',len(entries),'contiguous raw bytes',cursor)
