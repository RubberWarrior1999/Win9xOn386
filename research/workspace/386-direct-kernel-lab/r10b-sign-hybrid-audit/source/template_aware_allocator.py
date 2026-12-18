"""The existing integer-placement solver with new data-observation gates."""
from pathlib import Path
import json,copy
from template_space_overlay import references_for,certify_reserved_region
O=Path(__file__).resolve().parent.parent;P=O.parent
legacy=P/'r10-performance-integration/source/resource_allocator.py'
ns={'__file__':str(legacy),'__name__':'readonly_legacy_allocator'}
exec(compile(legacy.read_text().split('def main():')[0],str(legacy),'exec'),ns)
def solve(items,regions):
    safe_items=copy.deepcopy(items);safe_regions=[];quarantine=[]
    for region in regions:
        r=certify_reserved_region(region)
        if not r['certified_under_read_copy_policy']:
            r['certified']=False;quarantine.append({'id':r['id'],'bytes':r['end']-r['start'],'certificate':r['read_copy_space_certificate']})
        safe_regions.append(r)
    for a in safe_items:
        system=a.get('system',a['module_key'].split(':')[0] if ':'in a['module_key'] else '')
        module=a.get('module',a['module_key'].split(':')[-1])
        refs=references_for(system,module,a.get('segment'))
        hits=[r for r in refs if a['start']<r['end'] and r['start']<a['end']]
        if hits:a['functional_gates_passed']=False;a['data_observation_veto']=hits
    result=ns['solve'](safe_items,safe_regions,False)
    return {**result,'regions':safe_regions,'items':safe_items,'quarantined_regions':quarantine,
      'quarantined_bytes':sum(x['bytes'] for x in quarantine),'new_reference_types':['data_read','code_read','copy_source','copy_destination']}
def main():
    toy=dict(id='unsafe',module_key='98fe:dibeng.dll',system='98fe',module='dibeng.dll',segment=5,start=0x3575,end=0x357c,placement_bytes=0,frequency=1,cycles_saved=100,functional_gates_passed=True)
    assert ns['solve']([toy],[],False)['selected']==['unsafe']
    assert not solve([toy],[])['selected']
    item=dict(id='helper',module_key='m',segment=1,start=1,end=2,placement_bytes=4,frequency=1,cycles_saved=10,functional_gates_passed=True)
    r=dict(id='r',module_key='m',segment=1,start=100,end=108,certified=True)
    assert not solve([item],[r])['selected']
    r['reference_closure']=dict.fromkeys(['control','relocations','reads_and_copies','exceptions'],True)
    assert solve([item],[r])['selected']==['helper']
    r['typed_references']=[{'type':'code_read','start':102,'end':106}]
    assert not solve([item],[r])['selected']
    old=json.loads((P/'r10-performance-integration/resource-allocation.json').read_text());regions=old.get('regions',[])
    items=old.get('candidates',old.get('items',[]));result=solve(items,regions)
    result.update(old_region_source=str(P/'r10-performance-integration/resource-allocation.json'),
      original_allocator_or_maps_modified=False,source_window_veto_regression=True,unclosed_reads_regression=True,
      explicitly_closed_unreferenced_region_regression=True,code_read_blocks_placement_regression=True,
      new_bytes_reused=0,new_helpers_reintegrated=0,ISO_promotion=False)
    (O/'template-aware-resource-allocation.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print('Read-aware integer allocation passed4regressions;',result['quarantined_bytes'],'legacy bytes require read/copy closure; no reuse promoted',flush=True)
if __name__=='__main__':main()
