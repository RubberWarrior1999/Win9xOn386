from pathlib import Path
import json,hashlib,collections
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r6');O=P/'boolean-v2';catalog={};decoder=json.JSONDecoder();malformed=0;recovered=0
log=O/'SMT-proofs.jsonl'
if log.exists():
 for line in log.open(encoding='utf-8'):
  try:objects=[json.loads(line)]
  except json.JSONDecodeError:
   malformed+=1;objects=[];position=0
   while(position:=line.find('{"id":',position))>=0:
    try:value,end=decoder.raw_decode(line,position);objects.append(value);recovered+=1;position=end
    except json.JSONDecodeError:position+=6
  for value in objects:
   if 'certificate'in value:
    h=hashlib.sha256(json.dumps(value['certificate'],sort_keys=True).encode()).hexdigest();assert h==value['id'];catalog[h]={'method':'compositional certificate','certificate':value['certificate'],'certificate_sha256':h}
   elif'query'in value:
    h=hashlib.sha256(value['query'].encode()).hexdigest();assert value.get('query_sha256',h)==h;catalog[value['id']]={'method':'per-instance SMT query','query_sha256':h,'query':value['query'],'result':value['result']}
for file in(O/'proofs').glob('*.smt2'):
 query=file.read_text();catalog.setdefault(file.stem,{'method':'legacy per-instance SMT query','query_sha256':hashlib.sha256(query.encode()).hexdigest(),'query_file':'proofs/'+file.name,'reference_note':'The early field called smt2_sha256 was a proof identifier that included the recipe; this index supplies the actual query digest.'})
referenced=collections.Counter();missing=collections.Counter();instances=0
for file in O.glob('*.json'):
 if len(file.stem)!=64:continue
 r=json.loads(file.read_text())
 for s in r.get('sites',[]):
  for a in s['alternatives']:
   pr=a['proof'];key=pr.get('proof_id',pr.get('smt2_sha256'));instances+=1;referenced[key]+=1
   if key not in catalog:missing[key]+=1
out={'references_to_candidate_proofs':instances,'unique_referenced_proofs':len(referenced),'proofs_resolved':len(referenced)-len(missing),'missing_proof_ids':dict(missing),'malformed_attempt_log_lines':malformed,'complete_records_recovered_from_interrupted_lines':recovered,'index':{key:{**catalog[key],'candidate_reference_count':count}for key,count in referenced.items()if key in catalog},'scope':'Integrity/resolution index, not a new claim of Windows reachability or permission to apply candidates. The source log and original early query files remain intact.'}
(O/'proof-index.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items()if k!='index'}),flush=True)
assert not missing,'Candidate proof references need reconstruction before final documentation'
