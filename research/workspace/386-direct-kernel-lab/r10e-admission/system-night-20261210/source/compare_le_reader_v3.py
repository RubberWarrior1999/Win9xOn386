"""Compare qualified45 modules; do not rerun unchanged CFG/tests."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from le_readonly_v2 import LE as Old,modules
from le_readonly_v3 import LE as New
index=json.loads((N/'core-LE-qualified-index.json').read_text());rows=[]
for entry in index['qualified_modules']:
 report=json.loads(Path(entry['path']).read_text());raw=Path(report['source']).read_bytes();h=dict(modules(raw))['VMM'] if entry['name']=='VMM' else None
 old=Old(raw,h)
 try:
  new=New(raw,h);diff=[]
  for o,b in old.buffers.items():
   c=new.buffers[o];assert len(b)==len(c)
   if b!=c:
    offsets=[a for a,(x,y) in enumerate(zip(b,c)) if x!=y]
    diff.append({'object':o,'changed_bytes':len(offsets),'first32_offsets':offsets[:32],
      'old_SHA256':hashlib.sha256(b).hexdigest(),'new_SHA256':hashlib.sha256(c).hexdigest()})
  assert old.fixups==new.fixups
  row={'system':entry['system'],'name':entry['name'],'source_SHA256':report['source_sha256'],
   'changed_objects':diff,'identical_object_bytes_and_fixups':not diff,'new_reader_completed':True,
   'existing_CFG_reused_without_repetition':not diff}
 except (AssertionError,ValueError) as ex:row={'system':entry['system'],'name':entry['name'],'new_reader_completed':False,'error':repr(ex),'old_audit_preserved_not_silently_promoted':True}
 rows.append(row)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'same_modules':sum(r.get('identical_object_bytes_and_fixups',False) for r in rows),
 'changed_modules':sum(bool(r.get('changed_objects')) for r in rows),
 'new_reader_rejections':sum(not r['new_reader_completed'] for r in rows),
 'accepted_tests_rerun':False,'Windows_or_ISO_modified':False}
(N/'LE-reader-v3-impact.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='modules'}))
