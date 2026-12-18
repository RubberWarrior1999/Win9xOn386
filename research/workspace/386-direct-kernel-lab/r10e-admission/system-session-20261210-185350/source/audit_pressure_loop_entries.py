"""Reuse qualified CFG edges; distinguish narrow entry evidence from closure."""
from pathlib import Path
import sys,json,hashlib,datetime
S=Path(__file__).resolve().parents[1];E=S.parent;N=E/'system-night-20261210';P=E.parent
sys.path.insert(0,str(N/'source'));from le_readonly_v3 import LE,modules
idx=json.loads((N/'core-LE-v3-qualified-index-r2.json').read_text());reports=[]
for system in ['98fe','98se','me']:
 q=next(x for x in idx['qualified_modules'] if x['system']==system and x['name']=='VMM');p=Path(q['path']);assert hashlib.sha256(p.read_bytes()).hexdigest()==q['sha256']
 r=json.loads(p.read_text());raw=Path(r['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==r['source_sha256'];le=LE(raw,dict(modules(raw))['VMM'])
 signature=bytes.fromhex('56578b7c240c33f68bc74f85c0');hits=[]
 for o,data in le.buffers.items():
  a=data.find(signature)
  while a>=0:hits.append([o,a]);a=data.find(signature,a+1)
 row=dict(system=system,qualified_CFG=str(p),qualified_CFG_SHA256=q['sha256'],source_SHA256=r['source_sha256'],pattern_matches=hits,
          no_new_CFG_traversal=True,pattern_alone_is_not_code_evidence=True)
 if system=='me':
  assert hits==[[1,0xe35b]]
  begin,end=0xe363,0xe36a
  inside=lambda t:t and t[0]==1 and begin<=t[1]<end
  interior=lambda t:inside(t) and t[1]!=begin
  transfers=[t for t in r['indirect_and_direct_transfers'] if any(inside(x) for x in t['targets'])]
  refs=[f for f in le.records if inside(f['target'])];roots=[x for x in r['roots'] if inside([x['object'],int(x['offset'],16)])]
  reads=[x for x in r['code_read_operands'] if inside(x.get('target'))]
  physical=le.page_provenance[1,begin//le.page_size]
  assert all(not any(interior(t) for t in x['targets']) for x in transfers)
  assert not [x for x in refs if interior(x['target'])]
  assert not roots and not reads
  assert len(transfers)==1 and transfers[0]['object']==1 and transfers[0]['offset']=='0xe391' and transfers[0]['targets']==[[1,begin]]
  native=json.loads((E/'windows/me-system-12/NMI-after-basic-binding.json').read_text())['snapshot']['VMM']['object1_base']
  assert native&4095==0 and (native+begin)&4095<=4089
  row.update(candidate=[1,begin,end],known_incoming=transfers,fixup_targets=refs,declared_roots=roots,known_code_reads=reads,
   original_callers=[x for x in r['indirect_and_direct_transfers'] if [1,0xe35b] in x['targets']],
   live_object1_base_from_independent_DDB=native,computed_candidate_linear=native+begin,
   live_candidate_bytes_not_read=True,physical_file_offset=physical['file_start']+begin%le.page_size,
   source_page_provenance=physical,unresolved_transfers_module=r['unresolved_transfers'],global_entry_or_observer_closure=False)
 reports.append(row)
out=dict(UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),modules=reports,
 matches_only_in_Me=True,remaining=['Unresolved computed/external entries and code observers','Actual candidate bytes and residency in current Windows',
 'Recovery equivalence with deadEAX and native timing/frequency'],admitted=False,Windows_or_ISO_modified=False)
(S/'VMM-pressure-loop-entry-audit.json').open('x').write(json.dumps(out,indent=2));print(json.dumps(dict(Me_known_loop_entry_only=True,FE_SE_signature_matches=0,admitted=False)))
