"""Compare loaded NE objects, relocations, aliases, writer provenance and #GP."""
from pathlib import Path
import json,struct,gzip,sys,collections
from ne_fastload import parse,sha
O=Path(__file__).resolve().parent.parent;P=O.parent
sys.path.insert(0,str(P.parent/'xp486-cpuid/tools/python'))
import capstone as C
DIS={m:C.Cs(C.CS_ARCH_X86,m) for m in [C.CS_MODE_16,C.CS_MODE_32]}
FIELDS=json.loads((O/'emulator-context/layout.json').read_text())['fields']
def descriptor(raw):
    x=int.from_bytes(raw,'little');limit=(x&65535)|((x>>32)&0xf0000);gran=bool(x&(1<<55));access=(x>>40)&255
    return {'raw':raw.hex(),'base':((x>>16)&0xffffff)|((x>>32)&0xff000000),'limit_raw':limit,
      'limit':(limit<<12|4095) if gran else limit,'present':bool(access&128),'DPL':(access>>5)&3,
      'access':access,'code_or_data':bool(access&16),'executable':bool(access&8),'readable_code_or_writable_data':bool(access&2),
      'default32':bool(x&(1<<54)),'granularity_4K':gran,'AVL':bool(x&(1<<52))}
def decode_previous(a):
    ins=next(iter(DIS[C.CS_MODE_32 if a[4]&0x40 else C.CS_MODE_16].disasm(struct.pack('<4I',*a[20:24]),a[2],count=1)),None)
    return {'CS':a[0],'CS_base':a[1],'PC':a[2],'instruction':(ins.mnemonic+' '+ins.op_str) if ins else None,
      'instruction_bytes':ins.bytes.hex() if ins else None,'DS_base':a[7],'ES_base':a[8],
      'registers':dict(zip(['eax','ecx','edx','ebx','esp','ebp','esi','edi'],a[12:20]))}
def frame(f):
    d=dict(zip(FIELDS,f['context']));out={'context':d,'segments':{},'tables':f['tables'],'stack':f['stack']}
    for i,name in enumerate(['CS','DS','ES','SS','FS','GS']):
        cached=f['cached'][i];raw=descriptor(struct.pack('<2I',*f['raw_descriptors'][i]))
        out['segments'][name]={'selector':cached[0],'cached_base':cached[1],'cached_limit':cached[2],
          'cached_access':cached[3]&255,'cached_ar_high':cached[3]>>8,'table_descriptor':raw}
    out['EDX_far_target_descriptor']=descriptor(struct.pack('<2I',*f['raw_descriptors'][6]))
    if d['cs']:
        ins=next(iter(DIS[C.CS_MODE_32 if d['cs_ar_high']&0x40 else C.CS_MODE_16].disasm(struct.pack('<8I',*f['context'][51:59]),d['pc'],count=1)),None)
        out['instruction']=ins.mnemonic+' '+ins.op_str if ins else None;out['instruction_bytes']=ins.bytes.hex() if ins else None
    return out
def entrypoints(raw,a):
    h=a['NE_offset'];at=h+struct.unpack_from('<H',raw,h+4)[0];end=at+struct.unpack_from('<H',raw,h+6)[0];ordinal=1;out={}
    while at+2<=end:
        n,seg=raw[at:at+2];at+=2
        if not n:break
        if not seg:ordinal+=n;continue
        for _ in range(n):
            if seg==255:s=raw[at+3];off=struct.unpack_from('<H',raw,at+4)[0];at+=6
            else:s=seg;off=struct.unpack_from('<H',raw,at+1)[0];at+=3
            out[ordinal]=(s,off);ordinal+=1
    return out
results={};loaded={}
for tag in ['original','reconstructed','veto-dlc','veto-am386']:
    case=O/'template-controls'/tag
    if not (case/'results.json').exists():print(tag,'pending',flush=True);continue
    meta=json.loads((case/'template-metadata.json').read_text());prep=json.loads((case/'preparation.json').read_text());raw=Path(prep['modules']['dibeng.dll']['profile_host_copy']).read_bytes();a=parse(raw)
    out={'module_sha256':sha(raw),'run':json.loads((case/'results.json').read_text()),'GP_seen':meta['GP_seen'],
       'GP':frame(meta['GP']) if meta['GP_seen'] else None,'GP_entry':frame(meta['GP_entry']) if meta['GP_seen'] else None,
       'bridge_frames':[frame(f) for f in meta['bridge_frames']],'changes':meta['changes'],'changes_dropped':meta['changes_dropped'],
       'watch_base':meta['watch_base'],'watch_CR3':meta['watch_CR3'],'stages':[],'first_corrupting_copy':None}
    for line in gzip.open(case/'generated-code-writes.jsonl.gz','rt',encoding='utf-8'):
        r=json.loads(line);blob=struct.pack('<16I',*r['new'])
        if bytes.fromhex('ad00009090') in blob:
            prev=decode_previous(r['previous']);history=[decode_previous(x) for x in r['history']]
            out['first_corrupting_copy']={'index':r['index'],'previous_instruction':prev,'history':history,
              'old_bytes':struct.pack('<16I',*r['old']).hex(),'new_bytes':blob.hex(),
              'source_linear':prev['DS_base']+prev['registers']['esi'],'destination_linear':prev['ES_base']+prev['registers']['edi'],
              'expected_recipe_source':0x3577,'expected_recipe_length':5,'table_entry':0x35c7}
            break
    for stage,info in enumerate(meta['stages']):
        if not info['captured']:continue
        directory=case/f'post-fixup-stage-{stage}';header=(directory/'loaded-NE-header.bin').read_bytes();ldt=(directory/'LDT.bin').read_bytes();gdt=(directory/'GDT.bin').read_bytes();table=struct.unpack_from('<H',header,0x22)[0]
        segments=[];by_index={x['index']:x for x in info['segments']};image={}
        for s in a['segments']:
            i=s['index'];at=table+10*(i-1);sec,cb,flags,minimum,selector=struct.unpack_from('<5H',header,at)
            data=ldt if selector&4 else gdt;p=selector&0xfff8;desc=descriptor(data[p:p+8]) if p+8<=len(data) else None
            aliases=[]
            if desc and desc['present']:
                for j in range(0,len(ldt),8):
                    d=descriptor(ldt[j:j+8])
                    if d['present'] and d['base']==desc['base']:aliases.append({'selector':j|7,**d})
            required=max(s['file_body_size'],s['minimum_allocation_bytes'])
            liveinfo=by_index[i];file=directory/f'segment-{i:02}.bin'
            if file.exists():image[i]=file.read_bytes()
            segments.append({'index':i,'file_start':s['file_start'],'file_body_size':s['file_body_size'],
              'size_field':s['size_field'],'minimum_allocation':s['minimum_allocation_bytes'],'flags_on_disk':s['flags'],
              'loaded_record':{'sector':sec,'size_field':cb,'flags':flags,'minimum':minimum,'selector':selector},
              'primary_descriptor':desc,'aliases':aliases,'required_extent':required,
              'descriptor_covers_body_and_minimum':(desc['limit']+1>=required) if desc and desc['present'] else None,
              'descriptor_state':'present' if desc and desc['present'] else 'not_present_or_unresolved_not_automatically_an_error',
              'snapshot_base':liveinfo['base'],'snapshot_length':liveinfo['length'],'first_unmapped':liveinfo['first_unmapped'],
              'snapshot_sha256':sha(image[i]) if i in image else None})
        # Resolve internal NE fixups against the actual primary loaded selectors.
        selectors={s['index']:s['loaded_record']['selector']|1 for s in segments};entries=entrypoints(raw,a);fixups=[]
        for s in a['segments']:
            i=s['index'];n=s['file_body_size'];p=s['file_start'];live=image.get(i)
            if not live or not s['fixup_bytes']:continue
            for k in range(s['fixup_count']):
                kind,flags,source,target,offset=struct.unpack_from('<BBHHH',raw,p+n+2+8*k);width={0:1,2:2,3:4,5:2,11:6,13:4}.get(kind&15)
                sites=[];seen=set()
                while source!=65535 and source not in seen and width and source+width<=n:
                    seen.add(source);sites.append(source)
                    if flags&4:break
                    source=struct.unpack_from('<H',raw,p+source)[0]
                internal=(flags&3)==0;ts=target&255;to=offset
                if internal and ts==255:ts,to=entries.get(offset,(0,0))
                sel=selectors.get(ts)
                for src in sites:
                    actual=live[src:src+width];expected=None;status='external_or_unresolved'
                    if internal and sel is not None and not flags&4:
                        ty=kind&15
                        if ty==0:expected=bytes([to&255])
                        elif ty==2:expected=struct.pack('<H',sel)
                        elif ty==3:expected=struct.pack('<HH',to,sel)
                        elif ty==5:expected=struct.pack('<H',to)
                        elif ty==11:expected=struct.pack('<IH',to,sel)
                        elif ty==13:expected=struct.pack('<I',to)
                        if expected is not None:status='matches_internal_target' if actual==expected else 'internal_target_mismatch_requires_review'
                    elif internal and flags&4:status='additive_requires_separate_semantic_resolution'
                    fixups.append({'segment':i,'record':k,'source':src,'width':width,'kind':kind,'flags':flags,'declared_target':target,'declared_offset':offset,
                      'resolved_internal_segment':ts if internal else None,'resolved_internal_offset':to if internal else None,
                      'actual_hex':actual.hex(),'expected_hex':expected.hex() if expected is not None else None,'status':status})
        stageout={'stage':stage,'runtime_header_base':meta['header_base'],'runtime_header_hex':header[:64].hex(),
          'runtime_segment_table_offset':table,'runtime_segment_record_bytes':10,'segments':segments,'fixups':fixups,
          'fixup_status_counts':dict(collections.Counter(x['status'] for x in fixups)),
          'runtime_header_is_not_on_disk_NE_layout':True}
        out['stages'].append(stageout);loaded[(tag,stage)]=(a,image,stageout)
    results[tag]=out
comparisons=[]
for tag in ['reconstructed','veto-dlc','veto-am386']:
    if ('original',1) not in loaded or (tag,1) not in loaded:continue
    oa,oi,os=loaded[('original',1)];na,ni,ns=loaded[(tag,1)]
    rows=[]
    for index in oi.keys()&ni.keys():
        x,y=oi[index],ni[index];n=min(len(x),len(y));diff=[i for i in range(n) if x[i]!=y[i]]
        oldfix={(r['segment'],r['source']):r for r in os['fixups']};newfix={(r['segment'],r['source']):r for r in ns['fixups']}
        fixrows=[{'source':src,'old':r['actual_hex'],'new':newfix[(seg,src)]['actual_hex'],'equal':r['actual_hex']==newfix[(seg,src)]['actual_hex']} for (seg,src),r in oldfix.items() if seg==index and (seg,src) in newfix]
        rows.append({'segment':index,'original_length':len(x),'modified_length':len(y),'common_length':n,
          'different_byte_count':len(diff),'difference_offsets':diff,'all_resolved_fields_raw_equal':all(r['equal'] for r in fixrows),'fixup_comparisons':fixrows})
    comparisons.append({'original':'original','modified':tag,'stage':1,'segments':rows})
report={'cases':results,'post_fixup_comparisons':comparisons,'no_PTE_repairs_or_descriptor_widening':True,'ISO_files_modified':False}
(O/'NE-template-runtime-analysis.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
for tag,r in results.items():
    print(tag,r['run']['outcome'],'phases',r['run']['completed_phases'],'GP',r['GP_seen'],'writer',r['first_corrupting_copy'] and r['first_corrupting_copy']['previous_instruction'],flush=True)
    for s in r['stages']:print(' stage',s['stage'],'internal fixups',s['fixup_status_counts'],'undersized',[x['index'] for x in s['segments'] if x['descriptor_covers_body_and_minimum'] is False],flush=True)
for c in comparisons:
    print('compare',c['modified'],[(r['segment'],r['different_byte_count'],r['all_resolved_fields_raw_equal']) for r in c['segments']],flush=True)
