"""Stream-only verification of the closed Me11 baseline and protected references."""
from pathlib import Path
import json,hashlib,gzip,zlib,datetime,sys
N=Path(__file__).resolve().parents[1];E=N.parent;P=E.parent
sys.path.insert(0,str(E/'source'));from resources import require
def read(p):return json.loads(p.read_text())
def sha(p):
    with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'no_disk_or_media_writes':True,'no_raw_images_reconstructed':True}
cp=read(E/'integration-round2/Me11-checkpoint-05-final.json')
result['Me11_manifest']=[{'path':name,'expected':h,'actual':sha(E/name)}for name,h in cp['files'].items()]
result['Me11_manifest_passed']=all(x['expected']==x['actual']for x in result['Me11_manifest'])
ref=read(E/'integration-round2/Me11-reference-preservation-after.json')
result['protected_files']=[{'path':x['path'],'expected':x['expected'],'actual':sha(Path(x['path']))}for x in ref['files']]
streams=[]
for x in ref['Strict_streams']:
    h=hashlib.sha256();n=0
    with gzip.open(x['path'],'rb')as f:
        while b:=f.read(1024*1024):h.update(b);n+=len(b)
    streams.append({'path':x['path'],'expected':x['uncompressed_sha256'],'actual':h.hexdigest(),'expected_bytes':x['uncompressed_bytes'],'actual_bytes':n})
result['Strict_streams']=streams
result['frozen_masters']=[{'path':x['path'],'expected':x['expected'],'actual':sha(Path(x['path']))}for x in ref['R10d_frozen_disks']]
result['reconstruction_checks']=[]
for tag in ['me-apps-11','fe-appdata-8']:
    require('system-night-start-stream-verify-'+tag,0)
    case=E/'windows'/tag;c=read(case/'disk-checkpoint-closed.json')
    assert c['native_guest_shutdown'] and c['reconstruction_byte_for_byte_verified']
    base=Path(c['base_path']);image=case/'disk.img';pack=case/'disk-checkpoint.zlibdelta'
    assert sha(base)==c['base_sha256'] and sha(pack)==c['pack_sha256']
    rows={x['image_offset']:x for x in c['rows']};h=hashlib.sha256();n=0
    with base.open('rb')as source,image.open('rb')as target,pack.open('rb')as f:
        for at in range(0,c['logical_bytes'],c['block_bytes']):
            b=source.read(c['block_bytes']);expected=target.read(c['block_bytes'])
            if at in rows:
                r=rows[at];f.seek(r['pack_offset']);b=zlib.decompress(f.read(r['compressed_bytes']))
                assert len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']
            assert b==expected,(tag,at);h.update(b);n+=len(b)
    assert n==c['logical_bytes'] and h.hexdigest()==c['target_sha256']
    result['reconstruction_checks'].append({'case':tag,'bytes':n,'target_SHA256':h.hexdigest(),'base_SHA256':c['base_sha256'],'pack_SHA256':c['pack_sha256'],'full_byte_equality':True,'new_RAW_created':False})
result['protected_passed']=all(x['expected']==x['actual']for x in result['protected_files']+result['frozen_masters']+streams)and all(x['expected_bytes']==x['actual_bytes']for x in streams)
result['passed']=result['protected_passed']and result['Me11_manifest_passed']
result['completed_UTC']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(N/'baseline-verification.json').open('x').write(json.dumps(result,indent=2))
print(json.dumps({'Me11_manifest':result['Me11_manifest_passed'],'protected':result['protected_passed'],'full_reconstructions':len(result['reconstruction_checks']),'passed':result['passed']}),flush=True)
