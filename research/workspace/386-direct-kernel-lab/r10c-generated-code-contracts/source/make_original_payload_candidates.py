"""Private constructor proposal: start from stock NE when veto-only expansion changes no payload."""
from pathlib import Path
import json,hashlib,shutil
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');O=P/'r10c-generated-code-contracts';B=P/'r10b-sign-hybrid-audit'
audit=json.loads((O/'retired-DIBENG-helper-expansion.json').read_text());results=[]
for r in audit['systems']:
    assert r['all_original_segment_payloads_identical'] and r['all_fixup_tables_identical'] and r['NE_entry_table_identical']
    assert all(s['original_flags']==s['private_flags'] for s in r['segments'])
    assert all(s['private_minimum']==s['original_minimum'] for s in r['segments'] if not s['added_tail_bytes'])
    src=Path(r['original']);raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()==r['original_SHA256'];dest=O/'constructor-candidates'/r['system']/'DIBENG.DLL';dest.parent.mkdir(parents=True,exist_ok=True)
    if dest.exists():assert dest.read_bytes()==raw
    else:dest.write_bytes(raw)
    results.append({'system':r['system'],'candidate':str(dest),'SHA256':r['original_SHA256'],'byte_exact_stock_module':True,'native486_and_original386_recipe_routes':True,'future_recipe_superoptimization_applied':False,'avoided_R3_tail_bytes':sum(s['added_tail_bytes'] for s in r['segments']),'avoided_fastload_cache_growth':r['fastload_cache_growth'],'avoided_file_growth':r['file_growth'],'runtime_validation':'FE stock module covered by original corrected runs; new passive trace pending.' if r['system']=='98fe' else 'Structural only; no new Windows runtime claim.','private_candidate_only':True,'global_unreachable_tail_certificate':False})
(O/'constructor-candidates.json').write_text(json.dumps({'candidates':results,'ISO_or_installed_disk_changed':False,'method':'Whole stock-file selection, not unproved in-place compaction or reusing inactive helper space.','active_code_cycle_saving_claim':0,'do_not_mix_with_unvalidated_ISO_promotion':True},indent=2),encoding='utf-8');print('Created three byte-exact stock constructor candidates; prior versions and ISOs untouched',flush=True)
