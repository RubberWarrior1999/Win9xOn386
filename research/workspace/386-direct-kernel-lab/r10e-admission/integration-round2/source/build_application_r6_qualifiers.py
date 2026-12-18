"""New-case qualifiers: fresh identity, original byte checks, bounded memoization."""
from pathlib import Path
import json,hashlib,ast,datetime
R=Path(__file__).resolve().parents[1];root=R/'source';rows=[]
items=[('qualify_iid_calls.py','qualify_iid_calls_r6.py'),('qualify_sound_r5.py','qualify_sound_r6.py'),('qualify_file_progress_r5.py','qualify_file_progress_r6.py'),('qualify_init_boundary_r5.py','qualify_init_boundary_r6.py'),('qualify_lifecycle_r5.py','qualify_lifecycle_r6.py')]
for name,destination in items:
 p=root/name;s=p.read_text(encoding='utf-8');parent_sha=hashlib.sha256(p.read_bytes()).hexdigest()
 if name=='qualify_iid_calls.py':
  assert s.count("tag == 'me-apps-8'")==1;s=s.replace("tag == 'me-apps-8'","tag == 'me-apps-10'").replace('Me8-qualified-','Me10-qualified-').replace("'CPU':'Cx486DLC40 control'","'CPU':'Am386DX40 trial'")
  anchor="expected = bytes.fromhex(";assert s.count(anchor)==1
  s=s.replace(anchor,"from fingerprint_memo import wrap\nfingerprint = wrap(fingerprint, next(n for n in ast.parse(Path(__file__).read_text()).body if isinstance(n,ast.FunctionDef) and n.name=='fingerprint'))\n\n"+anchor)
  s=s.replace('import sys, struct, re','import sys, struct, re, ast')
 else:
  s=s.replace('me-apps-9','me-apps-10').replace('Me9-','Me10-').replace('28ffbfc002255206c5ab3a71abba01c7','422b1d819165bca5d22f0be982f1cd73')
  lines=s.splitlines(keepends=True);spots=[i for i,l in enumerate(lines) if 'exec(compile(ast.Module' in l];assert len(spots)==1
  lines.insert(spots[0]+1,'from fingerprint_memo import wrap\nfingerprint=wrap(fingerprint,fn)\n');s=''.join(lines)
  if name in ['qualify_init_boundary_r5.py','qualify_lifecycle_r5.py']:
   old="r['fs_base']==0x815ae3f4 and r['cr3']==0x59f000";assert s.count(old)==1;s=s.replace(old,"r['fs_base']==native_id['FS_base'] and r['cr3']==native_id['CR3']")
   marker="for r in s['records']:";assert s.count(marker)==1
   s=s.replace(marker,"native_id=read('integration-round2/Me10-game-native-identity.json');assert native_id['UID']==s['UID']\n"+marker)
 ast.parse(s);dest=root/destination;assert not dest.exists();dest.open('x',encoding='utf-8').write(s)
 rows.append({'parent':name,'parent_SHA256':parent_sha,'output':destination,'SHA256':hashlib.sha256(dest.read_bytes()).hexdigest(),'identity':'Fresh Me10 UID; init/lifecycle require independently qualified native game identity','no_threshold_or_fixup_rule_change':True})
(R/'application-r6-qualifiers-build.json').open('x',encoding='utf-8').write(json.dumps({'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'cache_reader_contract':'Only original words[51:59], immutable PE; each hit returns deep copy;<=1024 patterns','old_sources_preserved':True},indent=2));print('Five fresh-case qualifiers built, AST valid; no old FS/CR3 identity reused.')
