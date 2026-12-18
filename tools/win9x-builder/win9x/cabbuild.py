"""Rebuild affected complete logical folders and verify every member with FDI."""
from pathlib import Path
import collections,json,os,shutil
from . import cabinet,fdi,recipe
from .util import sha,write_json,check_file

def link_or_copy(source,target):
    if target.exists():raise ValueError('New cabinet staging path required')
    try:os.link(source,target)
    except OSError:shutil.copyfile(source,target)

def extract_members(cabs,chain,entries,destination):
    paths={};reports=[]
    for owner in dict.fromkeys(e['owner'] for e in entries):
        selected=[e for e in entries if e['owner']==owner];out=destination/owner
        result=fdi.extract(cabs[owner]['path'],out,[e['name'] for e in selected]);reports.append(result)
        if not result['Microsoft_FDICopy_success'] or result['callback_errors']:
            return paths,reports,False
        for entry in selected:
            path=out/entry['name']
            if not path.is_file():return paths,reports,False
            paths[entry['name'].casefold()]=path
    return paths,reports,True

def build(directory,patches,workspace,log=print,budget=lambda n:None,opaque=None):
    directory=Path(directory);workspace=Path(workspace);workspace.mkdir()
    cabs={}
    for p in sorted(directory.iterdir()):
        if p.is_file() and p.suffix.casefold()=='.cab':
            if p.name.upper() in (opaque or {}):
                check_file(p,opaque[p.name.upper()]);continue
            row=cabinet.parse(p)
            if row['name'] in cabs:raise ValueError('Duplicate cabinet name')
            cabs[row['name']]=row
    chains=cabinet.logical_chains(cabs);validation=workspace/'cabinets';validation.mkdir()
    for name,row in cabs.items():link_or_copy(row['path'],validation/name)
    combined_streams={};combined_changes={};matched=set();modified=set();reports=[]
    for number,chain in enumerate(chains):
        entries=cabinet.members(cabs,chain)
        if not any(e['name'].casefold() in patches for e in entries):continue
        group=workspace/('folder-%03d'%number);group.mkdir();budget(sum(e['size'] for e in entries)*3)
        original,extraction,ok=extract_members(cabs,chain,entries,group/'original')
        write_json(group/'original-FDI.json',extraction)
        if not ok:raise ValueError('Original folder extraction failed; see '+str(group))
        raw=bytearray();members=[];changes={};local_matched=set()
        for entry in entries:
            old=original[entry['name'].casefold()].read_bytes()
            if len(old)!=entry['size']:raise ValueError('Original member size mismatch')
            source_hash=sha(old);current=old;rule=patches.get(entry['name'].casefold())
            if rule and source_hash==rule['input_sha256']:
                current=recipe.apply(old,rule);local_matched.add(rule['id'])
            offset=len(raw);raw+=current
            for name,index in chain:
                for item in cabs[name]['entries']:
                    if cabinet.node(cabs[name],item)==(name,index) and item['offset']==entry['offset'] and item['name'].casefold()==entry['name'].casefold():
                        changes[name,item['field']]=(len(current),offset)
            members.append(dict(name=entry['name'],owner=entry['owner'],original_offset=entry['offset'],original_size=len(old),output_size=len(current),original_sha256=source_hash,output_sha256=sha(current),patched=current!=old))
        if not local_matched:continue
        budget(len(raw)*2);blocks=cabinet.compress(raw);base_cuts=[];prefix=0
        for name,index in chain[:-1]:
            prefix+=sum(x['uncompressed'] for x in cabs[name]['folders'][index]['blocks'])
            growth=sum(m['output_size']-m['original_size'] for m in members if m['original_offset']+m['original_size']<=prefix)
            cut=max(base_cuts[-1] if base_cuts else 0,min((prefix+growth)//32768,len(blocks)-1));base_cuts.append(cut)
        candidates=[base_cuts]
        # Qualified historical recovery was a nearby cut for a two-CAB folder.
        # Longer chains are admitted only when their default layout verifies.
        if len(chain)==2:
            for distance in range(1,5):
                for delta in [-distance,distance]:
                    cut=base_cuts[0]+delta
                    if 0<=cut<len(blocks):candidates.append([cut])
        accepted=None
        for attempt,cuts in enumerate(candidates):
            budget(len(raw)*2);trial=group/('attempt-%02d'%attempt);trial.mkdir()
            new_streams=cabinet.split_streams(blocks,chain,cuts);streams={**combined_streams,**new_streams};file_changes={**combined_changes,**changes}
            generated={}
            for name in dict.fromkeys(n for n,i in chain):
                data=cabinet.rebuild(cabs[name],streams,file_changes);generated[name]=dict(bytes=len(data),sha256=sha(data))
                saved=trial/name;saved.write_bytes(data)
                target=validation/name
                if target.resolve().parent!=validation.resolve():raise ValueError('Cabinet staging escape')
                target.unlink();link_or_copy(saved,target)
            current={n:dict(row,path=validation/n) for n,row in cabs.items()}
            got,extraction,ok=extract_members(current,chain,entries,trial/'verified')
            failures=[]
            if ok:
                for member in members:
                    path=got.get(member['name'].casefold())
                    if path is None or sha(path.read_bytes())!=member['output_sha256']:failures.append(member['name'])
            else:failures.append('FDI extraction')
            result=dict(cuts=cuts,generated=generated,FDI=extraction,failures=failures,all_members_exact=not failures)
            write_json(trial/'validation.json',result)
            if failures:
                log('CAB folder %d: cut %s not admitted; evidence retained'%(number,cuts));continue
            combined_streams=streams;combined_changes=file_changes;matched.update(local_matched);modified.update(generated);accepted=result;break
        if accepted is None:raise ValueError('No certified layout for cabinet folder '+str(number))
        reports.append(dict(chain=chain,members=members,accepted_cuts=accepted['cuts'],all_members_exact=True));write_json(workspace/'FOLDERS.json',reports)
        log('CAB folder %d verified: %d members, %d patched'%(number,len(members),sum(m['patched'] for m in members)))
    required={r['id'] for r in patches.values()}
    if matched!=required:raise ValueError('Required component identities not found: '+', '.join(sorted(required-matched)))
    # Structural checks independently cover every modified cabinet, preserving
    # names, timestamps, attributes, folder indices and continuation markers.
    outputs={}
    for name in sorted(modified):
        row=cabinet.parse(validation/name);old=cabs[name]
        shape=lambda e:(e['name'],e['folder'],e['date'],e['time'],e['attributes'])
        if [shape(e) for e in row['entries']]!=[shape(e) for e in old['entries']]:raise ValueError('Cabinet member contract changed')
        if (row['flags'],row['set_id'],row['index'],row['links'])!=(old['flags'],old['set_id'],old['index'],old['links']):raise ValueError('Cabinet chain identity changed')
        outputs[name]=validation/name
    summary=dict(required_components=len(required),matched_components=len(matched),modified_cabinets=sorted(outputs),verified_folder_members=sum(len(r['members']) for r in reports),all_affected_members_exact=True)
    write_json(workspace/'SUMMARY.json',summary);return outputs,summary
