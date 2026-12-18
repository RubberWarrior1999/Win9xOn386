"""Normalize JSON representation before comparing an in-memory audit to JSON.
Reuse the13 completed audits, not a second CFG or machine run.
"""
from pathlib import Path
import json,hashlib,zlib,datetime,os
N=Path(__file__).resolve().parents[1]
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(v):return json.loads(json.dumps(v))
oldindex=json.loads((N/'core-LE-qualified-index.json').read_text())
newindex=json.loads((N/'core-LE-v3-qualified-index.json').read_text())
impact=json.loads((N/'LE-v3-CFG-impact-qualification.json').read_text())
rows=[];qualified=[];archive=[]
keys=['DDB','objects','internal_fixup_sources','equivalent_cross_page_duplicate_sources','rooted_instruction_count',
 'budget_exhausted','roots','special_instructions','inline_services','indirect_and_direct_transfers','code_read_operands',
 'local_FLAGS_pairs','Win32_service_table_scope','unresolved_transfers','global_indirect_entry_closure','normal_service_roots_are_not_runtime_frequencies']
for original in oldindex['qualified_modules']:
 key=(original['system'],original['name']);updated=next(r for r in newindex['qualified_modules'] if (r['system'],r['name'])==key)
 evidence=next(r for r in impact['modules'] if (r['system'],r['name'])==key)
 row={'system':key[0],'name':key[1]};choice=dict(original)
 if evidence.get('CFG_reused_without_replay'):
  row['classification']='all_object_bytes_and_fixups_identical'
 else:
  a=json.loads(Path(original['path']).read_text());p=Path(updated['path']);b=json.loads(p.read_text())
  diffs=[k for k in keys if norm(a[k])!=norm(b[k])]
  row.update(canonical_difference_fields=diffs,changed_byte_overlaps=evidence['decoded_instruction_overlaps'],
   fixup_source_overlaps=evidence['fixup_source_overlaps'])
  if not diffs and not row['changed_byte_overlaps'] and not row['fixup_source_overlaps']:
   row['classification']='byte_model_changed_only_outside_decoded_witnesses; canonical_audit_identical'
   archive.append(p)
  else:
   assert key[1]=='ifsmgr.vxd' and diffs==['inline_services'],(key,diffs)
   changes=[]
   for x,y in zip(a['inline_services'],b['inline_services']):
    if x!=y:changes.append({'old':x,'native_corrected':y})
   assert len(changes)==1
   row.update(classification='inline_service_data_high_byte_corrected',corrections=changes)
   choice=dict(updated)
 choice['reader_revision3_qualification']='LE-v3-reconciliation.json';qualified.append(choice);rows.append(row)
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'unchanged_full_byte_models':sum(r['classification']=='all_object_bytes_and_fixups_identical' for r in rows),
 'changed_models_with_identical_decoded_witnesses':sum(r['classification'].startswith('byte_model_changed_only') for r in rows),
 'genuine_inline_service_corrections':sum(r['classification']=='inline_service_data_high_byte_corrected' for r in rows),
 'comparison_preflight_negative':'The first impact classifier compared Python tuples directly with JSON lists. This created false differences in DDB/transfers/read metadata. Canonical JSON comparison resolves them; three IFSMGR inline DWORD corrections are genuine.',
 'no_CFG_or_machine_test_repeated':True,'new_binary_admissions':0,'Windows_or_ISO_modified':False}
# Closed, redundant derived reports are compressed losslessly, not discarded.
# Old index aliases are resolvable through this manifest; original stock/input
# reports and the3 genuine corrected reports remain unchanged.
store=N/'LE-v3-reused-reports.zlibpack';assert not store.exists();manifest=[]
with store.open('xb') as f:
 for path in archive:
  path=path.resolve();assert path.is_relative_to((N/'core-LE-r3').resolve()) and path.suffix=='.json'
  raw=path.read_bytes();packed=zlib.compress(raw,9);assert zlib.decompress(packed)==raw
  manifest.append({'old_path':str(path),'offset':f.tell(),'compressed_bytes':len(packed),'bytes':len(raw),'SHA256':sha(raw)})
  f.write(packed)
 f.flush();os.fsync(f.fileno())
with store.open('rb') as f:
 for r in manifest:
  f.seek(r['offset']);raw=zlib.decompress(f.read(r['compressed_bytes']));assert sha(raw)==r['SHA256'] and len(raw)==r['bytes']
  assert Path(r['old_path']).read_bytes()==raw
for r in manifest:
 path=Path(r['old_path']).resolve();assert path.is_relative_to((N/'core-LE-r3').resolve());path.unlink()
archive_meta={'store':str(store),'store_SHA256':sha(store.read_bytes()),'files':manifest,
 'uncompressed_bytes':sum(r['bytes'] for r in manifest),'compressed_bytes':store.stat().st_size,
 'every_byte_verified_before_raw_report_release':True,'no_original_or_unique_evidence_lost':True}
(N/'LE-v3-reused-report-archive.json').write_text(json.dumps(archive_meta,indent=2),encoding='utf-8')
result['derived_report_archive']='LE-v3-reused-report-archive.json'
(N/'LE-v3-reconciliation.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
newindex.update(qualified_modules=qualified,qualification='LE-v3-reconciliation.json',
 semantic_changes='Three IFSMGR inline service DWORD high bytes corrected from non-image trailer bytes to native zero-fill; all other decoded witnesses retained.',
 incorrect_tuple_comparison_index_preserved_as_negative='core-LE-v3-qualified-index.json')
(N/'core-LE-v3-qualified-index-r2.json').write_text(json.dumps(newindex,indent=2),encoding='utf-8')
print(json.dumps({'unchanged_models':result['unchanged_full_byte_models'],'witnesses_reused':result['changed_models_with_identical_decoded_witnesses'],
 'genuine_service_corrections':result['genuine_inline_service_corrections'],'archived_reports':len(manifest),
 'raw_report_bytes':archive_meta['uncompressed_bytes'],'compressed_bytes':archive_meta['compressed_bytes']}))
