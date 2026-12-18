"""Check bilingual report consistency, local links, counts and package content."""
from pathlib import Path
import json, re, csv, hashlib, zipfile

d=Path(__file__).resolve().parent
j=json.loads((d/'instruction-inventory.json').read_text())
t=j['totals']
assert t['runtime_unsupported_instruction_instances']=={'CMPXCHG':41,'XADD':16,'BSWAP':15}
assert t['runtime_entry_sites']==73 and t['entry_sites_including_installer']==74
assert t['entry_instruction_positions_including_installer']==158
assert t['original_instruction_encodings_changed_including_installer']==156
assert sum(s['recorded_semantic_or_api_cases'] for s in j['stages'])==74280
with (d/'instruction-sites.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
assert len(rows)==73 and sum(int(x['original_instruction_encodings_changed_at_entry']) for x in rows)==155
for name in ['Windows-98-386','Windows-Me-386','Windows-98-SE-386']:
    en=(d/(name+'-EN.md')).read_text(encoding='utf-8')
    es=(d/(name+'-ES.md')).read_text(encoding='utf-8')
    if name!='Windows-98-SE-386':assert '## Update — 6 October 2026:' in en and '## Actualización — 6 de octubre de 2026:' in es,'Missing current CPU detection update'
    assert 'automatic CPU detection.iso' in en and 'automatic CPU detection.iso' in es
    assert en.count('```')%2==0 and es.count('```')%2==0
    assert set(re.findall(r'\b[0-9a-f]{40,64}\b',en,re.I))==set(re.findall(r'\b[0-9a-f]{40,64}\b',es,re.I))
    assert set(re.findall(r'0x[0-9a-f]+',en,re.I))==set(re.findall(r'0x[0-9a-f]+',es,re.I))
    assert '{{' not in en+es
for p in d.glob('*.md'):
    text=p.read_text(encoding='utf-8')
    assert not re.search(r'\b[A-Z0-9]{5}(?:-[A-Z0-9]{5}){4}\b',text),'Product key shaped string found'
    for target in re.findall(r'\]\(([^)]+)\)',text):
        if target.startswith(('http://','https://')):continue
        assert (d/target).exists(),(p.name,target)
    for line in text.splitlines():
        if line.startswith('|'):assert line.endswith('|'),(p.name,line)
records=json.loads((d/'source-evidence-sha256.json').read_text())
for record in records:
    p=d.parent/record['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],p

update=json.loads((d/'detection-improvement-inventory.json').read_text())
assert update['windows_98_fe']['new_modified_instructions']==2
assert update['windows_98_fe']['CPU_name_tests']==16
assert update['windows_me']['new_detection_cases']==61
assert update['windows_me']['historical_plus_detection_changed_original_encodings_including_installer']==158
assert update['windows_me']['historical_plus_detection_entry_sites_including_installer']==76
assert sum(x['unchanged_members_extracted_and_compared'] for x in update['cabinet_verification'])==570
update_records=json.loads((d/'detection-source-evidence-sha256.json').read_text())
for record in update_records:
    p=d.parent/record['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256'],p
for row in update['media']:
    iso=Path(row['output_iso'])
    with iso.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==row['output_sha256']
    assert row['original_preserved'] and not row['new_full_installation_tested']

se=json.loads((d/'SE-patch-build.json').read_text())
assert se['modified_original_instructions']==3 and se['instruction_instances']==3 and se['changed_binary_bytes']==5 and se['added_instructions']==0
assert se['VMM32_unmodified'] and se['no_manual_Identifier']
assert json.loads((d/'SE-tests.json').read_text())['passed']==50
sc=json.loads((d/'SE-cabinet-verification.json').read_text());assert sum(r['members_verified'] for r in sc)==319 and sum(r['other_original_members_identical'] for r in sc)==315
si=json.loads((d/'SE-iso-build.json').read_text())
for p,expected in [(Path(si['source_iso']),si['source_sha256']),(Path(si['output_iso']),si['output_sha256'])]:
    with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==expected
se_records=json.loads((d/'SE-source-evidence-sha256.json').read_text())
for record in se_records:assert hashlib.sha256(Path(record['path']).read_bytes()).hexdigest()==record['sha256']
copy_audit=json.loads((d/'copy-compatibility-audit.json').read_text());assert copy_audit['host_FDI_cases']==12 and copy_audit['original_DOS_EXTRACT_cases_on_386']==6 and copy_audit['all_extracted_targets_exact']
legacy=json.loads((d/'DOS-386-extraction-tests.json').read_text());assert legacy['done'] and legacy['all_six_exact'] and all(x['exact_match'] for x in legacy['cases'])
host_fdi=json.loads((d/'Microsoft-FDI-extraction-tests.json').read_text());assert len(host_fdi)==12 and all(x['Microsoft_FDICopy_success'] and x['all_requested_exact'] for x in host_fdi)
copy_sources=json.loads((d/'copy-audit-source-sha256.json').read_text())
for row in copy_sources:assert hashlib.sha256(Path(row['path']).read_bytes()).hexdigest()==row['sha256']
identity_audit=json.loads((d/'setup-identity-audit.json').read_text())
assert all(not any(r['literal_prefill_matches']) and not any(f['in_Setup_directory'] for f in r['answer_files']) for r in identity_audit['ISOs'])
interactive_boots=json.loads((d/'interactive-boot-media.json').read_text());assert len(interactive_boots)==3
for r in interactive_boots:
 assert r['name_blank'] and r['organization_blank'] and r['NameAndOrg_Display']==1 and r['Express']==0 and not r['product_key_present']
 assert hashlib.sha256(Path(r['output_boot_image']).read_bytes()).hexdigest()==r['sha256']
identity_sources=json.loads((d/'setup-identity-source-sha256.json').read_text())
for r in identity_sources:assert hashlib.sha256(Path(r['path']).read_bytes()).hexdigest()==r['sha256']
sv2=json.loads((d/'SE-iso-build-v2.json').read_text())
with Path(sv2['output_iso']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==sv2['output_sha256']
assert sv2['El_Torito_boot_image_and_parameters_identical'] and sv2['binary_patch_unchanged']
assert all(x['old_files_compared']==3533 and x['new_files']==1 and x['original_CABs_byte_identical'] for x in sv2['trees'])

runtime_sources=[]
if (d/'SE-runtime-status.json').exists():
 sx=json.loads((d/'SE-MSXML-patch.json').read_text())
 sj=json.loads((d/'SE-MSJAVA-patch.json').read_text())
 sb=json.loads((d/'SE-registration-helper-build.json').read_text())
 sg=json.loads((d/'SE-MSXML-guest-S_OK.json').read_text())
 assert sx['abi_tests']==1304 and len(sx['helpers'])==2
 assert sj['exchange_semantic_cases']==8256 and sj['rva']=='0x1448'
 assert sb['flow_tests']==46 and 'Explorer shell retained' in sb['startup']
 assert len(sb['java_namespaces_verified'])==7
 sd=json.loads((d/'SE-data-runtime-patches.json').read_text())
 sa=json.loads((d/'SE-data-runtime-applied.json').read_text())
 assert len(sd)==7 and sum(r['unsupported_cmpxchg_instances'] for r in sd)==22
 assert sum(r['semantic_cases'] for r in sd)==22528
 assert sa['exclusive_access'] and len(sa['files'])==7 and all(r['readback_verified'] for r in sa['files'])
 assert sg['MSXML_registered_S_OK'] and sg['completed_successfully']
 runtime_sources=json.loads((d/'SE-runtime-source-sha256.json').read_text())
 for r in runtime_sources:assert hashlib.sha256(Path(r['path']).read_bytes()).hexdigest()==r['sha256']
 if (d/'SE-complete-ISO-v3.json').exists():
  sm=json.loads((d/'SE-complete-ISO-v3.json').read_text());sf=json.loads((d/'SE-complete-host-FDI.json').read_text())
  with Path(sm['output_iso']).open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==sm['output_sha256']
  assert sm['runtime_DLLs']==9 and sm['replacement_CABs']==9 and sm['original_CFFILE_tables_preserved']
  assert sf['all_members_exact'] and sf['unchanged_member_instances']==523
  assert all(t['original_files_compared']==3533 for t in sm['trees'])
  if sm['DOS_EXTRACT_on_386_verified']:
   sl=json.loads((d/'SE-complete-DOS-extraction.json').read_text())
   assert sl['all_thirteen_exact'] and len(sl['cases'])==13 and sl['ISO_sha256']==sm['output_sha256']

docs=[]
for p in sorted(d.iterdir()):
    if p.is_file() and p.name!='verification.json':docs.append({'name':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
result={'bilingual_reports':4,'historical_runtime_sites':73,'incompatible_instances':72,'historical_changed_original_encodings_including_installer':156,'historical_original_positions_in_entry_ranges_including_installer':158,'historical_recorded_runtime_cases':74280,'current_Me_entry_sites_including_installer':76,'current_Me_changed_original_encodings_including_installer':158,'current_Me_original_positions_in_entry_ranges_including_installer':160,'new_Me_detection_cases':61,'new_FE_naming_cases':16,'unmodified_CAB_members_compared':570,'source_hashes_rechecked':len(records)+len(update_records),'ISO_output_hashes_rechecked':2,'local_links_valid':True,'product_keys_omitted':True,'documents':docs}
result.update({'bilingual_reports':6,'SE_modified_original_instructions':3,'SE_changed_binary_bytes':5,'SE_isolated_cases':50,'SE_CAB_members_compared':319,'SE_original_and_output_ISO_hashes_rechecked':True})
result.update({'SE_v2_ISO_hash_rechecked':True,'SE_v2_original_CABs_preserved':True,'SE_v2_copy_recovery_verified':sv2['real_Setup_recovery_verified'],'SE_v2_patched_SYSDM_copy_verified':sv2['real_Setup_patched_SYSDM_copy_verified']})
result.update({'FE_Me_host_FDI_cases':12,'FE_Me_original_DOS_EXTRACT_cases_on_386':6,'FE_Me_legacy_extraction_exact':True,'copy_audit_source_hashes_rechecked':len(copy_sources)})
result['source_hashes_rechecked']=len(records)+len(update_records)+len(se_records)+len(copy_sources)+len(identity_sources)
result.update({'startup_floppies_with_blank_identity_fields':3,'identity_defaults_absent_from_current_ISOs':True,'identity_page_live_verified':False})
if runtime_sources:
 result['source_hashes_rechecked']+=len(runtime_sources)
 result.update({'SE_runtime_MSXML_ABI_cases':1304,'SE_runtime_MSJAVA_exchange_cases':8256,'SE_registration_helper_flow_cases':46,'SE_patched_MSXML_guest_S_OK_verified':True,'SE_original_joint_repair_verified':json.loads((d/'SE-original-registration-results.json').read_text())['completed_successfully']})
 result.update({'SE_additional_DLLs':7,'SE_additional_CMPXCHG_instances':22,'SE_additional_semantic_cases':22528,'SE_total_runtime_incompatible_instances':25,'SE_additional_application_readback_verified':True})
 if (d/'SE-complete-ISO-v3.json').exists():
  result.update({'SE_complete_ISO_revision':3,'SE_complete_ISO_SHA256_verified':True,'SE_complete_FDI_unchanged_members_compared':523,'SE_complete_DOS_EXTRACT_on_386_verified':sm['DOS_EXTRACT_on_386_verified'],'SE_complete_fresh_Setup_tested':False})
(d/'verification.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
archive=d.parent/'386-windows-patch-documentation.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for p in sorted(d.iterdir()):
        if p.is_file():z.write(p,arcname=d.name+'/'+p.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len([p for p in d.iterdir() if p.is_file()])
print(json.dumps({'reports':6,'sources_verified':len(records)+len(update_records)+len(se_records)+len(copy_sources),'zip':str(archive),'zip_bytes':archive.stat().st_size,'SE_cases':50,'FE_Me_host_FDI_cases':12,'FE_Me_DOS_386_cases':6,'counts':t},indent=2))
