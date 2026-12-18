"""Replay shared zero-fill theorems; check each newly selected runtime witness."""
from pathlib import Path
import sys,json,hashlib
from model_review import z3,P,O
C=P/'r10c-generated-code-contracts';tag=sys.argv[1];case=O/'windows'/tag
shared=[]
for name in ['USE16-REP-STOSD-byte-coverage.smt2','zero-fill-kills-old-code-byte-dependence.smt2']:
 p=C/'proofs'/name;assert p.exists();forms=z3.parse_smt2_file(str(p));f=z3.Solver();f.add(*list(forms)[:-1]);assert f.check()==z3.sat;q=z3.Solver();q.add(*forms);assert q.check()==z3.unsat;shared.append({'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'domain':'sat','counterexample_query':'unsat','duplicated':False})
a=json.loads((case/'runtime-buffer-contract-analysis.json').read_text());stores={r['index']:r for r in json.loads((case/'buffer-rep-stores.json').read_text())['stores']};used=sorted({r['covering_completed_store_after_generation'] for r in a['write_before_read'] if r['covering_completed_store_after_generation'] is not None});valid=[];unsupported=[]
for i in used:
 s=stores[i];ok=s['completed'] and not s['DF'] and s['opcode']==0xab and s['unit']==4 and s['address_mask']==65535 and s['before'][22]==0 and s['start']+s['length']<=65536 and s['after'][29]&65535==s['start']+s['length'] and not s['after'][23]&65535 and s['before'][29]&0xffff0000==s['after'][29]&0xffff0000 and s['before'][23]&0xffff0000==s['after'][23]&0xffff0000
 (valid if ok else unsupported).append(i)
report={'case':tag,'shared_theorems_replayed_without_duplication':shared,'selected_complete_bulk_stores':len(used),'qualified_zero_fill_witnesses':len(valid),'other_store_witnesses_require_separate_contract':unsupported,'observed_object19_copy_ranges':len(a['write_before_read']),'ranges_without_same_base_same_CR3_post_generation_store':sum(r['covering_completed_store_after_generation'] is None for r in a['write_before_read']),'first_writer_windows_dropped':a['summary']['buffer_change_drops'],'bulk_stores_dropped':a['summary']['bulk_store_drops'],'claim':'Only the cleared bytes lose dependence on their earlier code content at the reset boundary. Subsequent dataflow, other aliases, all consumers and permanent helper allocation are not certified.','persistent_helper_bytes_approved':0,'Windows_integration_approved':False}
(case/'zero-coverage-review.json').write_text(json.dumps(report,indent=2));print(report,flush=True)
