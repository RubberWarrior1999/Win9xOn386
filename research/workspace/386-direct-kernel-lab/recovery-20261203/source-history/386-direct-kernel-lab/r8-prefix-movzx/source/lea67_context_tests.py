"""Regression tests for the conservative precondition analyser."""
import sys,json
import lea67_context as Q
sys.path.insert(0,str(Q.R/'nt4-386-audit/tools/python'));import keystone
K=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32);md=Q.A.MDS[32];z3=Q.z3
cases=[
 ('MOVZX16-both-upper-zero-insufficient','movzx ebx,bx; movzx esi,si; target: lea eax,[bx+si]; ret',False),
 ('SHR17-ranges','shr ebx,17; shr esi,17; target: lea eax,[bx+si]; ret',True),
 ('constant-correlation','mov esi,0x1234; sub esi,ebx; target: lea eax,[bx+si]; ret',True),
 ('partial-write-preserves-upper','mov bx,0; xor esi,esi; target: lea eax,[bx+si]; ret',False),
 ('AND-and-unsigned-guard','cmp ebx,0xff00; ja out; movzx esi,si; and esi,0xff; target: lea eax,[bx+si]; ret; out: ret',True),
 ('MOVSX-and-sign-guard','movsx ebx,bx; test ebx,ebx; js out; xor esi,esi; target: lea eax,[bx+si]; ret; out: ret',True),
 ('stale-comparison-flags','cmp ebx,0xff00; xor edx,edx; ja out; xor esi,esi; target: lea eax,[bx+si]; ret; out: ret',False),
 ('one-bad-path-vetoes-all','test edx,edx; je good; mov ebx,0xffffffff; jmp merge; good: xor ebx,ebx; merge: xor esi,esi; target: lea eax,[bx+si]; ret',False),
 ('two-constants','mov ebx,320; mov esi,240; target: lea eax,[bx+si]; ret',True),
 ('negative-signed-underflow','mov ebx,0; mov esi,-1; target: lea eax,[bx+si]; ret',False)]
out=[]
for name,assembly,expected in cases:
 raw=bytes(K.asm(assembly,addr=0x1000)[0]);seen={i.address:i for i in md.disasm(raw,0x1000)};pred=Q.collections.defaultdict(list);target=None
 for at,i in seen.items():
  if i.mnemonic=='lea':target=at
  if i.group(Q.A.capstone.CS_GRP_RET):continue
  if i.group(Q.A.capstone.CS_GRP_JUMP):pred[i.operands[0].imm].append(at)
  if i.mnemonic!='jmp':pred[at+i.size].append(at)
 verdict=[]
 for path,cut in Q.local_paths(target,seen,pred,{0x1000}):
  state,f=Q.initial();constraints=[]
  for at,nxt in path:
   i=seen[at]
   if i.group(Q.A.capstone.CS_GRP_JUMP)and i.mnemonic!='jmp':
    c=Q.branch(i.mnemonic,f);constraints.append(c if nxt==i.operands[0].imm else z3.Not(c))
   else:state,f=Q.step(i,state,f)
  old=Q.A.expr(seen[target],state);new=state[3]+state[6];s=z3.Solver();s.add(*constraints,z3.ZeroExt(16,old)!=new);verdict.append(str(s.check()))
 actual=bool(verdict)and all(v=='unsat'for v in verdict);assert actual==expected,(name,verdict)
 out.append({'name':name,'expected_all_path_proof':expected,'actual_all_path_proof':actual,'path_verdicts':verdict})
domtests=[]
for name,pred,roots,expected in [('diamond',{1:[0],2:[0],3:[1,2]},{0},{3:0}),('additional-entry-veto',{1:[0],2:[0],3:[1,2]},{0,1},{3:-1}),('loop',{1:[0,1],2:[1]},{0},{2:1})]:
 vertices=set(pred)|{x for values in pred.values()for x in values};d,converged=Q.graph_dominators(dict.fromkeys(vertices),pred,roots);assert converged and all(d.get(k)==v for k,v in expected.items()),(name,d);domtests.append({'name':name,'converged':converged,'expected_idoms':expected})
(Q.O/'context-regressions.json').write_text(json.dumps({'tests':out,'dominator_tests':domtests,'failures':0,'scope':'Includes one unsafe incoming path, overwritten CMP flags, signed and partial writes, ranges and correlated upper halves; multi-entry and cyclic CFG dominators.'},indent=2));print('Context regressions',len(out),'+',len(domtests),'passed',flush=True)
