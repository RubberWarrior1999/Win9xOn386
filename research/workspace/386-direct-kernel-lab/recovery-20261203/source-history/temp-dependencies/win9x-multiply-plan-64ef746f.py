from pathlib import Path
import sys,json,types,collections,math,time,functools
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/multiply';D=O/'plans';D.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import capstone,keystone
synth=types.ModuleType('synth');exec((T/'win9x-multiply-synth.py').read_text(),synth.__dict__)
# Reuse the precise executable-block readers, without running their inventory loop.
text=(T/'win9x-multiply-inventory.py').read_text();prefix=text[:text.index('started=time.monotonic()')];reader={};exec(compile(prefix,'multiply-readers','exec'),reader)
M={};K={}
for mode in [16,32]:
 M[mode]=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16 if mode==16 else capstone.CS_MODE_32);M[mode].detail=True
 K[mode]=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16 if mode==16 else keystone.KS_MODE_32)
C=capstone.x86
rule=(T/'win9x-r6-arithmetic.py').read_text();a=rule.index("flags=['CF'");z=rule.index('def replacement',a);exec(compile(rule[a:z],'status-flag-rules','exec'),globals())
@functools.lru_cache(None)
def alternatives(k,dst,src,width,mode):return synth.synthesize(k,dst,src,width,mode,K[mode],M[mode])
def local_flags(block,site):
 raw=block['buffer'];base=block['base'];at=site['address']+len(bytes.fromhex(site['bytes']));mask=63;visited=[]
 for i in M[site['mode']].disasm(raw[at-base:at-base+512],at):
  visited.append({'address':i.address,'instruction':i.mnemonic+' '+i.op_str});read,kill=effects(i)
  if read&mask:return {'safe':False,'reason':'observable flags before defined overwrite','at':i.address,'instruction':i.mnemonic+' '+i.op_str}
  mask&=~kill
  if not mask:return {'safe':True,'overwrite_at':i.address,'straightline_instructions':len(visited)}
  if i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_JUMP)or i.group(capstone.CS_GRP_RET)or i.mnemonic in ['int','int3','iret','iretd','hlt','ud2']:return {'safe':False,'reason':'status flags live at transfer; whole-successor proof still needed','at':i.address}
 return {'safe':False,'reason':'local proof budget or undecodable successor'}
strong={}
for root in [P/'r6/arithmetic',P/'r6/arithmetic/NE',P/'r6/arithmetic/LE']:
 for f in root.glob('*.json'):
  try:r=json.loads(f.read_text())
  except Exception:continue
  if not isinstance(r,dict)or'sha256'not in r:continue
  for site in r.get('sites',[]):
   if site.get('safe'):
    key=(r['sha256'],site.get('segment',site.get('object')),site.get('rva',site.get('offset')));strong[key]=site
reports=[];started=time.monotonic()
for f in O.glob('*.json'):
 if len(f.stem)!=64:continue
 r=json.loads(f.read_text());dest=D/f.name
 if dest.exists():reports.append(json.loads(dest.read_text()));continue
 if'aliases'not in r:continue
 blocks={b['label']:b for b in reader['blocks'](r['aliases'][0],Path(r['source']).read_bytes())};plans=[]
 for site in r['sites']:
  q={'block':site['block'],'object':site['object'],'address':site['address'],'instruction':site['instruction'],'bytes':site['bytes'],'constant':site.get('constant'),'constant_source':site.get('constant_source'),'destination':site.get('destination'),'variable_register':site.get('variable_register'),'operand_bits':site['operand_bits'],'mode':site['mode']}
  if site['double_width']or site['memory_operand']or site.get('constant')is None:
   q['decision']=site.get('rejected_reason','Not a proven scalar constant multiply');plans.append(q);continue
  k=synth.signed(site['constant'],site['operand_bits']);q['constant']=k;dst=site['destination'];src=site['variable_register'];width=site['operand_bits'];mode=site['mode']
  if width not in [16,32]or not dst or not src:q['decision']='Unsupported scalar register form';plans.append(q);continue
  aa=alternatives(k,dst,src,width,mode);old_len=len(bytes.fromhex(site['bytes']));q['alternatives']=aa
  q['nominal_IMUL_formula_clocks']=max((abs(k)-1).bit_length(),3)+6 if k else 9
  q['timing_qualification']='Intel printed early-out formula for a constant optimizing multiplier; a constant only in the destination of the two-operand form does not fix the source-dependent multiplier timing. Nominal execution counts assume prefetched/decoded instructions and exclude waits/exceptions.'
  if site['constant_source']=='previously loaded destination register':q['nominal_IMUL_formula_clocks']=None;q['original_clocks_range']=[9,22 if width==16 else 38]
  proof=local_flags(blocks[site['block']],site);q['flag_proof']=proof
  established=site['boundary'].startswith('declared-entry')
  old=strong.get((r['sha256'],site.get('object')if r['format']!='PE'else None,site['address']))
  if old and old.get('safe'):established=True;proof={'safe':True,'basis':'Earlier all-successor proof for this exact boundary and changed status flags'if old['kind'].startswith('IMUL')else'Boundary established; flag proof remains separate'}if old['kind'].startswith('IMUL')else proof;q['flag_proof']=proof
  q['boundary_established']=established
  exact=[x for x in aa if x['length']==old_len and x['nominal_386_clocks']<(q['nominal_IMUL_formula_clocks']or 9)]
  shorter=[x for x in aa if x['length']<old_len and x['nominal_386_clocks']<(q['nominal_IMUL_formula_clocks']or 9)]
  q['best_exact']=min(exact,key=lambda x:(x['instructions']!=1,x['nominal_386_clocks']))if exact else None
  q['best_shorter']=min(shorter,key=lambda x:(x['nominal_386_clocks'],x['length']))if shorter else None
  if site['relocation_overlap']:q['decision']='Rejected: original instruction overlaps loader relocation'
  elif site['constant_source']!='immediate':q['decision']='Pending: constant load must dominate every direct and indirect entry; block-local evidence alone is insufficient'
  elif not established:q['decision']='Pending: execution boundary not established by strong flow'
  elif not proof['safe']:q['decision']='Rejected or unresolved: observable flags / unknown successor'
  elif exact:q['decision']='Semantically eligible exact-size prototype; requires per-load CPU selection and binary/workload validation before integration'
  elif shorter:q['decision']='Shorter candidate: requires block compaction and complete incoming-entry/relocation proof'
  else:q['decision']='Rejected: no generated alternative fits the byte/cycle budget'
  if q['best_shorter']:q['potential_bytes_freed']=old_len-q['best_shorter']['length']
  if'following_sum'in site:q['fusion']=site['following_sum']
  plans.append(q)
 report={'sha256':r['sha256'],'source':r['source'],'aliases':r['aliases'],'format':r['format'],'sites':plans,'synthesis_scope':'Scalar destination only; original source and every other register preserved. No extra memory accesses, stack spills, scratch registers, executed NOPs, branches or CPU selectors in generated arithmetic. Bounded addition-chain/shift/signed-decomposition search; no proof of global sequence optimality.'}
 dest.write_text(json.dumps(report,indent=2));reports.append(report)
 if len(reports)%50==0:print('multiply plans',len(reports),'unique shapes',alternatives.cache_info().currsize,'seconds',round(time.monotonic()-started),flush=True)
summary={'modules_planned':len(reports),'decisions':dict(collections.Counter(s['decision']for r in reports for s in r['sites'])),'unique_synthesis_shapes':alternatives.cache_info().currsize,'new_ISO_changes':0};(O/'planning-summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
