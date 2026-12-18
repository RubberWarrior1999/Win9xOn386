from pathlib import Path
import sys,json,hashlib
T=Path(r'C:\Users\user\AppData\Local\Temp');O=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab\r6\boolean-catalog');O.mkdir(exist_ok=True);sys.path.insert(0,str(T/'win9x-z3'));import z3
results=[]
for width in [8,16,32]:
 x,y,z=z3.BitVecs('x y z',width);ones=(1<<width)-1
 laws=[('De Morgan AND',~(x&y),(~x)|(~y)),('De Morgan OR',~(x|y),(~x)&(~y)),('double negation',~~x,x),('AND idempotence',x&x,x),('OR idempotence',x|x,x),('AND absorption',x&(x|y),x),('OR absorption',x|(x&y),x),('AND complement',x&~x,z3.BitVecVal(0,width)),('OR complement',x|~x,z3.BitVecVal(ones,width)),('XOR complement',x^~x,z3.BitVecVal(ones,width)),('AND identity',x&ones,x),('OR identity',x|0,x),('XOR identity',x^0,x),('AND domination',x&0,z3.BitVecVal(0,width)),('OR domination',x|ones,z3.BitVecVal(ones,width)),('AND associativity',(x&y)&z,x&(y&z)),('OR associativity',(x|y)|z,x|(y|z)),('XOR associativity',(x^y)^z,x^(y^z)),('AND commutativity',x&y,y&x),('OR commutativity',x|y,y|x),('XOR commutativity',x^y,y^x),('distribution AND over OR',x&(y|z),(x&y)|(x&z)),('distribution OR over AND',x|(y&z),(x|y)&(x|z)),('XOR cancellation',(x^y)^y,x),('implication',(~x)|y,~(x&~y)),('biconditional',~(x^y),(x&y)|(~x&~y)),('mask combination',(x&y)&z,x&(y&z)),('signed mask normalization',x&(-1),x)]
 if width==32:
  bs=lambda v:z3.Concat(*[z3.Extract(j+7,j,v)for j in range(0,32,8)])
  laws += [('BSWAP double',bs(bs(x)),x),('BSWAP AND',bs(x&y),bs(x)&bs(y)),('BSWAP OR',bs(x|y),bs(x)|bs(y)),('BSWAP XOR',bs(x^y),bs(x)^bs(y)),('BSWAP NOT',bs(~x),~bs(x))]
 for name,a,b in laws:
  s=z3.Solver();s.add(a!=b);out=str(s.check());assert out=='unsat';query=s.to_smt2();h=hashlib.sha256(query.encode()).hexdigest();(O/(h+'.smt2')).write_text(query)
  results.append({'identity':name,'width':width,'result':out,'SMT_file':h+'.smt2','meaning':'All bit-vector inputs, data result only; flags, other registers and intermediate exceptions require a separate instruction-level proof.'})
(O/'proofs.json').write_text(json.dumps({'solver':z3.get_full_version(),'proofs':results,'applied_binary_changes':0},indent=2));print('proved data identities',len(results),flush=True)
