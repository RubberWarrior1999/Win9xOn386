"""Classify raw audio matches and add only selected active-payload identities."""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
import pefile
parent=json.loads((N/'Me-private-Interlocked-cross-module-reference-scan.json').read_text())
known={x['SHA256'] for x in parent['inventory']};targets={int(k,16):v for k,v in parent['target_addresses'].items()}
classified=[]
for hit in parent['external_raw_hits']:
 p=Path(hit['identity']['representative_path']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==hit['identity']['content_SHA256']
 assert b[:4]==b'RIFF' and b[8:12]==b'WAVE' and struct.unpack_from('<I',b,4)[0]+8==len(b)
 a=12;owner=None
 while a+8<=len(b):
  tag=b[a:a+4];size=struct.unpack_from('<I',b,a+4)[0];assert a+8+size<=len(b)
  if a+8<=int(hit['offset'],16)<a+8+size:owner=(tag,a+8,size)
  a+=8+size+(size&1)
 assert owner and owner[0]==b'data'
 classified.append(dict(hit=hit,RIFF_WAVE_payload_chunk_start=hex(owner[1]),payload_bytes=owner[2],
  classification='Raw target-value coincidence in WAVE sample data, not evidence of an executable address reference'))
review=next(x for x in json.loads((N/'KERNEL32-active-ISO-native-route-review.json').read_text())['modules'] if x['system']=='me')
media=next(x for x in json.loads((N/'Active-ISO-VWIN32-and-CPU-loader-identity.json').read_text())['modules'] if x['system']=='me')
extra=[(Path(review['payload_content_reference']),review['payload_SHA256'],'active KERNEL32'),
 (Path(media['VWIN32']['reference']),media['VWIN32']['SHA256'],'active VWIN32'),
 (Path(media['VMM32']['reference']),media['VMM32']['SHA256'],'active VMM32')]
added=[]
for p,h,label in extra:
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h
 hits=[]
 for value,name in targets.items():
  needle=struct.pack('<I',value);a=b.find(needle)
  while a>=0:hits.append(dict(offset=hex(a),value=hex(value),name=name));a=b.find(needle,a+1)
 added.append(dict(label=label,path=str(p),SHA256=h,already_covered_by_parent_content_hash=h in known,
  new_physical_literal_matches=hits if h not in known else [],
  note='Physical selected payload scan only when new. Parent logical coverage reused only for identical content hash; no new LE decoding claimed.'))
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'parent_SHA256':hashlib.sha256((N/'Me-private-Interlocked-cross-module-reference-scan.json').read_bytes()).hexdigest(),
 'audio_matches_classified':classified,'selected_active_payloads':added,
 'result':'No external executable-reference evidence established by the six original raw matches; two external matches are WAVE sample bytes. Four are stock KERNEL32 initializer immediates.',
 'remaining':['Computed/split/encoded/generated references','Complete active-ISO payload identity mapping, not inferred from stock names','Live indirect entries and writers'],
 'global_entry_closure':False,'ISO_disks_modified':False,'no_new_media_or_extraction':True}
p=N/'Me-private-Interlocked-cross-reference-scope-qualification.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps({'audio_payload_matches':len(classified),'selected_active_payloads':[{'label':x['label'],'parent_hash_covered':x['already_covered_by_parent_content_hash'],'new_raw_matches':len(x['new_physical_literal_matches'])} for x in added]}))
