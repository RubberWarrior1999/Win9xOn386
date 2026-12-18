from pathlib import Path
import sys,json,types,functools,collections
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');O=R/'386-direct-kernel-lab/r6/multiply';D=O/'plans-v4';D.mkdir(exist_ok=True)
sys.path[:0]=[str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import capstone,keystone
m=types.ModuleType('synth');exec((T/'win9x-multiply-synth.py').read_text(),m.__dict__);MD={};KS={}
for mode in [16,32]:
 MD[mode]=capstone.Cs(capstone.CS_ARCH_X86,capstone.CS_MODE_16 if mode==16 else capstone.CS_MODE_32);MD[mode].detail=True;KS[mode]=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16 if mode==16 else keystone.KS_MODE_32)
@functools.lru_cache(None)
def generate(k,dst,src,w,mode):return m.synthesize(k,dst,src,w,mode,KS[mode],MD[mode])
counts=collections.Counter();shapes=set();n=0;fixed=0
for file in (O/'plans-v3').glob('*.json'):
 r=json.loads(file.read_text())
 for s in r['sites']:
  if'alternatives'in s:
   args=(s['constant'],s['destination'],s['variable_register'],s['operand_bits'],s['mode']);new=generate(*args);old=s['alternatives'];s['alternatives']=new;fixed+=int(new!=old);shapes.add(args)
   available=s.get('nominal_IMUL_formula_clocks')or 9;length=len(bytes.fromhex(s['bytes']));exact=[v for v in new if v['length']==length and v['nominal_386_clocks']<available];shorter=[v for v in new if v['length']<length and v['nominal_386_clocks']<available]
   s['best_exact']=min(exact,key=lambda v:(v['instructions']!=1,v['nominal_386_clocks']))if exact else None;s['best_shorter']=min(shorter,key=lambda v:(v['nominal_386_clocks'],v['length']))if shorter else None
   if s['decision'].startswith(('Semantically eligible','Shorter candidate','Rejected: no generated')):
    if s.get('flag_proof',{}).get('safe'):
     s['decision']='Semantically eligible exact-size prototype; requires per-load CPU selection and binary/workload validation before integration'if exact else'Shorter candidate: requires block compaction and complete incoming-entry/relocation proof'if shorter else'Rejected: no generated alternative fits the byte/cycle budget'
     if exact:
      prefix=sum(x!=0 for x in next(MD[s['mode']].disasm(bytes.fromhex(s['bytes']),0)).prefix)
      if s['best_exact']['prefix_bytes']>prefix:s['decision']='Pending: additional required prefix decoding cost needs timing validation'
   if s['best_shorter']:s['potential_bytes_freed']=length-s['best_shorter']['length']
   else:s.pop('potential_bytes_freed',None)
  counts[s['decision']]+=1
 (D/file.name).write_text(json.dumps(r,indent=2));n+=1
 if n%500==0:print('validated synthesis plans',n,'shapes',len(shapes),flush=True)
summary={'modules_planned':n,'unique_synthesis_shapes':len(shapes),'plans_with_regenerated_alternatives':fixed,'decisions':dict(counts),'decoded_symbolic_validation':True,'USE16_LEA_address_prefix_fixed':True,'new_ISO_changes':0};(O/'planning-summary-v4.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
