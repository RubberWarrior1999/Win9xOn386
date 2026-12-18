"""Revisit all confirmed predecessor contexts of prefix LEAs for constants."""
from pathlib import Path
import json,types
import lea67_context as Q
import lea_mov_audit as M
z3=Q.z3;A=Q.A;P=A.P;O=M.O
def main():
 reader=types.ModuleType('reader');exec((P/'r6/source/win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__)
 contexts=json.loads((A.O/'context-inventory.json').read_text());reports=[];oldsha=None;blocks={}
 for r in contexts:
  if not r.get('paths'):continue
  if r['sha256']!=oldsha:
   row=r['aliases'][0];blocks={b['label']:b for b in reader.blocks(row,Path(row['path']).read_bytes())};oldsha=r['sha256']
  site=r['site'];block=blocks[site['block']];md=A.MDS[site['mode']];original=next(md.disasm(bytes.fromhex(site['original']),site['address']));values=[];checks=[];failed=False
  for path in r['paths']:
   state,f=Q.initial();constraints=[];seq=path['instructions']
   for k,rec in enumerate(seq):
    at=rec['at'];nxt=seq[k+1]['at']if k+1<len(seq)else site['address'];off=at-block['base'];i=next(md.disasm(block['buffer'][off:off+15],at),None)
    if i is None:state,f=Q.initial();continue
    if i.group(A.capstone.CS_GRP_JUMP)and i.mnemonic not in ['jmp','ljmp']:
     c=Q.branch(i.mnemonic,f);constraints.append(c if i.operands and i.operands[0].type==Q.C.X86_OP_IMM and nxt==i.operands[0].imm else z3.Not(c))
    elif any(t in block['covered']for t in range(at,at+i.size)):state,f=Q.initial()
    else:state,f=Q.step(i,state,f)
   expr=A.expr(original,state);expr=Q.resize(expr,original.operands[0].size*8);s=z3.Solver();s.set(timeout=1000);s.add(*constraints);feasible=s.check()
   if feasible==z3.unsat:checks.append({'feasible':False});continue
   if feasible!=z3.sat:checks.append({'feasible':'unknown'});failed=True;break
   v=s.model().eval(expr,model_completion=True).as_long();s.add(expr!=v);status=s.check();checks.append({'candidate_value':v,'different_value_query':str(status)})
   if status!=z3.unsat:failed=True;break
   values.append(v)
  same=bool(values)and not failed and len(set(values))==1
  alternatives=M.alternatives(bytes.fromhex(site['original']),site['mode'],values[0])if same else[]
  reports.append({'sha256':r['sha256'],'aliases':r['aliases'],'site':site,'all_path_constant':values[0]if same else None,'checks':checks,'alternatives':alternatives,'integration_approved':False,'scope':'All recorded incoming paths or unrestricted cutpoints; relocation-sensitive instructions havoced. One nonconstant/unknown/different-valued path vetoes the transformation. Separate entry/relocation/timing gates remain mandatory.'})
 counts={'contexts_reviewed':len(reports),'same_constant_on_every_path':sum(r['all_path_constant']is not None for r in reports),'same_size_constant_candidates':sum(any(a['same_size']for a in r['alternatives'])for r in reports),'approved':0};(O/'context-constants.json').write_text(json.dumps(reports,indent=2));(O/'context-constants-summary.json').write_text(json.dumps(counts,indent=2));print(counts,flush=True)
if __name__=='__main__':main()
