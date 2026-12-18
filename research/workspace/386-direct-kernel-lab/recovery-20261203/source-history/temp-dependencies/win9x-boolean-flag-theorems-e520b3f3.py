from pathlib import Path
import sys,json,hashlib,functools
T=Path(r'C:\Users\user\AppData\Local\Temp');O=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r6/boolean-crossregister');sys.path.insert(0,str(T/'win9x-z3'));import z3
parity=lambda v:z3.Not(functools.reduce(z3.Xor,[z3.Extract(k,k,v)==1 for k in range(8)]));reports=[]
for width in [8,16,32]:
 x,y=z3.BitVecs('x y',width)
 for middle in ['and','or']:
  intermediate=(~x)&(~y)if middle=='and'else(~x)|(~y);original=~intermediate;replacement=x|y if middle=='and'else x&y
  for dxor in [False,True]:
   for yxor in [False,True]:
    flagvalue=y if yxor else original if dxor else intermediate;mask=30 if yxor else 4 if dxor else 28;constraints=[original!=replacement,~~y!=y]
    if not mask&2:constraints.append(parity(flagvalue)!=parity(replacement))
    if not mask&8:constraints.append((flagvalue==0)!=(replacement==0))
    if not mask&16:constraints.append(z3.Extract(width-1,width-1,flagvalue)!=z3.Extract(width-1,width-1,replacement))
    s=z3.Solver();s.add(z3.Or(*constraints));assert s.check()==z3.unsat;q=s.to_smt2();h=hashlib.sha256(q.encode()).hexdigest();(O/'proofs'/(h+'.smt2')).write_text(q);reports.append({'width':width,'middle':middle,'restore_destination_with_XOR':dxor,'restore_auxiliary_with_XOR':yxor,'unproved_flag_mask':mask,'data_registers_and_unmasked_flags':'unsat','CF_OF':'Both clear by the logical-instruction specification','AF':'Undefined/unproved, always requires later defined overwrite','query_sha256':h})
(O/'flag-theorems.json').write_text(json.dumps(reports,indent=2));print('De Morgan data/flag projection theorems',len(reports),flush=True)
