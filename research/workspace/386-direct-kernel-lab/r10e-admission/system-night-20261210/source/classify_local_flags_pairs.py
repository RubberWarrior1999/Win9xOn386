"""Close triage of the existing29 rooted local pairs; no new-site catalogue."""
from pathlib import Path
import json,hashlib,collections,datetime
N=Path(__file__).resolve().parents[1];index=json.loads((N/'core-LE-qualified-index.json').read_text())
rows=[];counts=collections.Counter()
for module in index['qualified_modules']:
 graph=json.loads(Path(module['path']).read_text())
 for pair in graph['local_FLAGS_pairs']:
  body=[r['asm'].strip() for r in pair['body']]
  if 'cli' in body:
   kind='IF_restore_required'
   reason='For reachable entry IF1, CLI changes IF to0. LAHF/SAHF cannot restore IF; preserve the critical section and original FLAGS restoration. IF0 on every entry has not been demonstrated.'
  elif module['name']=='vpicd.vxd' and any(r.startswith('btc dword ptr [esp]') for r in body):
   assert 'mov ebx, 0x15' in body
   kind='CPU_detection_diagnostic_veto'
   reason='The body toggles bit21 in the saved FLAGS image. It is part of CPU capability detection, not redundant arithmetic FLAGS saving. Preserve the diagnostic and its intentional results.'
  elif module['name']=='VMM' and body==['mov al, byte ptr [edx + 1]','mov byte ptr [edi - 0x32], al']:
   kind='context_stack_restore_protected'
   reason='The original surrounding path switches ESP from [EDX+8], clears that saved ESP and subsequently POPs GS,FS and all GPRs. Do not infer ordinary dead scratch-stack lifetime or fault context from the two flag-neutral MOVs.'
  elif module['name']=='ios.vxd' and body==['mov eax, 1']:
   kind='IOS_conditional_local_contract'
   reason='Decoded semantic proof and32768 normal alternative pairs exist; inactive stack residue, lifetime/fault/async, all entries/observers and timing/frequency still gate admission.'
  else:raise ValueError(('new unclassified pair',module,pair))
  rows.append({'system':module['system'],'module':module['name'],'object':pair['object'],
   'push_offset':pair['push_offset'],'pop_offset':pair['pop_offset'],'body':body,'classification':kind,'reason':reason,
   'qualified_module_report':module['path'],'qualified_report_SHA256':module['sha256'],
   'same_pair_not_retested':True,'binary_admitted':False})
  counts[kind]+=1
assert len(rows)==29 and counts['IF_restore_required']==22
result={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pairs':rows,'counts':dict(counts),
 'existing_negative_contract':'FLAGS-contract-matrix.json, IF-modified negative; no duplicate solver/machine run needed for the same missing IF restoration',
 'closed':'All29 existing rooted pairs have an explicit acceptance/veto path; none is promoted because its arithmetic body alone looks redundant.',
 'proof_for_IOS':'IOS-FLAGS-derived-semantic-proof.json','new_binary_admissions':0,'Windows_or_ISO_modified':False}
(N/'FLAGS-local-pair-triage.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(dict(counts)))
