from pathlib import Path
import json,pickle,sys,collections,bisect
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/arithmetic/NE'
sys.path.insert(0,str(R/'xp486-cpuid/tools/python'));import capstone
C=capstone.x86
source=Path(r'C:\Users\user\AppData\Local\Temp\win9x-r6-arithmetic.py').read_text();a=source.index("flags=['CF'");z=source.index('reports=[];started=',a);exec(compile(source[a:z],'arithmetic-rules','exec'),globals())
mds={16:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16),32:capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_32)}
for md in mds.values():md.detail=True
widths={0:1,2:2,3:4,5:2,11:6,13:4};reports=[]
for cachefile in O.glob('*.pickle'):
 sha=cachefile.stem;dest=O/(sha+'.json')
 if dest.exists():reports.append(json.loads(dest.read_text()));continue
 c=pickle.loads(cachefile.read_bytes());seen=c['seen'];tiers=c['tiers'];segments=c['segments'];fix=c['fix'];decoded={}
 def ins(key):
  if key not in seen:return None
  if key not in decoded:
   sg,a=key;decoded[key]=next(mds[segments[sg]['mode']].disasm(segments[sg]['buffer'][a:a+15],a),None)
  return decoded[key]
 def targets(key,i):
  sg,a=key;fall=[(sg,a+i.size)]
  if not i.group(capstone.CS_GRP_JUMP):return fall
  jumps=[]
  if i.mnemonic=='ljmp':
   refs=[fix[sg,x]for x in range(a+1,a+i.size)if(sg,x)in fix and fix[sg,x]['target']]
   for r in refs:
    if r['source_type']==2 and len(i.operands)>1 and i.operands[1].type==C.X86_OP_IMM:jumps.append((r['target'][0],i.operands[1].imm))
    elif r['source_type']in [3,11]:jumps.append(tuple(r['target']))
  elif i.operands and i.operands[0].type==C.X86_OP_IMM:jumps=[(sg,i.operands[0].imm&((1<<segments[sg]['mode'])-1))]
  else:
   t=next((v for v in c['tables']if v['segment']==sg and int(v['transfer_offset'],0)==a),None)
   if t:jumps=[tuple(v)for v in t['targets']]
  return jumps+([]if i.mnemonic in ['jmp','ljmp']else fall)if jumps else []
 def proof(start,mask):
  todo=[(start,mask)];visited=set();kills=[]
  while todo:
   key,m=todo.pop()
   if(key,m)in visited:continue
   visited.add((key,m))
   if len(visited)>4096:return {'safe':False,'reason':'proof budget'}
   i=ins(key)
   if i is None or tiers.get(key)!='entry and internal transfer evidence':return {'safe':False,'reason':'unconfirmed successor','at':key}
   read,kill=effects(i)
   if read&m:return {'safe':False,'reason':'flag observed before overwrite','at':key,'instruction':i.mnemonic+' '+i.op_str}
   m&=~kill
   if not m:kills.append(key);continue
   if i.group(capstone.CS_GRP_CALL)or i.group(capstone.CS_GRP_RET)or i.mnemonic in ['retf','iret','iretd','int','int3','hlt','ud2']:return {'safe':False,'reason':'flags live into call/return/unknown transfer','at':key}
   ds=targets(key,i)
   if not ds:return {'safe':False,'reason':'unresolved jump','at':key}
   todo.extend((t,m)for t in ds)
  return {'safe':True,'states':len(visited),'defined_flag_kills':kills}
 sites=[];byseg={s:sorted(a for sg,a in seen if sg==s)for s in segments}
 for key,old in seen.items():
  if old[1]not in ['shl','sal','imul']:continue
  i=ins(key);sg,a=key
  # The 32-bit LEA encoding rules apply only in 32-bit NE code. SHL/ADD works in either mode.
  rep=replacement(i)
  if not rep:continue
  new,mask,kind,saving=rep
  if kind not in ['SHL1_ADD','IMUL_SHL']and segments[sg]['mode']!=32:continue
  q={'segment':sg,'offset':a,'file_offset':segments[sg]['file_offset']+a,'bytes':bytes(i.bytes).hex(),'replacement':new.hex(),'instruction':i.mnemonic+' '+i.op_str,'kind':kind,'theoretical_386_clocks_saved':saving,'register':i.reg_name(i.operands[0].reg),'width':i.operands[0].size*8,'mode':segments[sg]['mode']}
  overlap=any(s==sg and x<a+i.size and a<x+widths.get(fx['source_type'],1)for(s,x),fx in fix.items());order=byseg[sg];ix=bisect.bisect_right(order,a);inside=ix<len(order)and order[ix]<a+i.size
  if overlap or inside:q.update(safe=False,reason='relocation or overlapping instruction entry')
  elif tiers[key]!='entry and internal transfer evidence':q.update(safe=False,reason='unproved entry')
  else:q.update(proof=proof((sg,a+i.size),mask));q['safe']=q['proof']['safe']
  ni=list(mds[segments[sg]['mode']].disasm(new,a));assert sum(v.size for v in ni)==i.size;q['replacement_instruction']='; '.join(v.mnemonic+' '+v.op_str for v in ni);sites.append(q)
 report={'sha256':sha,'aliases':c['aliases'],'format':'NE','decoded_boundaries':len(seen),'budget_exhausted':c['budget'],'warnings':c['warnings'],'sites':sites};dest.write_text(json.dumps(report,indent=2));reports.append(report)
(O.parent/'NE-review.json').write_text(json.dumps(reports,indent=2));print(json.dumps({'unique_NE_reviewed':len(reports),'candidates':sum(len(r['sites'])for r in reports),'safe':sum(s['safe']for r in reports for s in r['sites']),'by_kind':dict(collections.Counter(s['kind']for r in reports for s in r['sites']if s['safe']))}),flush=True)
