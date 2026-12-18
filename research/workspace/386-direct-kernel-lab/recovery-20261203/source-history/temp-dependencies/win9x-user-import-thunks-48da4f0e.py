from pathlib import Path
import json,collections
source=Path(__file__).with_name('win9x-user-cas-audit.py');ns={'__file__':str(source)}
exec(source.read_text().split('out=[];helpers=[];callers=[];checked=0')[0],ns)
globals().update(ns)
out=json.loads((O/'raw-user-CMPXCHG.json').read_text());callers=json.loads((O/'CAS-callers.json').read_text());prior={(c['system'],c['file'],c['call_rva'])for c in callers}
exec(source.read_text().split('# Consumers importing CAS but containing no opcode also require caller review.')[1].split("(O/'raw-user-CMPXCHG.json')")[0])
dedup={}
for c in callers:dedup.setdefault((c['system'],c['file'],c['call_rva']),c)
callers=list(dedup.values());(O/'CAS-callers.json').write_text(json.dumps(callers,indent=2))
summary=json.loads((O/'audit-summary.json').read_text());summary.update(CAS_helper_or_import_calls=len(callers),caller_loops=sum(x['loop']is not None for x in callers));(O/'audit-summary.json').write_text(json.dumps(summary,indent=2))
extra=[c for c in callers if(c['system'],c['file'],c['call_rva'])not in prior]
print(json.dumps({'added_import_thunk_calls':len(extra),'new_loops':[{'system':c['system'],'file':c['file'],'rva':c['call_rva'],'loop':c['loop']}for c in extra if c['loop']]},indent=2))
