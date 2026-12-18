from pathlib import Path
import json,gzip,collections,struct
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts'
case=B/'generated-block-retired/original-am386';copies=[json.loads(x) for x in gzip.open(case/'code-copy-references.jsonl.gz','rt')];objects=json.loads((case/'generated-objects.json').read_text())['objects'];overlaps=json.loads((O/'copy-code-lifetime-overlaps.json').read_text())['rows']
index={c['index']:c for c in copies};rows=[]
for r in overlaps:
    c=index[r['copy']];b=objects[r['object']];a=b['first_entry'];ctx=c['context'];samepage=((b['base']+r['source'])>>12)==((b['base']+b['entry'])>>12)
    rows.append({**r,'generation_ms':b['bridge'][31],'copy_ms':ctx[31],'generation_CR3':a[11],'copy_CR3':ctx[11],'same_CR3':a[11]==ctx[11],'same_code_virtual_page':samepage,'code_entry_PTE':a[41],'copy_source_PTE':ctx[45],'same_physical_frame_if_same_virtual_page':(a[41]&0xfffff000)==(ctx[45]&0xfffff000) if samepage else None,'source_selector':ctx[12],'source_limit':ctx[14],'source_PDE':ctx[43],'source_PTE':ctx[45],'destination_PDE':ctx[47],'destination_PTE':ctx[49]})
summary={'generated_objects_by_phase':dict(collections.Counter(b['phase'] for b in objects)),'copied_object19_reads_by_phase':dict(collections.Counter(r['copy_phase'] for r in rows)),'copies_after_last_generated_entry':sum(r['copy_serial']>objects[-1]['bridge'][63] for r in rows),'last_generation_phase':objects[-1]['phase'],'last_generation_ms':objects[-1]['bridge'][31],'matching_prefixes_and_executed_overlap_by_length':dict(collections.Counter(r['length'] for r in rows if r['executed_overlap_and_same_prefix'])),'same_virtual_page_reads_changed_physical_frame':sum(r['same_code_virtual_page'] and not r['same_physical_frame_if_same_virtual_page'] for r in rows),'same_CR3':sum(r['same_CR3'] for r in rows),'source_selectors':dict(collections.Counter(hex(r['source_selector']) for r in rows)),'source_PTE_frames':dict(collections.Counter(hex(r['source_PTE']&0xfffff000) for r in rows)),'destination_PTE_frames':dict(collections.Counter(hex(r['destination_PTE']&0xfffff000) for r in rows))}
(O/'copy-lifetime-page-provenance.json').write_text(json.dumps({'summary':summary,'rows':rows},indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2),flush=True)
for r in [x for x in rows if x['executed_overlap_and_same_prefix']][:4]:print('MATCH',r,flush=True)
aliases=[]
for b in objects:
    for name,k in [('DS',13),('ES',16),('SS',19)]:
        c=b['first_entry'];base=c[k];limit=c[k+1];lo=b['base'];hi=lo+b['length']
        if base<hi and lo<base+limit+1:aliases.append({'object':b['index'],'phase':b['phase'],'segment':name,'base':base,'limit':limit,'code_base':lo,'ESI':c[28],'EDI':c[29]})
print('Data/code segment range overlaps',len(aliases),aliases[:8],flush=True)
print('Object321 first_entry',objects[321]['first_entry'][:34],flush=True)
