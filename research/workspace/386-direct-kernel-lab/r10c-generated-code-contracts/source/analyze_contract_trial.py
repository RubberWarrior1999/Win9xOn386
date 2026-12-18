"""Analyze code-buffer first writers, completed bulk stores and generated-page-fault recovery."""
from pathlib import Path
import json,gzip,collections,struct,sys,hashlib
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts';case=O/'windows/original-am386'
sys.path.insert(0,str(B/'source'));from ne_fastload import parse
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'));import capstone as C
result=json.loads((case/'results.json').read_text());contracts=json.loads((case/'buffer-contracts.json').read_text());stores=json.loads((case/'buffer-rep-stores.json').read_text());meta=json.loads((case/'generated-objects.json').read_text());objects=meta['objects'];copies=[json.loads(x) for x in gzip.open(case/'code-copy-references.jsonl.gz','rt')]
assert result['outcome']=='workload_completed' and result['completed_phases']==8 and not any(result['API_errors'])
def instruction(c):
    raw=struct.pack('<8I',*c[51:59]);md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32 if c[4]&0x40 else C.CS_MODE_16);md.detail=True;i=next(md.disasm(raw,c[5],count=1),None)
    return {'CS':c[0],'base':c[1],'offset':c[5],'instruction':i.mnemonic+' '+i.op_str if i else None,'bytes':i.bytes.hex() if i else raw[:4].hex(),'raw32':raw.hex(),'serial':c[63],'ms':c[31]}
frames=json.loads((case/'template-metadata.json').read_text())['stages'];known={r['base']:r['index'] for stage in frames for r in stage['segments'] if r['base']};prep=json.loads((case/'preparation.json').read_text());dib=Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes();ne=parse(dib)
def owner(c):
    seg=known.get(c[1]);raw=struct.pack('<8I',*c[51:59]);off=c[5]
    if seg:
        loaded=case/'post-fixup-stage-1'/f'segment-{seg:02}.bin'
        same=loaded.exists() and loaded.read_bytes()[off:off+32]==raw
        return {'module':'DIBENG.DLL','segment':seg,'loaded_stage_bytes_equal':same,'module_SHA256':hashlib.sha256(dib).hexdigest()}
    return {'module':'unresolved','CSbase':c[1],'requires_mapping':True}
changes=[]
for c in contracts['buffer_changes']:
    p=c['previous'];now=c['current'];b=objects[c['object']];before=bytes.fromhex(c['old_bytes']);after=bytes.fromhex(c['new_bytes']);changed=[b['entry']+j for j,(x,y) in enumerate(zip(before,after)) if x!=y]
    bulk=[s for s in stores['stores'] if s['completed'] and s['before'][63]<=p[63]<=s['after'][63] and s['before'][0]==p[0] and s['before'][1]==p[1] and s['before'][5]==p[5]]
    changes.append({**{k:v for k,v in c.items() if k not in ['previous','current']},'previous_instruction':instruction(p),'current_instruction':instruction(now),'writer_owner':owner(p),'changed_offsets':changed,'matching_completed_REP_store_records':[s['index'] for s in bulk],'first_writer_is_only_a_64byte_window_witness':True})
rep=[]
for s in stores['stores']:
    lo=s['start']-(s['length']-s['unit']) if s['DF'] else s['start'];hi=s['start']+s['unit'] if s['DF'] else s['start']+s['length'];s['write_start']=lo;s['write_end']=hi
    rep.append({'index':s['index'],'object':s['object'],'completed':bool(s['completed']),'range':[lo,hi],'instruction':instruction(s['before']),'owner':owner(s['before']),'DF':s['DF'],'opcode':s['opcode'],'fill_value':s['before'][22]&((1<<(8*s['unit']))-1) if s['opcode'] in (0xaa,0xab) else None})
read_before=[]
for c in copies:
    if c.get('source_segment')!=19:continue
    prior=[b for b in objects if b['base']==c['context'][13] and b['last_copy']<=c['index']];b=prior[-1] if prior else None
    if b is None:continue
    lo=c['source'];hi=lo+c['length'];serial=c['context'][63]
    eligible=[s for s in stores['stores'] if s['completed'] and s['write_start']<=lo and hi<=s['write_end'] and b['bridge'][63]<s['before'][63] and s['after'][63]<serial]
    st=max(eligible,key=lambda s:s['after'][63]) if eligible else None
    read_before.append({'copy':c['index'],'object':b['index'],'source_range':[lo,hi],'covering_completed_store_after_generation':st['index'] if st else None,'store_opcode':st['opcode'] if st else None,'store_after_serial':st['after'][63] if st else None,'read_serial':serial,'reader':instruction(c['context'])})
pf=[]
for f in contracts['PF_buckets']:
    a=f['origin'];b=f['last_resume'];names=['EAX','ECX','EDX','EBX','ESP','EBP','ESI','EDI'];diff=[names[j] for j in range(8) if a[22+j]!=b[22+j]]
    pf.append({'offset':f['off'],'CR2_page':f['page'],'error':f['error'],'faults':f['fault_count'],'matching_site_reentries':f['retry_entries'],'matching_reentries_completed':f['retry_completed'],'matching_reentries_aborted':f['retry_aborted'],'last_pair_GPR_differences':diff,'last_origin':instruction(a),'last_matching_reentry':instruction(b),'last_origin_CR2':a[10],'last_origin_CR3':a[11],'last_reentry_CR3':b[11],'last_origin_flags_low':a[7],'last_reentry_flags_low':b[7],'PF_source_PTE':a[45],'PF_destination_PTE':a[49],'current_source_PTE_at_last_reentry':b[45],'current_destination_PTE_at_last_reentry':b[49]})
retired=sum(json.loads((case/'objects'/f"retirement-{b['index']:04}.json").read_text())['retired'] for b in objects);aborted=sum(json.loads((case/'objects'/f"retirement-{b['index']:04}.json").read_text())['aborted'] for b in objects)
matrix=(case/'matrix-report.bin').read_bytes() if (case/'matrix-report.bin').exists() else None
if matrix is None:
    from vm_support import fat_class
    f=fat_class()(case/'disk.img')
    try:matrix=f.read('R10MATRX.BIN')
    finally:f.close()
    assert matrix;(case/'matrix-report.bin').write_bytes(matrix)
assert len(matrix)==1600 and matrix[:8]==b'R10MTRX\0' and matrix[8:24].hex()==result['run_id']
old=(B/'recipe-corrected/original-am386/matrix-report.bin').read_bytes();equal=matrix[24:]==old[24:];assert equal
summary={'workload_completed_phases':result['completed_phases'],'API_errors':result['API_errors'],'corrected_matrix_pairs_equal_to_prior_original':49 if equal else 0,'generated_objects':len(objects),'first_code_window_changes':len(changes),'buffer_change_drops':contracts['changes_dropped'],'bulk_store_records':len(stores['stores']),'bulk_store_drops':stores['records_dropped'],'bulk_store_pending':stores['pending'],'object19_pixel_copies':len(read_before),'copies_with_complete_post_generation_bulk_write':sum(r['covering_completed_store_after_generation'] is not None for r in read_before),'actual_generated_PF_total':contracts['PF_total'],'PF_buckets':len(pf),'PF_bucket_drops':contracts['PF_buckets_dropped'],'PF_pending_replaced':contracts['PF_pending_replaced'],'PF_pending_at_end':contracts['pending_PF'],'post_opcode_aborted':aborted,'post_opcode_retired':retired,'matching_reentries_completed':sum(r['matching_reentries_completed'] for r in pf),'matching_reentries_aborted':sum(r['matching_reentries_aborted'] for r in pf),'GPR_pairs_differ':sum(bool(r['last_pair_GPR_differences']) for r in pf),'native_or_ISO_patch_installed':False,'same_site_reentry_is_not_assumed_to_be_the_first_return_from_a_handler':True,'window_and_bulk_store_scope_is_not_global_read_write_alias_closure':True}
report={'summary':summary,'first_writers':changes,'bulk_store_interpretation':rep,'write_before_read':read_before,'generated_page_faults':pf}
(O/'runtime-buffer-contract-analysis.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(summary,indent=2),flush=True)
