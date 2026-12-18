"""Differential source-page interpretation. A successful parse is NOT proof of
the native loader's semantics; keep both hypotheses and their evidence.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from le_readonly import LE,modules
source=(N/'source/le_readonly.py').read_text()
old="""     owners=[]
     for o in self.objects:
      if not o['pages']:continue
      if not o['page']-1<=pg<o['page']-1+o['pages']:continue
      offset=(pg-(o['page']-1))*self.page_size+src
      if 0<=offset and offset+width<=o['size']:
       owners.append((o['object'],offset))"""
new="""     owners=[]
     for o in self.objects:
      for logical in range(o['pages']):
       pm=pt+4*(o['page']-1+logical)
       number=int.from_bytes(b[pm:pm+3],'big');kind=b[pm+3]
       if kind!=0 or number!=pg+1:continue
       offset=logical*self.page_size+src
       if 0<=offset and offset+width<=o['size']:
        owners.append((o['object'],offset))"""
assert source.count(old)==1
ns={'__name__':'physical_page_hypothesis'};exec(compile(source.replace(old,new),'bounded-physical-FPT-hypothesis','exec'),ns)
LEPhysical=ns['LE'];rows=[]
for record in sorted((N/'core-LE').glob('*.json')):
 prior=json.loads(record.read_text());raw=Path(prior['source']).read_bytes()
 h=dict(modules(raw))['VMM'] if prior['name']=='VMM' else None
 row={'system':prior['system'],'name':prior['name'],'source':prior['source'],
  'source_sha256':hashlib.sha256(raw).hexdigest(),'logical_model_completed':prior.get('completed',False)}
 try:
  physical=LEPhysical(raw,h);row.update(physical_model_completed=True,
    physical_DDB=physical.ddb_info(),physical_fixup_count=len(physical.fixups))
  if prior.get('completed'):
   logical=LE(raw,h)
   changed=[]
   for key in logical.fixups.keys()|physical.fixups.keys():
    a=logical.fixups.get(key);b=physical.fixups.get(key)
    f=lambda r:None if r is None else (r['source_type'],r['flags'],r['target'],r['external'],r['additive'])
    if f(a)!=f(b):changed.append({'source':key,'logical':f(a),'physical':f(b)})
   row['changed_fixup_sources']=len(changed);row['first_changed_sources']=changed[:8]
  else:row['logical_error_preserved']=prior.get('error')
 except Exception as exc:row.update(physical_model_completed=False,physical_error=repr(exc))
 rows.append(row)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader_source_sha256':hashlib.sha256((N/'source/le_readonly.py').read_bytes()).hexdigest(),
 'source_replacement_original':old,'source_replacement_hypothesis':new,
 'modules':rows,'summary':{'logical_completed':sum(r['logical_model_completed'] for r in rows),
 'physical_completed':sum(r['physical_model_completed'] for r in rows),
 'both_completed_but_sources_differ':sum(r.get('changed_fixup_sources',0)>0 for r in rows)},
 'admission':'Neither model is promoted solely because all source offsets fit. Need native LE/VxD loader or independent format evidence, not a generalization from LX.',
 'Windows_or_ISO_written':False}
(N/'LE-page-model-comparison.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out['summary']))
for r in rows:
 if not r['physical_model_completed']:print(r['system'],r['name'],r['physical_error'])
