from pathlib import Path
import json,struct,subprocess,hashlib
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[1];tool=ROOT/'winme-386-audit/tools/patcher9x/patcher9x.exe'
rows=json.loads((OUT/'cab-targets.json').read_text());built=json.loads((OUT/'cabinet-build.json').read_text());verified=[]
for report in built:
 row=next(r for r in rows if r['iso_path']==report['iso_path']);folder=row['targets'][0]['folder'];entries=[e for e in row['entries'] if e['folder']==folder]
 cab=Path(report['patched_cab']);raw=bytearray(cab.read_bytes());at=struct.unpack_from('<I',raw,16)[0]
 for e in row['entries']:
  at+=16;end=raw.index(0,at)
  if e['folder']==folder:raw[at:end]=raw[at:end].replace(b"'",b'_')
  at=end+1
 scratch=cab.with_name(cab.stem+'-extract.CAB');scratch.write_bytes(raw)
 dest=cab.parent/(Path(row['iso_path']).stem+'-verified');dest.mkdir(exist_ok=True);logs=[]
 for first in range(0,len(entries),32):
  subset=entries[first:first+32]
  run=subprocess.run([str(tool),'--cab-extract',str(scratch),*[e['name'].replace("'",'_') for e in subset]],cwd=dest,capture_output=True,text=True)
  logs.append(run.stdout+run.stderr);assert run.returncode==0,(run.returncode,run.stdout[-1000:],run.stderr)
  for e in subset:
   if "'" in e['name']:(dest/e['name'].replace("'",'_')).replace(dest/e['name'])
 original=cab.parent/Path(row['iso_path']).stem
 for e in entries:
  expected=Path(report['patched_member_source']) if e['name']==report['member'] else original/e['name']
  assert (dest/e['name']).read_bytes()==expected.read_bytes(),e['name']
 (dest/'extraction-verification.log').write_text(''.join(logs))
 verified.append({'iso_path':row['iso_path'],'member':report['member'],'native_extractor':'patcher9x/libmspack','changed_member_exact_match':True,'unchanged_members_extracted_and_compared':len(entries)-1,'all_original_compressed_streams_exact_match':report['original_CFData_streams_retained_byte_for_byte']})
 print(row['iso_path'],'target verified;',len(entries)-1,'other extracted files identical')
(OUT/'cabinet-verification.json').write_text(json.dumps(verified,indent=2))
