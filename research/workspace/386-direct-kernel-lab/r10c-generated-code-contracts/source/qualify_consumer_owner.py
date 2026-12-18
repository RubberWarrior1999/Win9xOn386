from pathlib import Path
import json,hashlib,sys,struct
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts'
sys.path.insert(0,str(B/'source'))
from vm_support import fat_class
from ne_fastload import parse
disk=B/'generated-block-retired/original-am386/disk.img';f=fat_class()(disk)
try:raw=f.read('WINDOWS/SYSTEM/CIRRUS.DRV')
finally:f.close()
assert raw;digest=hashlib.sha256(raw).hexdigest();ne=parse(raw);s=ne['segments'][2];body=raw[s['file_start']:s['file_start']+s['file_body_size']]
owners=json.loads((O/'copy-consumer-owners.json').read_text())
for r in owners['consumers']:
    loaded=bytes.fromhex(r['loaded_bytes']);assert body[r['offset']:r['offset']+len(loaded)]==loaded
    r['installed_guest_CIRRUS_full_SHA256']=digest;r['installed_segment3_matches_loaded_window']=True;r['installed_source_disk']=str(disk);r['matching_complete_file_candidates']=[m for m in r['exact_matches'] if m['sha256']==digest]
    assert r['matching_complete_file_candidates']
owners['installed_owner_qualified']=True
(O/'copy-consumer-owners.json').write_text(json.dumps(owners,indent=2),encoding='utf-8')
print('Qualified both loaded consumers against full installed CIRRUS.DRV SHA256',digest,flush=True)
