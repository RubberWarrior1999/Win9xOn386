"""Collect missing unresolved-transfer witnesses from the exact same rooted CFG.
Justification: prior accepted summary saved counts, not these predecessor paths.
No remeasurement, binary write, or universal entry-closure claim.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE
s=(N/'source/audit_core_le.py').read_text();s=s[:s.index('def main():')]
s=s.replace('from le_readonly import LE,modules','from le_readonly_v3 import LE,modules').replace('def audit(le):','def audit(le,extra_roots):')
needle=' seen={};parents={};transfers=[];services=[];special=[];reads=[];budget=200000';assert s.count(needle)==1;s=s.replace(needle,' seeds.update(extra_roots)\n'+needle)
needle=" return {'DDB':ddb";assert s.count(needle)==1
addition=""" witnesses=[]
 for t in transfers:
  if t['targets']:continue
  key=(t['object'],int(t['offset'],16));trail=[];visited=set()
  for _ in range(40):
   if key in visited or key not in seen:break
   visited.add(key);parent,why=parents[key]
   refs=[r for k,r in le.fixups.items() if k[0]==key[0] and key[1]<=k[1]<key[1]+seen[key]['size']]
   trail.append({'object':key[0],'offset':hex(key[1]),'instruction':seen[key],'via':why,'operand_fixups':refs})
   if parent is None:break
   key=parent
  witnesses.append({**t,'one_reverse_rooted_path':trail,'all_reaching_definitions_not_inferred':True})
 return {'unresolved_contexts':witnesses,'DDB':ddb"""
s=s.replace(needle,addition)
ns={'__file__':str(__file__),'__name__':'CFG_context_library'};exec(compile(s,'rooted-CFG-with-unresolved-witnesses','exec'),ns)
contracts=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text());old=json.loads((N/'Win32-compare-expanded-entry-audit.json').read_text());rows=[]
for module in contracts['modules']:
 raw=Path(module['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==module['source_sha256'];le=LE(raw)
 table=module['Win32_registration'];o,a=table['table'];roots={}
 for k in range(table['count']):
  t=le.target(o,a+8*(k+1))
  if t:roots[tuple(t)]='registered Win32 function '+hex(k)
 graph=ns['audit'](le,roots);expected=next(x for x in old['modules'] if x['system']==module['system'])
 assert graph['rooted_instruction_count']==expected['rooted_instruction_count'] and graph['unresolved_transfers']==expected['unresolved_transfers']
 rows.append({'system':module['system'],'source_SHA256':module['source_sha256'],'same_rooted_instruction_count':graph['rooted_instruction_count'],
  'unresolved_transfers':graph['unresolved_transfers'],'witnesses':graph['unresolved_contexts']})
r={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reason_for_new_traversal':'Prior accepted graph summaries did not retain missing predecessor witnesses needed to classify the15unresolved transfers.',
 'modules':rows,'same_accepted_counts_verified':True,'global_indirect_closure':False,'Windows_or_ISO_modified':False}
p=N/'Win32-compare-unresolved-contexts.json';assert not p.exists();p.write_text(json.dumps(r,indent=2),encoding='utf-8')
print(json.dumps([{'system':r['system'],'unresolved':r['unresolved_transfers']} for r in rows]))
