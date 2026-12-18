"""Audit the retained control workload; only the existing P5 instruction family."""
from pathlib import Path
import sys,collections,zlib,gzip,struct
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
R=E/'integration-round2';case=E/'windows/me-apps-10'
assert read('windows/me-apps-10/results.json')['native_shutdown_verified']
meta=read('windows/me-apps-10/generated-objects.json');index=read('windows/me-apps-10/generated-object-index.json')
assert sha(case/'generated-object-bytes.zlibpack')==index['pack_sha256']
prefix=bytes.fromhex('6626890783c70281c7');totals=collections.Counter();good=[];bad=[];sites=[];contents={};byphase=collections.Counter()
with (case/'generated-object-bytes.zlibpack').open('rb') as pack:
 for obj in meta['objects']:
  n=obj['index'];ret=read(f'windows/me-apps-10/objects/retirement-{n:04}.json');freq=read(f'windows/me-apps-10/objects/frequency-{n:04}.json')
  valid=not(ret['overflow'] or freq['overflow'] or obj['fetch_windows_mismatched'] or obj['fetches_outside_snapshot']) and sum(v for pc,v in freq['sites'])==ret['retired'] and ret['pre_instruction_fetches']==ret['retired']+ret['aborted']+ret['partial_REP']
  if not valid:bad.append(n);continue
  good.append(n);byphase[obj['phase']]+=1
  for name in ['retired','aborted','partial_REP','pre_instruction_fetches']:totals[name]+=ret[name]
  digest=obj['content_sha256']
  if digest not in contents:
   row=index['hashes'][digest];pack.seek(row['pack_offset']);body=zlib.decompress(pack.read(row['compressed_bytes']))
   assert len(body)==row['bytes'] and hashlib.sha256(body).hexdigest()==digest;contents[digest]=body
  body=contents[digest];frequencies=dict(freq['sites']);start=0
  while (at:=body.find(prefix,start))>=0:
   start=at+1
   if at+13>len(body) or not frequencies.get(at,0):continue
   use32=bool(obj['first_entry'][4]&0x40)
   sites.append({'object':n,'birth_phase':obj['phase'],'PC':hex(at),'captured_entry_USE32':use32,'content_SHA256':digest,'stride_immediate':hex(struct.unpack_from('<I',body,at+9)[0]),'retired_store_starts':frequencies[at],'following_ADD2_retired':frequencies.get(at+4,0),'following_ADD_stride_retired':frequencies.get(at+7,0),'code':body[at:at+13].hex(),'original_exact_270_instance':body[at+9:at+13]==bytes.fromhex('70020000'),'generator_descriptor_provenance_not_newly_closed':True})
pf=collections.Counter()
with gzip.open(case/'full-generated-PF.jsonl.gz','rt',encoding='utf-8') as f:
 for line in f:
  row=json.loads(line);pf['records']+=1
  pf['return_and_retry_observed']+=bool(row['return_kind']==1 and row['retry_seen'] and row['retry_ok'])
exact=[r for r in sites if r['original_exact_270_instance'] and r['captured_entry_USE32']]
out={'UTC':now(),'UID':read('windows/me-apps-10/preparation.json')['run_id'],'CPU':'Am386DX40','workload':'Native boot, diagnostics, unchanged original Chaves initialization/menu/fight/cleanup; Am386 observation, not gameplay-only performance','retained_objects':len(meta['objects']),'dropped_objects':meta['dropped'],'qualified_retained_objects':len(good),'failed_accounting_objects':bad,'qualified_objects_by_birth_phase':dict(byphase),'qualified_totals':dict(totals),'qualified_content_hashes':len(contents),'PF':dict(pf),'exact_existing_P5_270_retired_store_starts':sum(r['retired_store_starts'] for r in exact),'existing_P5_family_parameterized_stride_sites':sites,'scope_censored':bool(meta['dropped']),'new_catalogue_candidates':0,'new_Windows_optimizations':0,'whole_workload_coverage_certified':False,'limitations':['P5 family has the original opcodes and parameterized ADD immediate; this is observation, not a new admitted transform.','Retired first-store counts do not prove full region completion, all lifetimes or globally valid preconditions.','USE32 refers to captured first entry, not a proof of descriptor immutability throughout every lifetime.','Dropped objects are missing evidence, not zero execution. Birth phase does not partition later execution frequency.','No new liveness, alias, exception recovery, 386 eligibility or generator contract is closed by these counts.','No Intel/86Box/Windows cycle saving is inferred from the retained instruction counts.']}
dest=R/'Me10-instrument-scope-reconciliation.json';assert not dest.exists();write('integration-round2/Me10-instrument-scope-reconciliation.json',out)
print({k:v for k,v in out.items() if k not in ['existing_P5_family_parameterized_stride_sites','limitations']})
