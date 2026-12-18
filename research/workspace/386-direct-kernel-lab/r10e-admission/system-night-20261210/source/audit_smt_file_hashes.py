"""Reconcile canonical-LF query hashes with Windows file bytes, no re-solving.
The motivation is the earlier newline preflight mismatch. AST equivalence is
checked independently, and original certificates/files are never rewritten.
"""
from pathlib import Path
import sys,json,hashlib,datetime
N=Path(__file__).resolve().parents[1];D=N.parents[2]
sys.path[:0]=[str(D/'xp486-cpuid/tools/python'),str(N.parent.parent/'r10-performance-integration/tools/python')];import z3
def sha(b):return hashlib.sha256(b).hexdigest()
rows=[]
for p in sorted(N.glob('*.smt2')):
 raw=p.read_bytes();canonical=raw.replace(b'\r\n',b'\n')
 a=z3.parse_smt2_string(raw.decode());b=z3.parse_smt2_string(canonical.decode())
 assert len(a)==len(b) and all(x.eq(y) for x,y in zip(a,b))
 rows.append({'path':p.name,'file_SHA256':sha(raw),'canonical_LF_SHA256':sha(canonical),
  'raw_equals_canonical':raw==canonical,'CRLF_count':raw.count(b'\r\n'),
  'parsed_assertions_identical':True,'assertion_count':len(a)})
refs=[]
def visit(value,origin):
 if isinstance(value,list):
  for v in value:visit(v,origin)
 elif isinstance(value,dict):
  name=value.get('query');digest=value.get('query_file_sha256') or value.get('query_sha256') or value.get('sha256')
  if isinstance(name,str) and name.endswith('.smt2') and isinstance(digest,str):
   r=next(r for r in rows if r['path']==name)
   matches=[kind for kind in ['file_SHA256','canonical_LF_SHA256'] if r[kind]==digest]
   assert matches,(origin,name,digest)
   refs.append({'report':origin,'query':name,'recorded_digest':digest,'matches':matches})
  for v in value.values():visit(v,origin)
for name in ['FLAGS-contract-matrix.json','Interlocked-init-selector-contract.json','Win32-worker-SSA-proofs.json']:
 visit(json.loads((N/name).read_text()),name)
native=json.loads((N/'LE-native-page-order-proof.json').read_text())
for key,name in [('BE24_query_sha256','LE-native-BE24.smt2'),('negative_query_sha256','LE-logical-physical-index-negative.smt2')]:
 r=next(r for r in rows if r['path']==name);assert native[key] in [r['file_SHA256'],r['canonical_LF_SHA256']]
 refs.append({'report':'LE-native-page-order-proof.json','query':name,'recorded_digest':native[key],
 'matches':[k for k in ['file_SHA256','canonical_LF_SHA256'] if r[k]==native[key]]})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'queries':rows,'report_references':refs,
 'original_reports_preserved':True,'queries_re_solved':False,
 'rule':'Checkpoint pins and query_file_sha256 mean physical bytes. Earlier sha256/query_sha256 values generated from s.to_smt2().encode() mean canonical LF text, as grounded by their preserved source. Parsed assertions are identical after CRLF normalization.',
 'new_proof_or_admission':False}
(N/'SMT-query-hash-semantics.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'queries':len(rows),'report_refs':len(refs),'CRLF_files':sum(not r['raw_equals_canonical'] for r in rows),'AST_equal':True}))
