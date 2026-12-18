"""Reaudit only the13 changed byte models; retain32 identical-module CFGs."""
from pathlib import Path
import sys,json,hashlib,datetime,importlib.util
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from le_readonly_v2 import LE as Old,modules
from le_readonly_v3 import LE as New
sp=importlib.util.spec_from_file_location('preserved_LE_CFG_for_last_page',N/'source/audit_core_le.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
index=json.loads((N/'core-LE-qualified-index.json').read_text());impact=json.loads((N/'LE-reader-v3-impact.json').read_text())
def digest(b):return hashlib.sha256(b).hexdigest()
def canonical(r):return digest(json.dumps(r,sort_keys=True,separators=(',',':')).encode())
rows=[];newindex=[];OUT=N/'core-LE-r3';OUT.mkdir(exist_ok=True)
for entry in index['qualified_modules']:
 i=next(r for r in impact['modules'] if r['system']==entry['system'] and r['name']==entry['name'])
 oldreport=json.loads(Path(entry['path']).read_text());row={'system':entry['system'],'name':entry['name']}
 updated=dict(entry)
 if i['identical_object_bytes_and_fixups']:
  row.update(full_object_bytes_and_fixups_identical=True,CFG_reused_without_replay=True)
 else:
  raw=Path(oldreport['source']).read_bytes();h=dict(modules(raw))['VMM'] if entry['name']=='VMM' else None
  a=Old(raw,h);b=New(raw,h);changed={(o,at) for o,data in a.buffers.items() for at,(x,y) in enumerate(zip(data,b.buffers[o])) if x!=y}
  captured={}
  def capture(frame,event,arg):
   if frame.f_code is m.audit.__code__ and event=='return':captured.update(frame.f_locals)
  sys.setprofile(capture)
  try:new=m.audit(b)
  finally:sys.setprofile(None)
  owners=[]
  for (o,pc),ins in captured['seen'].items():
   affected=[(oo,at) for oo,at in changed if oo==o and pc<=at<pc+ins['size']]
   if affected:owners.append({'object':o,'offset':pc,'instruction':ins,'changed_bytes':affected})
  source_overlaps=[r for r in b.records if any((r['source'][0],r['source'][1]+j) in changed for j in range(r['width']))]
  diffs=[k for k,v in new.items() if oldreport.get(k)!=v]
  old_subset={k:oldreport.get(k) for k in new}
  row.update(changed_bytes=sorted(changed),decoded_instruction_overlaps=owners,fixup_source_overlaps=source_overlaps,
   all_audit_result_fields_equal=not diffs,different_result_fields=diffs,
   old_semantic_report_SHA256=canonical(old_subset),new_semantic_report_SHA256=canonical(new),
   global_code_read_alias_closure_not_inferred=True)
  if not diffs and not owners and not source_overlaps:
   row['old_CFG_witnesses_requalified_with_new_byte_model']=True
  else:
   record={k:v for k,v in oldreport.items() if k not in new};record.update(new);record.update(reader_revision=3,last_page_padding_review_required=True)
   path=OUT/(entry['system']+'-'+entry['name'].replace('.','_')+'.json');path.write_text(json.dumps(record,indent=2),encoding='utf-8')
   updated.update(path=str(path),sha256=digest(path.read_bytes()),rooted_instructions=new['rooted_instruction_count'],special=len(new['special_instructions']),FLAGS_pairs=len(new['local_FLAGS_pairs']))
 rows.append(row);updated['LE_v3_qualification']='LE-v3-CFG-impact-qualification.json';newindex.append(updated)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'unmodified_byte_models_reused':sum(r.get('CFG_reused_without_replay',False) for r in rows),
 'changed_models_requalified_without_witness_changes':sum(r.get('old_CFG_witnesses_requalified_with_new_byte_model',False) for r in rows),
 'changed_models_requiring_review':sum(bool(r.get('different_result_fields')) or bool(r.get('decoded_instruction_overlaps')) or bool(r.get('fixup_source_overlaps')) for r in rows),
 'native_last_page_proof':'LE-native-last-page-proof.json','old_reports_preserved':True,'new_binary_admissions':0}
(N/'LE-v3-CFG-impact-qualification.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
qualified={'UTC':out['UTC'],'qualified_modules':newindex,'reader_source':str(N/'source/le_readonly_v3.py'),
 'reader_SHA256':digest((N/'source/le_readonly_v3.py').read_bytes()),'qualification':'LE-v3-CFG-impact-qualification.json',
 'no_global_indirect_entry_or_dynamic_frequency_claim':True}
(N/'core-LE-v3-qualified-index.json').write_text(json.dumps(qualified,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='modules'}))
