"""Expand CFG roots to all actually registered Win32 functions. No binary edits."""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python')]
from le_readonly_v3 import LE
s=(N/'source/audit_core_le.py').read_text()
s=s.replace('from le_readonly import LE,modules','from le_readonly_v3 import LE,modules')
s=s.replace("closing=datetime.datetime.fromisoformat(json.loads((N/'SESSION.json').read_text())['closing_window_UTC'])",'closing=None')
assert s.count('def audit(le):')==1;s=s.replace('def audit(le):','def audit(le,extra_roots):')
needle=' seen={};parents={};transfers=[];services=[];special=[];reads=[];budget=200000'
assert s.count(needle)==1;s=s.replace(needle,' seeds.update(extra_roots)\n'+needle)
namespace={'__file__':str(__file__),'__name__':'expanded_cfg_library'}
exec(compile(s,'preserved-CFG-with-additional-registration-roots','exec'),namespace)
contract=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text());rows=[]
for module in contract['modules']:
 raw=Path(module['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==module['source_sha256'];le=LE(raw)
 registration=module['Win32_registration'];o,a=registration['table'];roots={};table=[]
 for k in range(registration['count']):
  field=a+8*(k+1);t=le.target(o,field)
  if t:
   roots[tuple(t)]='registered Win32 function '+hex(k)
   table.append({'ordinal':hex(k),'cell':[o,hex(field)],'target':[t[0],hex(t[1])]})
 graph=namespace['audit'](le,roots);w=next(w for w in module['workers'] if w['ordinal']=='0x5a')
 start=w['target'][1];end=start+32;boundary=start+20
 def inside(t):return t and t[0]==1 and start<=t[1]<end
 targets=[]
 for r in le.records:
  if inside(r['target']):targets.append(r)
 transfers=[]
 for t in graph['indirect_and_direct_transfers']:
  relevant=[u for u in t['targets'] if inside(u)]
  if relevant:transfers.append(t)
 reads=[r for r in graph['code_read_operands'] if inside(r['target'])]
 roots_inside=[r for r in graph['roots'] if inside((r['object'],int(r['offset'],16)))]
 moved_fixup_targets=[r for r in targets if r['target'][1]>=boundary]
 unexpected_transfers=[]
 for t in transfers:
  if t['object']==1 and int(t['offset'],16)==start+20 and t['targets']==[(1,start+26)]:continue
  unexpected_transfers.append(t)
 rows.append({'system':module['system'],'source_SHA256':module['source_sha256'],
  'Win32_registered_count':registration['count'],'registered_nonzero_targets':len(table),
  'distinct_additional_function_roots':len(roots),'registered_table':table,
  'rooted_instruction_count':graph['rooted_instruction_count'],'unresolved_transfers':graph['unresolved_transfers'],
  'budget_exhausted':graph['budget_exhausted'],'candidate_object':1,'candidate_range':[hex(start),hex(end)],
  'roots_into_candidate':roots_inside,'all_relocation_targets_into_candidate':targets,
  'fixup_targets_into_moved_suffix':moved_fixup_targets,'rooted_transfers_into_candidate':transfers,
  'unexpected_transfers_into_candidate':unexpected_transfers,'rooted_code_reads_into_candidate':reads,
  'known_local_interior_JNE_retargeted_by_compact_recipe':True,
  'global_indirect_or_code_observer_closure':False,
  'remaining':['unresolved register/indexed transfers','computed or externally supplied code pointers',
   'runtime initialization/self-modification','unrooted tables/copy sources and external module references']})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,
 'scope':'all normal DDB roots plus all101 registered Win32 table entries, not a claim of universal reachability',
 'source_auditor_SHA256':hashlib.sha256((N/'source/audit_core_le.py').read_bytes()).hexdigest(),
 'reader_SHA256':hashlib.sha256((N/'source/le_readonly_v3.py').read_bytes()).hexdigest(),
 'admitted':False,'Windows_or_ISO_or_disk_modified':False}
(N/'Win32-compare-expanded-entry-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps([{k:r[k] for k in ['system','rooted_instruction_count','unresolved_transfers',
 'fixup_targets_into_moved_suffix','unexpected_transfers_into_candidate','rooted_code_reads_into_candidate']} for r in rows]))
