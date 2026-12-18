"""Read-only VFAT names and streamed hashes; reference is the retained original manifest."""
from pathlib import Path
import sys, struct
E=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(E/'source'))
from common import *
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class

def short_checksum(name):
    result=0
    for byte in name:result=(((result&1)<<7)+(result>>1)+byte)&255
    return result

def directory(f,cluster):
    blocks=[(f.root,f.nr*32)]if not cluster else [(f.cluster_at(c),f.cb)for c in f.chain(cluster)]
    pending=[]
    for base,size in blocks:
        data=f.read_at(base,size);assert len(data)==size
        for at in range(0,len(data),32):
            e=data[at:at+32]
            if not e[0]:return
            if e[0]==229:pending=[];continue
            if e[11]==15:pending.append(e);continue
            if e[11]&8:pending=[];continue
            alias=e[:8].decode('cp437').rstrip();ext=e[8:11].decode('cp437').rstrip()
            alias+=('.'+ext if ext else '')
            name=alias;valid=False
            if pending:
                n=pending[0][0]&31
                valid=bool(pending[0][0]&64)and 1<=n<=20 and len(pending)==n
                valid=valid and all((q[0]&31)==n-i and q[13]==short_checksum(e[:11]) and q[12]==0 and q[26:28]==b'\0\0' for i,q in enumerate(pending))
                if valid:
                    raw=b''.join(q[1:11]+q[14:26]+q[28:32]for q in reversed(pending))
                    units=list(struct.unpack('<'+'H'*(len(raw)//2),raw))
                    if 0 in units:units=units[:units.index(0)]
                    else:units=[u for u in units if u!=65535]
                    name=struct.pack('<'+'H'*len(units),*units).decode('utf-16-le')
                    assert name and not any(c in name for c in '/\\\0')
            pending=[]
            yield {'name':name,'alias':alias,'valid_LFN':valid,'attr':e[11],
                   'cluster':struct.unpack_from('<H',e,26)[0],'bytes':struct.unpack_from('<I',e,28)[0]}

def verify():
    case=E/'windows/me-apps-8'
    assert(case/'inspection-needed.json').exists() and not(case/'inspected.json').exists()
    assert not(case/'control-request.json').exists(),'Wait until queued guest steps have finished'
    progress=read('windows/me-apps-8/control-response-f605a17fd7167e44.json')
    assert progress['responses'][-1]['held']
    manifest_path=P.parent/'nt4-386-audit/performance-v51/StreetChaves-payload.json'
    manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
    expected={row['relative'].replace('\\','/').casefold():row for row in manifest['files']}
    f=fat_class()(E/'windows/fe-appdata-5/disk.img')
    seen=set();rows=[];names={}
    try:
        first=f.read_at((f.start+f.res)*f.bps,f.spf*f.bps)
        second=f.read_at((f.start+f.res+f.spf)*f.bps,f.spf*f.bps)
        assert first==second,'FAT copies not yet coherent; no certificate'
        root=next(q for q in directory(f,0)if q['name'].upper()=='R10ESC'and q['attr']&16)
        todo=[('',root['cluster'])]
        while todo:
            path,cluster=todo.pop();assert cluster not in seen;seen.add(cluster)
            for row in directory(f,cluster):
                if row['alias']in['.','..']:continue
                name=path+row['name'];key=name.casefold();assert key not in names
                names[key]=row
                if row['attr']&16:todo.append((name+'/',row['cluster']));continue
                h=hashlib.sha256();remaining=row['bytes']
                for c in f.chain(row['cluster']):
                    count=min(remaining,f.cb)
                    if not count:break
                    b=f.read_at(f.cluster_at(c),count);assert len(b)==count
                    h.update(b);remaining-=count
                assert remaining==0
                ref=expected.get(key)
                rows.append({'relative':name,'bytes':row['bytes'],'SHA256':h.hexdigest(),
                             'valid_LFN':row['valid_LFN'],'expected':ref is not None,
                             'matches_reference':bool(ref and row['bytes']==ref['bytes']and h.hexdigest()==ref['sha256'])})
    finally:f.close()
    found={row['relative'].casefold()for row in rows}
    missing=sorted(set(expected)-found)
    mismatches=[row for row in rows if row['expected']and not row['matches_reference']]
    result={'UTC':now(),'UID':'e9e70eae3f9397e46dedcfaf0727faf6','original_manifest_SHA256':sha(manifest_path),
            'expected_files':len(expected),'matched_original_files':sum(row['matches_reference']for row in rows),
            'missing':missing,'mismatches':mismatches,'extra_files':[row for row in rows if not row['expected']],
            'all_original_files_verified':not missing and not mismatches,
            'rows':rows,'original_payload_bytes':sum(ref['bytes']for ref in expected.values()),
            'FAT_copies_identical':True,'guest_CPU_held':True,'no_HDD_or_ISO_writes':True,
            'not_a_menu_gameplay_or_performance_certificate':True}
    assert not(E/'integration-round2/Me8-original-game-payload-verification.json').exists()
    write('integration-round2/Me8-original-game-payload-verification.json',result)
    print('Original payload verified:',result['all_original_files_verified'],'matched:',result['matched_original_files'],'missing:',len(missing),'mismatches:',len(mismatches))

if __name__=='__main__':verify()
