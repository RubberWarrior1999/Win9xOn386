from pathlib import Path
import json,struct,sys
R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6/media';sys.path.insert(0,str(R/'386-cpu-identification-audit/iso-update'));from microsoft_fdi import extract
reports=[]
for system in ['98fe','98se','me']:
 root=O/'baseline-main'/system
 for src in sorted(root.glob('*.CAB')):
  b=src.read_bytes()
  if b[:4]!=b'MSCF':
   target=O/'cabs'/system/'validation'/src.name;assert target.read_bytes()==b
   reports.append({'system':system,'cab':src.name,'type':'Non-MSCF file with CAB extension; original bytes preserved','FDI_applicable':False,'members_verified':0,'file_hash_preserved':True});continue
  flags=struct.unpack_from('<H',b,30)[0]
  if not flags&4:continue
  assert not flags&~7;at=struct.unpack_from('<I',b,16)[0];names=[]
  for _ in range(struct.unpack_from('<H',b,28)[0]):
   folder=struct.unpack_from('<H',b,at+8)[0];end=b.index(0,at+16)
   if folder not in [0xfffd,0xffff]:names.append(b[at+16:end].decode('cp1252'))
   at=end+1
  a=extract(src,O/'full-extraction/reserved'/system/'before'/src.stem,names);z=extract(O/'cabs'/system/'validation'/src.name,O/'full-extraction/reserved'/system/'after'/src.stem,names)
  assert a['Microsoft_FDICopy_success']and z['Microsoft_FDICopy_success']and not a['callback_errors']and not z['callback_errors']
  aa={x['name']:x['sha256']for x in a['extracted']};zz={x['name']:x['sha256']for x in z['extracted']};assert aa==zz and set(aa)==set(names)
  report={'system':system,'cab':src.name,'header_reserved_bytes':struct.unpack_from('<H',b,36)[0],'members_verified':len(names),'all_members_before_after_exact':True,'file_hash_preserved':a['cab_sha256']==z['cab_sha256'],'members':aa,'FDI_success':True};reports.append(report);(O/'full-extraction/reserved-header-supplement.json').write_text(json.dumps(reports,indent=2));print(system,src.name,'reserved-header members verified',len(names),flush=True)
(O/'full-extraction/reserved-header-supplement.json').write_text(json.dumps(reports,indent=2))
