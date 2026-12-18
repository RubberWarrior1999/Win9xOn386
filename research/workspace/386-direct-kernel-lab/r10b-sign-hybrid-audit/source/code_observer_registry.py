"""Hash-bound read/copy references for module/space auditors in all projects."""
from pathlib import Path
import json
O=Path(__file__).resolve().parent.parent
def build():
    inventory=json.loads((O/'graphics-template-inventory.json').read_text());modules=[]
    for m in inventory['modules']:
        refs=[];unresolved=[]
        for f in m['findings']:
            kind=f['category']
            if kind in ['rooted_absolute_code_read','rooted_CS_relative_code_read']:
                refs.append({'type':'code_read','area':f.get('target_area',f['area']),'start':f['start'],'end':f['end'],'consumer_area':f['area'],'consumer_instruction':f['offset'],'evidence_level':'Entry/export-rooted static read; segment, indirect entry and instruction/data classification still require target-specific review.','protected_until_certified':True})
            elif kind=='packed_recipe_table_candidate':
                refs.append({'type':'unknown_data_reference','area':f['area'],'start':f['start'],'end':f['end'],'meaning':'Candidate descriptor table, not a certified generator','protected_until_classified':True})
                refs.extend({'type':'unknown_data_reference','area':f['area'],'start':r['source'],'end':r['source']+r['length'],'meaning':'Possible copied instruction bytes; structural match only','protected_until_classified':True} for r in f['entries'])
            elif kind=='PE_VA_length_pair_candidate':refs.append({'type':'unknown_data_reference','area':f['source_area'],'start':f['start'],'end':f['end'],'meaning':'Possible VA/length pair, not generator proof','protected_until_classified':True})
            elif kind=='rooted_rep_copy_consumer':unresolved.append({'area':f['area'],'instruction':f['offset'],'kind':'indirect_or_unclosed_copy_source','producer_hints':f['producer_hints']})
        modules.append({'module_sha256':m['sha256'],'name':m['name'],'paths':m['paths'],'coordinate_system':'NE segment offsets' if m['format']=='NE' else 'PE preferred virtual addresses, NOT file offsets or RVAs','references':refs,'unclosed_copy_consumers':unresolved,'global_read_copy_closure':False,'new_certified_generators':0})
    for system in ['98fe','98se','me']:
        cert=json.loads((O/'template-safe-modules'/system/'read-certificate.json').read_text());readmap=O/f'all-copy-observers-{system}.json'
        if not readmap.exists():continue
        digests=[cert['original_module_sha256']]
        verification=O/'template-constructor-rebuild-verification.json'
        if verification.exists():
            v=json.loads(verification.read_text());digests += [r['after'] for r in v['private_outputs'] if Path(r['path']).name.lower()=='dibeng.dll' and Path(r['path']).parent.name==system and r['identical']]
        refs=json.loads(readmap.read_text())['references']
        for digest in digests:
            item=next((m for m in modules if m['module_sha256']==digest),None)
            if item is None:
                item={'module_sha256':digest,'name':'DIBENG.DLL','paths':[],'coordinate_system':'NE segment offsets','references':[],'unclosed_copy_consumers':[],'global_read_copy_closure':False,'new_certified_generators':0};modules.append(item)
            item['references'] += [{'type':'copy_source','area':r['segment'],'start':r['start'],'end':r['end'],'evidence_level':'Runtime source-copy witness in FE; byte-identical segment/fixup-table transfer is a conservative veto in other systems, not runtime proof.','protected_until_certified':True,'source_map':str(readmap)} for r in refs]
            item['references'].append({'type':'copy_destination','area':19,'start':0,'end':0x3138,'evidence_level':'Owned mutable generated code/data object; executable alias observed in FE.','protected_until_certified':True})
    out={'category':'code_byte_observers','modules':modules,'protected_DIBENG_template_maps':['template-maps/98fe-DIBENG.json','template-maps/98se-DIBENG.json','template-maps/me-DIBENG.json'],'all_DIBENG_copy_observer_maps':['all-copy-observers-98fe.json','all-copy-observers-98se.json','all-copy-observers-me.json'],'code_read_and_copy_references_are_space_owners':True,'incomplete_reference_closure_never_authorizes_reuse':True,'other_projects_modified':False,'notes':['Static matches have deliberately weaker evidence than actual DIBENG copies.','Coordinates and module hashes must match before applying a veto.','Normal module loading is not automatically classified as dynamic code generation.']}
    (O/'code-byte-observer-registry.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print('Built observer registry for',len(modules),'module variants',flush=True)
    return out

def audit_region(module_sha256,area,start,end,read_copy_closure=False,registry=None):
    registry=registry or json.loads((O/'code-byte-observer-registry.json').read_text());m=next((x for x in registry['modules'] if x['module_sha256']==module_sha256),None)
    hits=[] if m is None else [r for r in m['references'] if r['area']==area and start<r['end'] and r['start']<end]
    return {'free_under_read_copy_contract':bool(read_copy_closure and not hits),'blocking_references':hits,'closure_missing':not read_copy_closure,'unknown_module_does_not_imply_no_observers':m is None}
if __name__=='__main__':build()
