"""Review all retained claims and pin inputs/outputs without relaunching experiments."""
from pathlib import Path
import sys,json,hashlib,datetime
P=Path(__file__).resolve().parent
def read(n):return json.loads((P/(n+'.json')).read_text())
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
sites=read('sites');pairs=read('pairs');init=read('init-compact');controls=read('init-controls')
st=read('stable-r2');inline=read('inplace')['modules'];helper=read('static-helper');ref=read('admission');fetch=read('fetch-r2')
assert all(sha(Path(r['source']))==r['sha256'] for r in sites)
assert [len(r['edits']) for r in sites]==[8,7,7] and sum(len(r['sites']) for r in sites)==54
assert all(len(q['sites'])==18 and all(s['deficit_bytes']==7 for s in q['sites']) for q in sites)
assert sum(r['normal']+r['chain'] for r in pairs)==6840 and sum(r['init_pairs'] for r in pairs)==24 and sum(r['fault_restart'] for r in pairs)==88
assert all(m['original_events']==72 and m['alternative_events']==39 for r in pairs for m in r['negative'])
assert len(fetch)==22 and sum(bool(z['proposed']['fault']) for z in fetch)==17
assert sum(q['z3_given_high_byte']=='unsat' for r in init for q in r['checks'])==108
assert sum('without_invariant' in q for r in init for q in r['checks'])==90
assert sum(q['normal'] for q in controls)==48 and sum(len(q['ro_restart']) for q in controls)==76 and sum(len(q['negative']) for q in controls)==24
assert sum(not t['same'] for q in controls for t in q['ro_restart'])==32
assert [z['conditional_saved'] for z in st]==[84,77,84] and sum(q['high_page_residue_checks'] for q in st)==7424
se=st[1]['controls']['checks']
assert se['normal']==8 and len(se['ro_restart'])==14 and all(w['same'] for w in se['ro_restart']) and len(se['negative'])==4
assert [q['exact_stock_hits'] for q in inline]==[1,1,0]
assert sum(w['pairs'] for q in inline if q['manifest_sites'] for w in q['controls']['runs'].values())==768
assert all(q['controls']['retired_before_continuation']==[42,3] for q in inline if q['manifest_sites'])
assert sum(w['pairs'] for q in helper for w in q['profiles'].values())==512 and sum(w['ro_pairs'] for q in helper for w in q['profiles'].values())==16
assert all(q['profiles']['386']['executed_before_continuation']==[42,39] for q in helper)
assert sum(len(z) for z in ref['extra_page_controls'].values())==4
assert all(sha(Path(z['source']))==z['sha'] for z in ref['calibration'].values())
for f in P.glob('*.py'):compile(f.read_text(),str(f),'exec')
def entry(f):return dict(size=f.stat().st_size,sha256=sha(f))
artifacts={f.name:entry(f) for f in sorted(P.iterdir()) if f.is_file() and f.name!='manifest.json'}
deps={str(P.parents[2]/name):entry(P.parents[2]/name) for name in ['r2/PE/build.json','r3/PE/build.json','r6/second-pass/bswap-caves/build.json']}
for row in sites:deps[row['source']]=entry(Path(row['source']))
info={'artifacts':artifacts,'inputs':deps,'structure_check':'ok','proposed_only':True,'no_images_written':True}
path=P/'manifest.json'
if path.is_file():assert info==json.loads(path.read_text())
else:path.write_text(json.dumps(info,indent=2))
print(len(artifacts),sum(v['size'] for v in artifacts.values()),sha(path))
