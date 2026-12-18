from pathlib import Path
import collections,importlib.util,json,runpy
H=Path(__file__).parent
runpy.run_path(str(H/'win9x-refine-audit.py'),run_name='__main__')
s=importlib.util.spec_from_file_location('classifier',H/'win9x-classify-candidates.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
p=c.O/'PE-decisions.json';rows=json.loads(p.read_text())
for row in rows:
 pe=None
 for site in row['sites']:
  if 'cmpxchg'not in site['instruction']or site['decision'].startswith(('not-reached','ambiguous')):continue
  if pe is None:pe=c.pefile.PE(row['path'])
  at=int(site['address'],0);i=next(c.MD.disasm(pe.get_data(at,15),at))
  site['loop']=c.classify_loop(pe,i);site['decision']=site['loop']['kind']
p.write_text(json.dumps(rows,indent=2))
counts=collections.Counter(site['decision']for row in rows for site in row['sites'])
report={'operators_reviewed':['inc','dec','add','sub','and','or','xor','not','neg','bts','btr','btc'],
        'PE_decisions':dict(counts),'LE_decisions':dict(collections.Counter(x['classification']['kind']for x in json.loads((c.O/'LE-loop-decisions.json').read_text()))),
        'scope':'Canonical same-target dword CAS retry patterns; complex or ambiguous control flow remains unmodified. No claim that every possible equivalent algorithm was recognized.'}
(c.O/'operator-review.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2),flush=True)
