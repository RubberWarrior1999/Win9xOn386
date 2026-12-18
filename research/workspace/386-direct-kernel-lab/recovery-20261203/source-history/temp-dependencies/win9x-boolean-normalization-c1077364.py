from pathlib import Path
import sys,json,hashlib
T=Path(r'C:\Users\user\AppData\Local\Temp');O=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab\r6\boolean-normalization');O.mkdir(exist_ok=True);sys.path.insert(0,str(T/'win9x-z3'));import z3
proofs=[]
for width in [8,16,32]:
 x,A,B,C=z3.BitVecs('x A B C',width);full=(1<<width)-1;f=(x&A)^B
 rules=[('AND canonical step',f&C,(x&(A&C))^(B&C)),('OR canonical step',f|C,(x&(A&~C))^(B|C)),('XOR canonical step',f^C,(x&A)^(B^C)),('NOT canonical step',~f,(x&A)^(B^full)),('constant canonical output',(x&0)^B,B),('AND output',(x&A)^0,x&A),('XOR output',(x&full)^B,x^B),('OR output',(x&~B)^B,x|B),('NOT output',x^full,~x),('identity output',(x&full)^0,x)]
 if width==32:
  bs=lambda v:z3.Concat(*[z3.Extract(j+7,j,v)for j in range(0,32,8)])
  rules += [('BSWAP canonical step',bs(f),(bs(x)&bs(A))^bs(B)),('BSWAP involution',bs(bs(x)),x)]
 for name,left,right in rules:
  s=z3.Solver();s.add(left!=right);result=str(s.check());assert result=='unsat';q=s.to_smt2();h=hashlib.sha256(q.encode()).hexdigest();(O/(h+'.smt2')).write_text(q);proofs.append({'rule':name,'width':width,'result':result,'query_sha256':h})
(O/'theorems.json').write_text(json.dumps({'proofs':proofs,'solver':z3.get_full_version(),'meaning':'Universal in x, A, B and C. Concrete unary-mask windows are checked by composition of these rules; flags require a separate proof. Register BTS/BTR/BTC are AND/OR/XOR with a single-bit mask, with their CF effects kept separate.'},indent=2));print('Universal normalizer proofs',len(proofs),flush=True)
