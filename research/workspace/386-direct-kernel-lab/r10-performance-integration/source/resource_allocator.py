"""Binary integer selection plus exact contiguous-cave placement.

No unknown proof/frequency is interpreted as an approval or a zero measurement.
Existing R6 reuse is inventory, never counted again as R10 savings.
"""
from pathlib import Path
import sys,json,hashlib,itertools,random
from vm_support import O,P
sys.path.insert(0,str(P/'r9-maximum-performance/source'))
import full_ssa as S
z=S.z3
PRIORITY={'XADD':3,'CMPXCHG':2,'BSWAP':1}
def solve(items,regions,save_model=False):
 opt=z.Optimize();x={a['id']:z.Int('x_'+a['id'])for a in items};placements={};pos={};disabled={}
 for a in items:
  i=a['id'];opt.add(x[i]>=0,x[i]<=1)
  reasons=[]
  if not a.get('functional_gates_passed',False):reasons.append('functional/reference/exception/load-route certification incomplete')
  if a.get('frequency')is None:reasons.append('qualified execution frequency unavailable')
  if a.get('cycles_saved')is None:reasons.append('whole-sequence cost unavailable')
  if a.get('cycles_saved',0)is not None and a.get('cycles_saved',0)<=0:reasons.append('no measured cycle saving')
  if reasons:opt.add(x[i]==0);disabled[i]=reasons
  allowed=[]
  for r in regions:
   if not r.get('certified',False)or r['module_key']!=a['module_key']:continue
   if a.get('segment')is not None and r.get('segment')!=a['segment']:continue
   if r['end']-r['start']<a.get('placement_bytes',0):continue
   key=(i,r['id']);y=z.Int('place_'+i+'_'+r['id']);p=z.Int('offset_'+i+'_'+r['id']);placements[key]=y;pos[key]=p;opt.add(y>=0,y<=1);opt.add(z.Implies(y==1,z.And(p>=r['start'],p+a['placement_bytes']<=r['end'])));allowed.append(y)
  if a.get('placement_bytes',0)>0:
   opt.add(z.Sum(allowed)==x[i])
   if not allowed:disabled.setdefault(i,[]).append('no certified contiguous region in this module/segment')
  elif a.get('growth_bytes',0)>0:
   opt.add(x[i]==0);disabled.setdefault(i,[]).append('positive growth has no certified contiguous layout placement')
 # Conflicting source windows or independently encoded variants cannot both win.
 for a,b in itertools.combinations(items,2):
  if a['module_key']==b['module_key']and a.get('segment')==b.get('segment')and max(a['start'],b['start'])<min(a['end'],b['end']):opt.add(x[a['id']]+x[b['id']]<=1)
 for r in regions:
  keys=[k for k in placements if k[1]==r['id']]
  for ka,kb in itertools.combinations(keys,2):
   aa=next(a for a in items if a['id']==ka[0]);bb=next(a for a in items if a['id']==kb[0])
   opt.add(z.Implies(z.And(placements[ka]==1,placements[kb]==1),z.Or(pos[ka]+aa['placement_bytes']<=pos[kb],pos[kb]+bb['placement_bytes']<=pos[ka])))
 weighted=z.Sum([x[a['id']]*int(round((a.get('frequency')or 0)*(a.get('cycles_saved')or 0)*1000))for a in items])
 opt.maximize(weighted)
 # XADD > CMPXCHG > BSWAP is a tie-breaker; it cannot reduce total savings.
 for helper in ['XADD','CMPXCHG','BSWAP']:
  terms=[x[a['id']]for a in items if a.get('helper_kind')==helper]
  if terms:opt.maximize(z.Sum(terms))
 opt.minimize(z.Sum([x[a['id']]*a.get('placement_bytes',0)for a in items]))
 assert opt.check()==z.sat;m=opt.model();selected=[a['id']for a in items if m.eval(x[a['id']]).as_long()]
 if save_model:(O/'resource-model.smt2').write_text(opt.sexpr())
 return {'selected':selected,'weighted_cycles_saved':m.eval(weighted).as_long()/1000,'placements':[{'candidate':i,'region':r,'start':m.eval(pos[(i,r)]).as_long()}for(i,r),v in placements.items()if m.eval(v).as_long()],'disabled':disabled,'objective':'Maximum frequency-weighted measured cycles first; XADD/CMPXCHG/BSWAP priority breaks ties, then minimize occupied bytes.','optimality':'Z3 Optimize integer objective in 0.001 model-cycle units; frequencies unknown force exclusion.'}
def tests():
 def a(i,n,value,kind='XADD',module='m',start=0):return dict(id=i,module_key=module,segment=1,start=start,end=start+1,placement_bytes=n,frequency=1,cycles_saved=value,functional_gates_passed=True,helper_kind=kind)
 reg=[dict(id='r',module_key='m',segment=1,start=100,end=106,certified=True)]
 assert solve([a('a',4,5),a('b',3,4,start=2),a('c',3,4,start=4)],reg)['selected']==['b','c']
 # Total byte capacity is six, but no four-byte contiguous cave exists.
 frag=[dict(id='r1',module_key='m',segment=1,start=100,end=103,certified=True),dict(id='r2',module_key='m',segment=1,start=200,end=203,certified=True)]
 assert not solve([a('a',4,10)],frag)['selected']
 assert not solve([a('a',3,10,module='other')],reg)['selected']
 assert len(solve([a('a',2,4),a('b',2,8)],reg)['selected'])==1
 t=a('a',2,10);t['frequency']=None;assert not solve([t],reg)['selected']
 t['frequency']=1;t['functional_gates_passed']=False;assert not solve([t],reg)['selected']
 assert solve([a('swap',6,10,'BSWAP'),a('add',6,10,'XADD')],reg)['selected']==['add']
 assert solve([a('add',6,10,'XADD'),a('cas1',3,5,'CMPXCHG',start=2),a('cas2',3,5,'CMPXCHG',start=4)],reg)['selected']==['add']
 rng=random.Random(0x1098)
 for trial in range(48):
  entries=[a('c'+str(i),rng.randint(1,6),rng.randint(1,20),start=i*2)for i in range(7)]
  expected=max(sum(entries[i]['cycles_saved']for i in range(7)if mask>>i&1)for mask in range(128)if sum(entries[i]['placement_bytes']for i in range(7)if mask>>i&1)<=6)
  assert solve(entries,reg)['weighted_cycles_saved']==expected
 return {'targeted_constraint_tests':8,'exhaustive_subset_crosschecks':48,'status':'passed'}
def main():
 tests_result=tests();regions=[]
 for f in(P/'r6/space-map-final').glob('*.json'):
  d=json.loads(f.read_text());m=d.get('latest_zero_growth_initializer')
  if not m:continue
  file=Path(m['file']);assert hashlib.file_digest(file.open('rb'),'sha256').hexdigest()==m['sha256'];assert m['native_and_386_complete_initializer_trace_coverage']
  for n,r in enumerate(m['unoccupied_patch_padding']):regions.append(dict(id=d['system']+'_'+d['module'].replace('.','_')+'_'+str(n),system=d['system'],module=d['module'],module_key=d['system']+':'+d['module'],segment=None,start=r['start'],end=r['end'],certified=True,certification_scope=m['reference_scope'],source_certificate=str(f),source_certificate_sha256=hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),module_sha256=m['sha256'],owner='Generated initializer arena only; all preserved native/failure helpers remain occupied.'))
 assert sum(r['end']-r['start']for r in regions)==609
 catalogue=json.loads((O/'priority-catalogue.json').read_text());items=[]
 for row in catalogue['selected_records']:
  g=next(s for s in catalogue['distinct_sequences']if s['original_parts']==row['original_parts']and s['alternative_parts']==row['alternative_parts']);timing=json.loads((O/'USE16-timing/386/results.json').read_text());cost=next(t for t in timing['tests']if t['name']==g['id'])['approx_interpreter_cycles_saved_per_call']
  for alias in row['aliases']:
   start=row['site']['parts'][0]['address'];items.append(dict(id=row['id'][:16]+'_'+alias['system'],candidate_id=row['id'],module_key=alias['system']+':'+alias['name'],system=alias['system'],module=alias['name'],segment=row['site']['object'],start=start,end=start+row['bytes_original'],placement_bytes=0,growth_bytes=row['bytes_alternative']-row['bytes_original'],recoverable_bytes_certified=0,conditional_size_saving=max(0,row['bytes_original']-row['bytes_alternative']),frequency=None,cycles_saved=cost,functional_gates_passed=False,reason='Local full-state proof passed; reachable indirect entries, compact relayout, fetch exception recovery and CPU-specific load route remain unclosed.'))
 for a in items:
  if a['system']=='98se':a['frequency_scope']='No installed SE disk; user confirmed absent.';continue
  if a['module']=='gdi.exe':
   f=O/'windows-profiles'/(a['system']+'-386-r5')/'profile-results.json'
   if f.exists():
    row=next(x for x in json.loads(f.read_text())['boot']['qualified']if x['id']==2);a['frequency']=row['retired_entries'];a['frequency_scope']='Controlled two-boot DPI trace, not a representative application workload.';a['frequency_source']=str(f)
  else:
   f=O/'windows-profiles'/(a['system']+'-386-r4')/'profile-results.json'
   if f.exists():
    rows=[p for p in json.loads(f.read_text())['phases']if p['phase']in[4,5,6]];idx=0 if a['start']==0x9c3 else 1;counts=[next(x for x in p['sites']if x['id']==idx)['retired_entries']for p in rows]
    if all(v is not None for v in counts):a['frequency']=sum(counts);a['frequency_scope']='Valid post-load DIB8, font and cursor phases only; failing DIB32 phase excluded.';a['frequency_source']=str(f)
 queue=json.loads((O/'helper-reintegration-queue.json').read_text())
 for q in queue['pending_CMPXCHG']:
  if not q['same_size_candidate']:continue
  items.append(dict(id=q['id'],module_key=q['system']+':'+q['module'],system=q['system'],module=q['module'],segment=None,start=q['source_start'],end=q['source_end'],placement_bytes=0,growth_bytes=0,frequency=None,cycles_saved=None,functional_gates_passed=False,helper_kind='CMPXCHG',reason='Exact-fit payload only. Initializer arena, full dispatch cost, actual caller frequency, exception recovery and CPU load route uncertified.'))
 out={'policy':'No global byte pooling. A byte reclaimed by a proposal is not certified space. Preserved native/failure routes are occupied.','helper_priority':['XADD','CMPXCHG','BSWAP'],'regions':regions,'certified_arena_bytes':609,'certified_NE_DIBENG_GDI_bytes':0,'new_certified_arithmetic_boolean_bytes':0,'items':items,'deployable_model':solve(items,regions,True),'tests':tests_result,'new_helpers_reintegrated':0,'new_trampolines_removed':0,'new_bytes_reused':0,'ISO_promotion':False,'reference_workload_weights':'One controlled two-boot trace plus valid post-load graphics phases for each OS; never a general Windows workload model.'}
 (O/'resource-allocation.json').write_text(json.dumps(out,indent=2));print('Binary allocation tests passed; 609 existing bytes in module-scoped arenas; no unproved placement promoted',flush=True)
if __name__=='__main__':main()
