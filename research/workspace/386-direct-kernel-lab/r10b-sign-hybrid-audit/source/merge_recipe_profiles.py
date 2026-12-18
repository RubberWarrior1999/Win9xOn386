"""Attach actual read/copy witnesses to the three source-bound template maps."""
from pathlib import Path
import json,gzip,collections,struct,csv
from ne_fastload import parse
from vm_support import fat_class
O=Path(__file__).resolve().parent.parent
FORMATS=['mono1','indexed4','indexed8','RGB555','RGB565','RGB24','RGB32']

def extract(folder):
    cases={}
    for path in sorted(folder.iterdir()):
        if not path.is_dir() or not (path/'results.json').exists():continue
        result=json.loads((path/'results.json').read_text());profile=json.loads((path/'recipe-profile.json').read_text());prep=json.loads((path/'preparation.json').read_text())
        copies=[json.loads(s) for s in gzip.open(path/'code-copy-references.jsonl.gz','rt')]
        assert len(copies)==profile['records']
        completed=[x for x in copies if x['completed'] and x['bytes_match']]
        byrecipe=collections.defaultdict(list);extra=[]
        for r in copies:
            mask=r['recipe_mask']
            if mask and mask&(mask-1)==0 and r['completed'] and r['bytes_match']:byrecipe[mask.bit_length()-1].append(r)
            elif not mask:extra.append(r)
        f=fat_class()(path/'disk.img')
        try:raw=f.read('R10MATRX.BIN')
        finally:f.close()
        report={'present':raw is not None,'valid':False,'rows':[]}
        if raw is not None:
            report.update(length=len(raw),magic=raw[:8].hex(),run_id=raw[8:24].hex())
            valid=len(raw)==1600 and raw[:8]==b'R10MTRX\0' and raw[8:24].hex()==result['run_id'] and struct.unpack_from('<II',raw,24)==(49,32)
            report['valid']=valid
            if valid:
                for at in range(32,1600,32):
                    v=struct.unpack_from('<8I',raw,at)
                    report['rows'].append(dict(zip(['source','destination','BitBlt','StretchBlt','pixel00','pixel1616','canonical_hash','API_errors'],v)))
                assert [(x['source'],x['destination']) for x in report['rows']]==[(s,t) for s in range(7) for t in range(7)]
                (path/'matrix-report.bin').write_bytes(raw)
        case={'outcome':result['outcome'],'run_id':result['run_id'],'completed_phases':result['completed_phases'],'API_errors':result['API_errors'],'display':json.loads((path/'display-caps.json').read_text()),'metadata':profile,'matrix':report,'copy_records_completed_byte_exact':len(completed),'byrecipe':dict(byrecipe),'other_copies':extra,'all_copy_records_retained':len(copies),'evidence_folder':str(path),'DIBENG_sha256':prep['modules']['dibeng.dll']['profile_sha256']}
        cases[path.name]=case
    return cases

def main():
    cases=extract(O/'recipe-controls')
    # Later retries supplement, never overwrite the record of an invalid/pending trial.
    if (O/'recipe-progress').exists():
        for name,c in extract(O/'recipe-progress').items():cases['progress-'+name]=c
    if (O/'recipe-corrected').exists():
        for name,c in extract(O/'recipe-corrected').items():cases['corrected-'+name]=c
    for folder,label in [('generated-block-controls','blocks-'),('generated-block-frequency','frequency-'),('generated-block-retired','retired-')]:
        if (O/folder).exists():
            for name,c in extract(O/folder).items():cases[label+name]=c
    comparisons=[]
    for cpu in ['am386','dlc']:
        for prefix in ['', 'progress-', 'corrected-']:
            a=cases.get(prefix+'original-'+cpu);b=cases.get(prefix+'safe-'+cpu)
            if a is None or b is None:continue
            valid=a['matrix']['valid'] and b['matrix']['valid']
            diff=[] if not valid else [i for i,(x,y) in enumerate(zip(a['matrix']['rows'],b['matrix']['rows'])) if x!=y]
            comparisons.append({'CPU':cpu,'trial_prefix':prefix,'valid_complete_reports':valid,'corrected_in_bounds_workload':prefix=='corrected-','functional_comparison_qualified':valid and prefix=='corrected-','compared_pairs':49 if valid else 0,'differing_pairs':diff,'equal':valid and not diff,'equal_display':a['display']==b['display'],'same_benchmark_code_except_UID':True,'timing_is_not_a_performance_improvement_claim':True})
    summary={name:{k:v for k,v in c.items() if k not in ['byrecipe','other_copies']} for name,c in cases.items()}
    result={'cases':summary,'comparisons':comparisons,'finite_workload':'Seven32x32 top-down DIB formats;49 BitBlt+mirrored StretchBlt pairs. Constant DWORD source pattern, not an exhaustive pixel-pattern test. API return values,2pixels and canonical hash compared.','formats':FORMATS,'matrix_timeout_is_not_a_Windows_failure':True,'SE_and_Me_runtime_validation':False,'performance_optimizations_promoted':False}
    (O/'recipe-runtime-comparison.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    for system in ['98fe','98se','me']:
        file=O/'template-maps'/f'{system}-DIBENG.json';m=json.loads(file.read_text());repair=json.loads((O/'template-safe-modules'/system/'repair.json').read_text());raw=Path(repair['input']).read_bytes();seg=parse(raw)['segments'][4];body=raw[seg['file_start']:seg['file_start']+seg['file_body_size']]
        for w in m['restored_R3_windows']:
            w['original_window_bytes']=w.pop('old_R3_window_bytes',w.get('original_window_bytes',''))
            w['R3_guard_window_bytes']=body[w['start']:w['end']].hex()
        for c in m['regions']+m['typed_references']:
            if c.get('class')=='generator_CPU_specific_adjustment':c['consumers']=['segment5:15E2','segment5:1705'] if c['start']<0x3667 else ['segment5:168D']
        for row in m['recipes']:
            i=row['recipe'];row['runtime_destinations']=[];row['runtime_profiles']=[]
            if system=='98fe':
                for name,c in cases.items():
                    records=c['byrecipe'].get(i,[]);execs=[p[i] for p in c['metadata']['execution_by_phase']]
                    count=[p[i] for p in c['metadata']['copy_by_phase']]
                    row['runtime_profiles'].append({'case':name,'run_id':c['run_id'],'copied':sum(count),'qualified_entry_fetches':sum(execs),'copy_by_phase':count,'qualified_entry_fetches_by_phase':execs,'workload_complete':c['completed_phases']==8,'dropped':c['metadata']['records_dropped']})
                    destinations=collections.Counter((r['destination_base'],r['destination_offset'],r['length'],r['phase']) for r in records)
                    row['runtime_destinations'] += [{'case':name,'base':base,'offset':at,'length':n,'phase':phase,'completed_byte_exact_copies':v} for (base,at,n,phase),v in destinations.items()]
            row['runtime_execution_observed']=any(p['qualified_entry_fetches'] for p in row['runtime_profiles'])
            if row['i386_incompatible_instructions']:
                row['builtin_386_predecessor']={'recipe':i-1,'selection':'KERNEL.#178 __WINFLAGS bit0004 set selects the compatible predecessor; clear selects this native recipe','selection_during_generation':True,'per_pixel_CPU_selector':False,'proof':'recipe-CPU-selection-proof.json','actual_WinFlags_FE_Am386':0x0825,'actual_WinFlags_FE_Cx486DLC':0x0829}
        extra=collections.defaultdict(list)
        if system=='98fe':
            for name,c in cases.items():
                for r in c['other_copies']:
                    if r.get('source_segment',5)!=5:continue
                    extra[(r['source'],r['source']+r['length'])].append({'case':name,'phase':r['phase'],'destination_base':r['destination_base'],'destination_offset':r['destination_offset'],'consumer_CS':r['context'][0],'consumer_IP':r['context'][5],'payload_prefix':r['payload'],'payload_complete':r['length']<=64,'completed':bool(r['completed']),'byte_exact_destination_verified':bool(r['bytes_match']),'protection_is_required_even_when_only_attempted_or_payload_is_partial':True})
        # Source-byte equality transfers the veto to SE/Me as a conservative
        # contract protection, not as fabricated execution coverage there.
        if system!='98fe':
            fe=json.loads((O/'template-maps/98fe-DIBENG.json').read_text());old=Path(repair['original']).read_bytes();s=parse(old)['segments'][4];original=old[s['file_start']:s['file_start']+s['file_body_size']]
            ferepair=json.loads((O/'template-safe-modules/98fe/repair.json').read_text());fb=Path(ferepair['original']).read_bytes();fs=parse(fb)['segments'][4];fbody=fb[fs['file_start']:fs['file_start']+fs['file_body_size']]
            for r in fe.get('additional_observed_copy_sources',[]):
                lo,hi=r['start'],r['end']
                if hi<=len(original) and original[lo:hi]==fbody[lo:hi]:extra[(lo,hi)]=[]
        m['additional_observed_copy_sources']=[{'type':'copy_source','class':'observed_code_bytes_consumed_by_generator','start':lo,'end':hi,'protected':True,'runtime_witnesses':v,'runtime_system':'98fe','local_runtime_observed':system=='98fe','structurally_transferred_from_FE':system!='98fe'} for (lo,hi),v in sorted(extra.items())]
        m['regions']=[r for r in m['regions'] if r.get('class')!='observed_code_bytes_consumed_by_generator']+m['additional_observed_copy_sources']
        m['typed_references']=[r for r in m['typed_references'] if r.get('class')!='observed_code_bytes_consumed_by_generator']+m['additional_observed_copy_sources']
        m['destination_ownership']={'segment':19,'start':0,'end':0x3138,'role':'mutable generated-code/state object; executable alias observed at934; not free disk padding','typed_references':[{'type':'copy_destination','start':0,'end':0x3138},{'type':'control_indirect','start':0x934,'end':0x935}],'runtime_evidence_system':'98fe'}
        file.write_text(json.dumps(m,indent=2),encoding='utf-8')
        with file.with_suffix('.csv').open('w',newline='',encoding='utf-8-sig') as f:
            keys=['recipe','table_offset','source_offset','length','source_hex','overlaps','i386_incompatible_instructions','runtime_execution_observed'];w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows({k:json.dumps(r[k]) if isinstance(r[k],list) else r[k] for k in keys} for r in m['recipes'])
    print('Recipe witnesses merged; matrix comparisons:',comparisons,flush=True)
if __name__=='__main__':main()
