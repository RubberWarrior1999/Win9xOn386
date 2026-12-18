"""Compare logical NE payloads before considering removal of vetoed helper expansions."""
from pathlib import Path
import sys,json,hashlib,struct
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';sys.path.insert(0,str(B/'source'))
from ne_fastload import parse
rows=[]
for system in ['98fe','98se','me']:
    repair=json.loads((B/'template-safe-modules'/system/'repair.json').read_text());oldpath=Path(repair['original']);newpath=B/'build-template-safe-ne/native'/system/'dibeng.dll';a=oldpath.read_bytes();b=newpath.read_bytes();na=parse(a);nb=parse(b);segments=[]
    for sa,sb in zip(na['segments'],nb['segments']):
        av=a[sa['file_start']:sa['file_start']+sa['file_body_size']] if sa['file_start'] else b'';bv=b[sb['file_start']:sb['file_start']+sb['file_body_size']] if sb['file_start'] else b''
        af=a[sa['file_start']+sa['file_body_size']:sa['file_end_including_fixups']] if sa['file_start'] else b'';bf=b[sb['file_start']+sb['file_body_size']:sb['file_end_including_fixups']] if sb['file_start'] else b''
        diff=[i for i,(x,y) in enumerate(zip(av,bv)) if x!=y]
        segments.append({'segment':sa['index'],'original_body_bytes':len(av),'private_body_bytes':len(bv),'common_original_body_identical':not diff and len(bv)>=len(av),'different_original_bytes':len(diff),'fixup_tables_identical':af==bf,'original_minimum':sa['minimum_allocation_bytes'],'private_minimum':sb['minimum_allocation_bytes'],'original_flags':sa['flags'],'private_flags':sb['flags'],'added_tail_bytes':max(0,len(bv)-len(av)),'first_differences':diff[:12]})
    def export_bytes(raw,n):
        h=n['NE_offset'];off,nbytes=struct.unpack_from('<HH',raw,h+4);return raw[h+off:h+off+nbytes]
    old5=na['segments'][4];new5=nb['segments'][4];tail=b[new5['file_start']+old5['file_body_size']:new5['file_start']+new5['file_body_size']]
    rows.append({'system':system,'original':str(oldpath),'original_SHA256':hashlib.sha256(a).hexdigest(),'canonical_private':str(newpath),'private_SHA256':hashlib.sha256(b).hexdigest(),'original_file_bytes':len(a),'private_file_bytes':len(b),'file_growth':len(b)-len(a),'original_fastload_bytes':na['fastload_length'],'private_fastload_bytes':nb['fastload_length'],'fastload_cache_growth':nb['fastload_length']-na['fastload_length'],'NE_entry_table_identical':export_bytes(a,na)==export_bytes(b,nb),'all_original_segment_payloads_identical':all(r['common_original_body_identical'] for r in segments),'all_fixup_tables_identical':all(r['fixup_tables_identical'] for r in segments),'segments':segments,'segment5_extra_tail_SHA256':hashlib.sha256(tail).hexdigest(),'replacement_option':'Retain the complete stock DIBENG, whose built-in386 recipe route is already present, instead of expanded veto-only R3 DIBENG.','global_indirect_reference_unreachability_proved':False,'new_private_candidate_or_ISO_installed':False})
report={'systems':rows,'native_BSWAP_and_386_original_recipes_unchanged_by_stock_option':True,'FE_original_module_has_existing_corrected_matrix_evidence':True,'SE_Me_new_runtime_validation':False,'assessment':'Logical payload comparison quantifies redundant expansion; it is not a global proof that arbitrary original segment-limit queries or external patched callers ignore the enlarged tail. Preserve prior revisions and validate a future release dependency graph before promotion.'}
(O/'retired-DIBENG-helper-expansion.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
for r in rows:print(r['system'],'all original payloads same',r['all_original_segment_payloads_identical'],'all fixups same',r['all_fixup_tables_identical'],'tail',sum(s['added_tail_bytes'] for s in r['segments']),'cache growth',r['fastload_cache_growth'],'file growth',r['file_growth'],flush=True)
