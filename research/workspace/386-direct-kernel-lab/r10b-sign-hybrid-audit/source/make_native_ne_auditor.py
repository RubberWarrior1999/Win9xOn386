from pathlib import Path
O=Path(__file__).resolve().parent.parent
s=(O/'source/audit_ne_projects.py').read_text(encoding='utf-8')
head=s[:s.index('for root in roots:')].replace('import os,json,hashlib,time,collections','import os,json,hashlib,time,collections,subprocess')
head+="skip.add('cabs')\n"
body='''for root in roots:
    args=['rg','--files',str(root)]
    for extension in sorted(extensions):args+=['--iglob','*'+extension]
    args+=['--iglob','*.json']
    for directory in sorted(skip):args+=['--iglob','!**/'+directory+'/**']
    args+=['--iglob','!**/emulator*/**']
    p=subprocess.run(args,capture_output=True,text=True,encoding='utf-8',errors='replace')
    if p.returncode not in [0,1]:errors.append({'inventory_root':str(root),'error':p.stderr})
    inventory=[Path(line) for line in p.stdout.splitlines()]
    print('native inventory',root.name,len(inventory),'paths',flush=True)
    for path in inventory:
        name=path.name;ext=path.suffix.lower()
        if ext=='.json':
            if any(x in name.lower() for x in ['build','manifest','patch','decision','space-map']):
                if path.stat().st_size<40_000_000:manifest_paths.append(path)
            continue
        count+=1
        try:
            with path.open('rb') as f:
                headbytes=f.read(4096)
                if len(headbytes)<64 or headbytes[:2]!=b'MZ':continue
                h=int.from_bytes(headbytes[60:64],'little')
                if h+2<=len(headbytes):signature=headbytes[h:h+2]
                else:f.seek(h);signature=f.read(2)
                if signature!=b'NE':continue
                f.seek(0);b=f.read()
            bytes_read+=len(b);sha=hashlib.sha256(b).hexdigest()
            if sha not in catalog:
                try:result=audit(b,validate_chains=False)
                except Exception as e:result={'status':'parse_rejected','error':str(e)}
                catalog[sha]={'sha256':sha,'bytes':len(b),'names':[],'systems':[],'paths':[],'audit':result}
            row=catalog[sha];row['paths'].append(str(path))
            for key,value in [('names',name.lower()),('systems',system(path))]:
                if value not in row[key]:row[key].append(value)
        except (OSError,ValueError) as e:errors.append({'path':str(path),'error':str(e)})
        if count%500==0:
            (O/'NE-audit-progress.json').write_text(json.dumps({'last_path':str(path),'checked':count,'unique_NE':len(catalog),'root':str(root)}),encoding='utf-8')
            print('header checks',count,'unique NE',len(catalog),flush=True)
    print('scanned',root.name,'unique NE',len(catalog),flush=True)
'''
tail=s[s.index('def hashval'):]
tail=tail.replace("'other_projects_modified':False", "'native_inventory':'rg --files with case-insensitive binary/JSON globs','excluded_directory_names':sorted(skip),'binary_extensions':sorted(extensions),'other_projects_modified':False")
(O/'source/audit_ne_projects_native.py').write_text(head+body+tail,encoding='utf-8')
print('Created native, hash-deduplicated NE inventory',flush=True)
