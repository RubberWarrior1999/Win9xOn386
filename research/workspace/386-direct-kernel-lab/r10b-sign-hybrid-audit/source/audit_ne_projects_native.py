"""Inventory NE variants in the named projects; never writes into those projects."""
from pathlib import Path
import os,json,hashlib,time,collections,subprocess
from ne_fastload import audit
O=Path(__file__).resolve().parent.parent;R=O.parent.parent
roots=[O.parent,R/'nt4-386-audit',R/'win2000-386-plan',R/'xp386-port',R/'xp486-cpuid',R/'xp486-cpuid-v4',R/'xp-dietmar-patch-v2']+sorted(R.glob('server2003-*'))
roots=[p for p in roots if p.is_dir()]
extensions={'.dll','.exe','.drv','.cpl','.vxd','.sys','.386','.scr','.ocx','.bin','.acm'}
skip={'.git','.svn','node_modules','tools','roms','source-history','recovery-20261203','__pycache__',
      'bench','media','full-audit','windows-profiles','use16-timing','hybrid-timing','hybrid-timing-r2',
      'memory-differential','memory-pointer','gangload-controls','causal-context','causal-context-wide',
      'fastload-controls','mode8-pair','mode8-r2-pair','mode8-r2-retry','instrumentation-controls'}
catalog={};errors=[];count=0;bytes_read=0;manifest_paths=[]
def system(path):
    text=str(path).lower()
    if 'nt4-386-audit' in text:return 'NT4'
    if 'win2000-386-plan' in text:return 'Windows2000'
    if 'server2003-' in text:return 'Server2003'
    if any(n in text for n in ['xp386','xp486','xp-dietmar']):return 'XP'
    for key in ['98fe','98se','me']:
        if key in [x.lower() for x in path.parts]:return key
    return 'Windows9x_unspecified'
skip.add('cabs')
for root in roots:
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
def hashval(v):return isinstance(v,str) and len(v)==64 and all(c in '0123456789abcdefABCDEF' for c in v)
links=collections.defaultdict(list)
def walk(value,path):
    if isinstance(value,dict):
        old=[(k,v.lower()) for k,v in value.items() if hashval(v) and any(x in k.lower() for x in ['original','before','source_sha','input_sha'])]
        new=[(k,v.lower()) for k,v in value.items() if hashval(v) and any(x in k.lower() for x in ['output','modified','patched','after','result_sha','native_sha'])]
        for nk,nv in new:
            if nv in catalog:
                for ok,ov in old:
                    if nv!=ov:links[nv].append({'manifest':str(path),'old_field':ok,'old_sha256':ov,'new_field':nk})
        for v in value.values():walk(v,path)
    elif isinstance(value,list):
        for v in value:walk(v,path)
for path in manifest_paths:
    try:walk(json.loads(path.read_text(encoding='utf-8-sig')),path)
    except (OSError,ValueError):pass
for sha,row in catalog.items():row['confirmed_modified_manifest_evidence']=links[sha];row['modification_confirmed']=bool(links[sha])
summary={}
for family in sorted({s for r in catalog.values() for s in r['systems']}):
    rows=[r for r in catalog.values() if family in r['systems']]
    summary[family]={'unique_NE':len(rows),'enabled_fastload':sum(r['audit'].get('fastload_enabled',False) for r in rows),
      'incoherent_variants':sum(r['audit']['status']=='incoherent' for r in rows),
      'confirmed_modified_NE':sum(r['modification_confirmed'] for r in rows),
      'confirmed_modified_incoherent':sum(r['modification_confirmed'] and r['audit']['status']=='incoherent' for r in rows)}
report={'roots':[str(p) for p in roots],'scope':'All matching local binary extensions under listed roots, excluding tools/emulators/recovery source-history. Hash-deduplicated. Working copies without a manifest pair are variants, not automatically asserted modified.',
 'files_header_checked':count,'NE_bytes_read':bytes_read,'unique_NE':len(catalog),'summary':summary,'read_errors':errors,
 'native_inventory':'rg --files with case-insensitive binary/JSON globs','excluded_directory_names':sorted(skip),'binary_extensions':sorted(extensions),'other_projects_modified':False,'modules':list(catalog.values())}
(O/'NE-fastload-project-audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2),flush=True)
