"""Qualify new UI data without calling failed extraction a game workload."""
from pathlib import Path
import sys,json,gzip,hashlib
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
s=(E/'integration-round1/source/analyze_me_binding.py').read_text().replace('me-graphics-9','me-apps-4').replace('integration-round1/Me-generated-code-validation.json','integration-round2/Explorer-generated-code-validation.json')
s=s.replace("'handler_trace_instructions_not_exported_in_this_run':scope['trace']","'handler_trace_metadata':scope['trace']").replace("'missing_handler_trace_payload_is_instrument_evidence_gap_not_Windows_failure':True","'missing_handler_trace_payload':False,'workload':'Explorer delayed painting and background UI; extraction failed before game launch, zero game API records'")
exec(compile(s,'same-retirement-and-bridge-qualification','exec'),{'__file__':str(E/'integration-round2/source/analyze_explorer_generated.py'),'__name__':'qualified_UI_observer'})
case=E/'windows/me-apps-4';exports=read('windows/me-apps-4/handler-trace-export.json');assert exports['export_complete'];trace_rows=[]
for row in exports['traces']:
 p=Path(row['path']);assert sha(p)==row['sha256']
 with gzip.open(p,'rt',encoding='utf-8')as f:n=sum(1 for line in f)
 assert n==row['retained'];trace_rows.append({'error':row['error'],'rows':n,'total':row['total'],'truncated':row['trace_truncated_in_emulator']})
meta=read('windows/me-apps-4/generated-objects.json');idx=read('windows/me-apps-4/generated-object-index.json');needle=bytes.fromhex('6626890783c70281c770020000');sites=[]
with(case/'generated-object-bytes.zlibpack').open('rb')as pack:
 for obj in meta['objects']:
  r=idx['hashes'][obj['content_sha256']];pack.seek(r['pack_offset']);body=zlib.decompress(pack.read(r['compressed_bytes']));assert hashlib.sha256(body).hexdigest()==obj['content_sha256'];freq=dict(read(f"windows/me-apps-4/objects/frequency-{obj['index']:04}.json")['sites']);at=0
  while True:
   at=body.find(needle,at)
   if at<0:break
   if freq.get(at):sites.append({'object':obj['index'],'offset':hex(at),'completed_starts':freq[at],'code_sha256':obj['content_sha256']})
   at+=1
write('integration-round2/Explorer-P5-existing-pattern-frequency.json',{'UTC':now(),'workload':'Me4 Explorer/UI, NOT Street Chaves','exact_existing_P5_pattern':needle.hex(),'sites':sites,'completed_starts':sum(r['completed_starts']for r in sites),'handler_payloads_verified':trace_rows,'new_candidates':0,'admission':False})
print('Existing exact P5 starts in Me UI:',sum(r['completed_starts']for r in sites),'trace payloads',trace_rows,flush=True)
