from pathlib import Path
import json,sys
O=Path(__file__).resolve().parent.parent;sys.path.insert(0,str(O.parent.parent/'xp486-cpuid/tools/python'))
import pefile
p=O/'reserved-609-revalidation.json';r=json.loads(p.read_text());hits=0
for m in r['modules']:
    pe=pefile.PE(m['path']);ranges=[{'type':'data_read','directory':i,'name':d.name,'start':d.VirtualAddress,'end':d.VirtualAddress+d.Size,'coordinates':'file offsets' if i==4 else 'PE RVA'} for i,d in enumerate(pe.OPTIONAL_HEADER.DATA_DIRECTORY) if d.VirtualAddress and d.Size]
    m['loader_metadata_read_ranges']=ranges;m['PE_checksum_contract']={'stored':pe.OPTIONAL_HEADER.CheckSum,'rebuild_must_update_checksum_when_required':True,'a_checksum_is_an_observer_even_without_control_transfers':True}
    for a in m['regions']:
        lo=pe.get_offset_from_rva(a['start']);hi=lo+a['end']-a['start'];found=[d for d in ranges if (lo<d['end'] and d['start']<hi) if d['directory']==4] + [d for d in ranges if d['directory']!=4 and a['start']<d['end'] and d['start']<a['end']]
        a['loader_metadata_overlaps']=found;hits+=bool(found)
        if found:a['no_detected_reference_conflict']=False
r['summary']['regions_overlapping_loader_metadata']=hits
r['summary']['confirmed_reference_conflicts']=sum(not a['no_detected_reference_conflict'] for m in r['modules'] for a in m['regions'])
r['metadata_audit_note']='Directory ranges, certificate file offsets and header checksum ownership are checked separately from code targets and base-fixup source sites. Indirect byte observers still prevent global reuse certification.'
p.write_text(json.dumps(r,indent=2),encoding='utf-8');print('609-byte loader-metadata check:',r['summary'],flush=True)
