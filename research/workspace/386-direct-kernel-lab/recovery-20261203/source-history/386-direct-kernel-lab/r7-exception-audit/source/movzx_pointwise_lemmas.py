from bswap_checkpoints import *
cache={};sites=[]
for path in(OUT/'movzx-boundaries').glob('*.json'):
 r=json.loads(path.read_text())
 for s in r['sites']:
  oldseq=list(reader.details[32].disasm(bytes.fromhex(s['original_bytes']),s['address']));newseq=list(reader.details[32].disasm(bytes.fromhex(s['replacement_bytes']),s['address']));key=(bytes(oldseq[1].bytes),bytes(newseq[1].bytes));dest=oldseq[0].reg_name(oldseq[0].operands[0].reg)
  if key not in cache:
   a=State();b=State();a.step(oldseq[1]);b.step(newseq[1]);difference=z3.Or(*[a.regs[reg]!=b.regs[reg]for reg in REGS],*[a.flags[f]!=b.flags[f]for f in NAMES]);invariant=z3.Extract(31,16,z3.BitVec(dest,32))==0;proofs={}
   for name,assume in[('upper_zero_invariant',True),('without_invariant',False)]:
    solver=z3.Solver();solver.add(difference)
    if assume:solver.add(invariant)
    result=str(solver.check());assert result==('unsat'if assume else'sat');query=solver.to_smt2();h=hashlib.sha256(query.encode()).hexdigest();(OUT/'proofs'/(h+'.smt2')).write_text(query);proofs[name]={'result':result,'query_sha256':h}
   cache[key]={'old_MOV':key[0].hex(),'new_MOVZX':key[1].hex(),'proofs':proofs,'flag_scope':'Both changed instructions leave EFLAGS unchanged by their operation, not merely equivalent after a later overwrite. Common automatic RF clearing and exception-entry effects are the same. Initial flags are arbitrary; no undefined-bit equality is assumed from different producers.'}
  sites.append({'sha256':r['sha256'],'block':s['block'],'address':s['address'],'MOV_lemma':cache[key],'composition':'The identical zeroing instruction establishes the invariant at the same EIP and produces the same flags. The lemma proves equality at the next original boundary; the following instruction is unchanged. Exact byte length preserves all instruction start/end addresses.'})
(OUT/'movzx-pointwise-lemmas.json').write_text(json.dumps({'distinct_MOV_lemmas':len(cache),'site_references':len(sites),'sites':sites,'limitation':'All incoming entries must establish the invariant. Transparent debugger/fault resume is preserved; arbitrary handler/debugger register edits can break the invariant, as demonstrated by the unconstrained SAT query.'},indent=2));print('Pointwise MOVZX lemmas:',len(cache),'site references:',len(sites),flush=True)
