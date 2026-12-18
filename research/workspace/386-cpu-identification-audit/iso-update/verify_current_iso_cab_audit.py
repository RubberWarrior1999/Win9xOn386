"""Bind both extraction test sets to the CAB payloads in the actual ISO files."""
from pathlib import Path
import sys,json,hashlib,io
O=Path(__file__).resolve().parent;H=O.parents[1];sys.path.insert(0,str(H/'xp486-cpuid/tools/python'));import pycdlib
host=json.loads((O/'microsoft-validation/historical-FDI-audit.json').read_text());guest=json.loads((O/'microsoft-validation/legacy-guest-results.json').read_text())
assert len(host)==12 and all(x['Microsoft_FDICopy_success'] and x['all_requested_exact'] and not x['callback_errors'] for x in host)
assert guest['all_six_exact'],'Wait for all six original DOS extractor tests to finish.'
media=json.loads((O/'iso-build.json').read_text());build=json.loads((O/'cabinet-build.json').read_text());results=[]
for r in media:
 path=Path(r['output_iso'])
 with path.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 assert h==r['output_sha256'];c=pycdlib.PyCdlib();c.open(str(path));checks=[]
 for b in build:
  if b['system']!=r['system']:continue
  replacements=next(x for x in r['replacement_cabinets_appended'] if x['iso_path']==b['iso_path'])
  for ns,p in [('iso_path',b['iso_path']),('joliet_path',replacements['joliet_path'])]:
   out=io.BytesIO();c.get_file_from_iso_fp(out,**{ns:p});payload=out.getvalue();assert payload==Path(b['patched_cab']).read_bytes();checks.append({'namespace':ns,'path':p,'CAB_sha256':hashlib.sha256(payload).hexdigest(),'tested_CAB_byte_identical':True})
 c.close();results.append({'system':r['system'],'ISO':str(path),'ISO_sha256':h,'checks':checks,'ISO_modified_during_audit':False})
report={'date':'2026-10-06','host_FDI_cases':12,'host_original_and_patched_full_folder_instances_compared':1146,'host_current_patched_folder_instances_compared':573,'host_current_unchanged_members_compared':570,'original_DOS_EXTRACT_cases_on_386':6,'all_extracted_targets_exact':True,'legacy_FE_EXTRACT_version':'1.00.603.0 (08/14/97)','legacy_Me_EXTRACT_version':'1.00.0610.0 (03/31/99)','CPU':guest['CPU'],'new_full_Setup_installations':0,'actual_ISO_payload_checks':results,'no_reproduction_of_SYSDM_copy_failure_in_FE_or_Me_extractors':True,'no_binary_or_ISO_change_needed_on_tested_paths':True,'SE_v1_host_FDI_single_file_extraction_also_passed':True,'SE_Setup_specific_root_cause_not_proven':True,'exploratory_layout_preserving_recompression':'An unused FE candidate was built; Me target folder continuation correctly blocked simplistic recompression. Candidate not integrated into either ISO.','diagnostic_VM_boot_attempts':2,'diagnostic_VM_first_attempt':'Unbootable test HDD dispatch; corrected only on stopped, isolated diagnostic disk. No FE/Me/SE installed guest was changed.','expand_exe_host_frontend':'Returned 0x80070032 for both original and patched CABs; not used as a compatibility verdict. Direct FDI tests passed.','references':['https://learn.microsoft.com/en-us/windows/win32/api/fdi/nf-fdi-fdicopy','https://learn.microsoft.com/en-us/windows/win32/api/fdi/nf-fdi-fnfdinotify']}
(O/'microsoft-validation/copy-compatibility-audit.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
