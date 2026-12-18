"""Add read/copy ownership to existing module-scoped reserved-space maps."""
from pathlib import Path
import json,copy
from template_region_audit import certify_free,REFERENCE_TYPES
O=Path(__file__).resolve().parent.parent;P=O.parent
def references_for(system,module,segment):
    if module.lower()!='dibeng.dll':return []
    path=O/'template-maps'/f'{system}-DIBENG.json'
    if not path.exists():return []
    m=json.loads(path.read_text());refs=[]
    if segment==5:refs=[{**r,'segment':5,'evidence':str(path)} for r in m['typed_references']]
    if segment==19:refs=[{'type':'copy_destination','segment':19,'start':0,'end':0x3138,'evidence':'Owned mutable generator state and generated-code buffer; not disk padding.'},{'type':'control_indirect','segment':19,'start':0x934,'end':0x935,'evidence':'Observed executable alias reached by the DIB5:E5 far return.'}]
    all_reads=O/f'all-copy-observers-{system}.json'
    if all_reads.exists():refs += [r for r in json.loads(all_reads.read_text())['references'] if r['segment']==segment]
    return refs
def certify_reserved_region(region):
    system=region.get('system');module=region.get('module','');segment=region.get('segment')
    refs=references_for(system,module,segment)+region.get('typed_references',[])
    closure=region.get('reference_closure',{})
    proof=certify_free(region['start'],region['end'],refs,closure)
    return {**region,'certified_under_read_copy_policy':bool(region.get('certified',False) and proof['free']),
       'read_copy_space_certificate':proof,'new_reference_policy':'Control, relocations, reads/copies and exception ownership must all be closed in the declared certification scope.'}
def main():
    folder=O/'space-map-template-aware';folder.mkdir(exist_ok=True);count=0
    for source in (P/'r6/space-map-final').glob('*.json'):
        if source.name=='summary.json':continue
        old=json.loads(source.read_text());new=copy.deepcopy(old);module=old.get('module','');system=old.get('system')
        if module.lower()=='dibeng.dll' and system in ['98fe','98se','me']:
            m=json.loads((O/'template-maps'/f'{system}-DIBENG.json').read_text())
            new['dynamic_code_generation_templates']={'source_map':str(O/'template-maps'/f'{system}-DIBENG.json'),'regions':m['regions'],
              'typed_read_and_copy_references':references_for(system,module,5),
              'runtime_destination_owner':{'segment':19,'start':0,'end':0x3138,'reclaimable':False},
              'raw_code_bytes_are_observable_program_data':True}
        new['space_reference_policy']={'required_classes':['control','relocations','reads_and_copies','exceptions'],
          'legacy_control_only_closure_does_not_implicitly_close_reads':True,'previous_map':str(source),'original_map_modified':False}
        (folder/source.name).write_text(json.dumps(new,indent=2),encoding='utf-8');count+=1
    (folder/'summary.json').write_text(json.dumps({'maps':count,'new_category':'dynamic_code_generation_templates','reference_types':sorted(REFERENCE_TYPES),'original_maps_modified':False,'bytes_reused':0},indent=2),encoding='utf-8')
    print('Wrote',count,'private space-map overlays with read/copy ownership',flush=True)
if __name__=='__main__':main()
