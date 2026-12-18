"""Scoped loop-rank proof for the observed original loading loop; not a patch."""
from pathlib import Path
import sys,json,hashlib,datetime
R=Path(__file__).resolve().parents[1];P=R.parents[1]
sys.path.insert(0,str(P/'r10-performance-integration/tools/python'))
from z3 import *
evidence=R/'Me9-pending-collection-progress-proof.json';e=json.loads(evidence.read_text());assert e['derived_loop_bound_at_entry']==78 and e['saved_parent_ESI_item_index']==39 and e['saved_parent_EBX_items_remaining_including_current']==39
I,B=BitVecs('item_index items_remaining',32);N=BitVecVal(78,32);Ip=I+1;Bp=B-1
pre=And(ULT(I,N),B==N-I,UGE(B,1),ULE(B,N))
claims={'invariant_after_original_INC_DEC':Bp==N-Ip,'unsigned_rank_decreases':ULT(Bp,B),'no_index_wrap':ULE(Ip,N),'last_iteration_reaches_zero':Implies(B==1,Bp==0)}
results=[]
for name,claim in claims.items():
 s=Solver();s.add(pre,Not(claim));path=R/('Me9-collection-'+name+'.smt2');path.write_text(s.to_smt2(),encoding='utf-8');result=s.check();assert result==unsat;results.append({'claim':name,'result':str(result),'SMT2':path.name,'SHA256':hashlib.sha256(path.read_bytes()).hexdigest()})
s=Solver();clobbered=BitVec('callback_clobbered_remaining',32);s.add(pre,clobbered==B+1);bad=s.check();assert bad==sat
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'evidence_SHA256':hashlib.sha256(evidence.read_bytes()).hexdigest(),'original_loop':'461F38: Count->EBX,ESI=0; bodyCALL461DCC,CALL46182C; INC ESI; DEC EBX; JNE','results':results,'negative_callback_clobber_model':str(s.model()),'scope':['Loop bound78 and live index39/remain39 only.','Every called operation must return normally and preserve callee-saved EBX/ESI/EDI; exceptions or hangs are not assumed impossible.','Proof does not establish global collection writer exclusion, whole startup completion, menu or audio.','No loop operations were eliminated, changed or reordered.'],'new_optimization':False};(R/'Me9-observed-collection-rank-proof.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps({'claims':[(v['claim'],v['result'])for v in results],'negative_callback_clobber':str(bad)}))
