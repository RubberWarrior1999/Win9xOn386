"""Revisit only failed or materially changed modules after source-page correction."""
from pathlib import Path
import sys,json,hashlib,datetime,importlib.util
N=Path(__file__).resolve().parents[1];sys.path.insert(0,str(N/'source'))
from le_readonly_v2 import LE,modules
sp=importlib.util.spec_from_file_location('preserved_root_walker',N/'source/audit_core_le.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
proof=N/'LE-native-page-order-proof.json';assert proof.exists()
comparisons=json.loads((N/'LE-page-model-comparison.json').read_text())['modules'];dest=N/'core-LE-r2';dest.mkdir(exist_ok=True)
allrows=[];changed=[]
for row in comparisons:
 prior=N/'core-LE'/(row['system']+'-'+row['name'].replace('.','_')+'.json')
 if row['logical_model_completed'] and not row.get('changed_fixup_sources'):
  d=json.loads(prior.read_text());allrows.append({'path':str(prior),'sha256':hashlib.sha256(prior.read_bytes()).hexdigest(),
   'system':row['system'],'name':row['name'],'reused_unchanged_source_mapping':True,
   'rooted_instructions':d['rooted_instruction_count'],'special':len(d['special_instructions']),
   'FLAGS_pairs':len(d['local_FLAGS_pairs'])});continue
 raw=Path(row['source']).read_bytes();h=dict(modules(raw))['VMM'] if row['name']=='VMM' else None
 le=LE(raw,h);d={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'system':row['system'],'name':row['name'],
  'source':row['source'],'source_sha256':hashlib.sha256(raw).hexdigest(),
  'native_page_order_proof_sha256':hashlib.sha256(proof.read_bytes()).hexdigest(),
  'supersedes_static_model_only':str(prior),'no_vendor_binary_change':True,**m.audit(le)}
 out=dest/prior.name;assert not out.exists();out.write_text(json.dumps(d,indent=2),encoding='utf-8');changed.append(str(out))
 allrows.append({'path':str(out),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'system':row['system'],'name':row['name'],
  'rooted_instructions':d['rooted_instruction_count'],'special':len(d['special_instructions']),
  'FLAGS_pairs':len(d['local_FLAGS_pairs']),'reused_unchanged_source_mapping':False})
 print(row['system'],row['name'],d['rooted_instruction_count'],flush=True)
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'qualified_modules':allrows,
 'revisited_modules':changed,'summary':{'modules':len(allrows),'reused_without_rerun':len(allrows)-len(changed),
 'revisited_after_actual_mapping_change':len(changed),'rooted_instructions':sum(x['rooted_instructions'] for x in allrows),
 'special_sites':sum(x['special'] for x in allrows),'local_FLAGS_pairs':sum(x['FLAGS_pairs'] for x in allrows)},
 'scope':'DDB/direct/initial-cell static evidence. Global indirect closure and dynamic frequency remain separate obligations.',
 'new_binary_admissions':0,'Windows_or_ISO_modified':False}
(N/'core-LE-qualified-index.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out['summary']))
