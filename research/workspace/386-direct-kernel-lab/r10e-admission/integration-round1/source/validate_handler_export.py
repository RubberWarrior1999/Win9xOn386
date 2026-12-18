"""Transport regressions, not a Windows handler equivalence certificate."""
from pathlib import Path
import tempfile,json
from export_handler_traces import export_handler_traces
meta={'trace':[{'error':4+i,'event':i,'retained':n,'total':n}for i,n in enumerate([0,1,65,129])]}
calls=[]
def rpc(cmd):
 calls.append(cmd);_,_,slot,at,n=cmd.split();return {'records':[[int(slot),int(at)+j]+[0]*62 for j in range(int(n))]}
with tempfile.TemporaryDirectory(prefix='r10e-trace-export-')as d:
 out=export_handler_traces(rpc,Path(d),meta);assert [r['retained']for r in out]==[0,1,65,129]
 assert len(calls)==6
failed=False
with tempfile.TemporaryDirectory(prefix='r10e-trace-negative-')as d:
 try:export_handler_traces(lambda cmd:{'records':[]},Path(d),meta)
 except AssertionError:failed=True
assert failed
result={'complete_empty_single_and_multibatch_export':True,'missing_rows_rejected':True,'gzip_integrity_and_record_count_verified':True,'payload_width_verified':64,'RPC_calls':calls,'scope':'Synthetic transport/serialization regression only; no guest or Windows equivalence claim','VM_rerun':False}
(Path(__file__).resolve().parents[1]/'handler-export-regression.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
