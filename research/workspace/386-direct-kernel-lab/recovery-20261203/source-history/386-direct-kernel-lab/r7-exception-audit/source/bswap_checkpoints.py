"""Z3 counterexamples to naive endpoint cancellation at actual fault sites.

This tests an explicit proposal (delete the two endpoint BSWAPs); it does not
claim that every possible fusion algorithm is impossible.
"""
from exception_gate import *
sys.path.insert(0,r'C:\Users\user\AppData\Local\Temp\win9x-z3')
import z3
DEST=OUT/'bswap';DEST.mkdir(exist_ok=True);(OUT/'proofs').mkdir(exist_ok=True)
REGS=['eax','ecx','edx','ebx','esp','ebp','esi','edi'];NAMES=['cf','pf','af','zf','sf','of']
def parity(v):
 bits=[z3.Extract(j,j,v)==1 for j in range(8)];p=bits[0]
 for q in bits[1:]:p=z3.Xor(p,q)
 return z3.Not(p)
class State:
 def __init__(self):self.regs={r:z3.BitVec(r,32)for r in REGS};self.flags={f:z3.Bool(f)for f in NAMES}
 def read(self,name):
  p,w,shift=reader.aliases[name];return z3.Extract(shift+w-1,shift,self.regs[p])
 def put(self,name,v):
  p,w,shift=reader.aliases[name];v=z3.simplify(v)
  if w==32:self.regs[p]=v;return
  mask=((1<<w)-1)<<shift;self.regs[p]=(self.regs[p]&~mask)|(z3.ZeroExt(32-w,v)<<shift)
 def value(self,i,o):
  if o.type==C.X86_OP_REG:return self.read(i.reg_name(o.reg))
  if o.type==C.X86_OP_IMM:return z3.BitVecVal(o.imm,o.size*8)
  raise ValueError('memory operand not executed in register prefix')
 def arithmetic(self,a,b,v,sub=False):
  n=a.size();sa=z3.Extract(n-1,n-1,a);sb=z3.Extract(n-1,n-1,b);sv=z3.Extract(n-1,n-1,v)
  self.flags={'cf':z3.ULT(a,b)if sub else z3.ULT(v,a),'of':z3.And(sa!=sb,sa!=sv)if sub else z3.And(sa==sb,sa!=sv),'af':z3.Extract(4,4,a^b^v)==1,'zf':v==0,'sf':sv==1,'pf':parity(v)}
 def step(self,i):
  m=i.mnemonic;o=i.operands
  if m=='nop':return
  if m in ['clc','stc','cmc']:
   self.flags['cf']=z3.BoolVal(m=='stc')if m!='cmc'else None if self.flags['cf']is None else z3.Not(self.flags['cf']);return
  if m=='lea':
   d=i.reg_name(o[0].reg);mem=o[1].mem;bits=i.addr_size*8;v=z3.BitVecVal(mem.disp,bits)
   for r,scale in[(mem.base,1),(mem.index,mem.scale)]:
    if r:
     name=i.reg_name(r)
     if name not in reader.aliases:raise ValueError('non-GPR LEA')
     x=self.read(name);x=z3.Extract(bits-1,0,x)if x.size()>bits else z3.ZeroExt(bits-x.size(),x)
     v=v+x*scale
   w=reader.aliases[d][1];v=z3.Extract(w-1,0,v)if bits>w else z3.ZeroExt(w-bits,v);self.put(d,v);return
  if not o or o[0].type!=C.X86_OP_REG:raise ValueError('not a modeled register instruction')
  d=i.reg_name(o[0].reg)
  if d not in reader.aliases:raise ValueError('non-GPR')
  a=self.read(d);w=a.size()
  if m=='bswap':
   if w!=32:raise ValueError('BSWAP r16 has undefined result')
   self.put(d,z3.Concat(*[z3.Extract(j+7,j,a)for j in range(0,32,8)]));return
  if m=='not':self.put(d,~a);return
  if m in ['bt','bts','btr','btc']:
   if len(o)!=2 or o[1].type!=C.X86_OP_IMM:raise ValueError('only immediate bit-index modeled')
   bit=o[1].imm&(w-1);self.flags={'cf':z3.Extract(bit,bit,a)==1,**{f:None for f in NAMES if f!='cf'}}
   if m!='bt':self.put(d,a|(1<<bit)if m=='bts'else a&~(1<<bit)if m=='btr'else a^(1<<bit))
   return
  if m in ['shl','sal','shr','sar']:
   if len(o)!=2 or o[1].type!=C.X86_OP_IMM:raise ValueError('only immediate shift modeled')
   count=o[1].imm&31
   if not count:return
   v=a<<count if m in ['shl','sal']else z3.LShR(a,count)if m=='shr'else a>>count
   cf=(z3.Extract(w-count,w-count,a)==1 if m in ['shl','sal']else z3.Extract(count-1,count-1,a)==1)if count<w else None
   of=z3.Xor(z3.Extract(w-1,w-1,v)==1,cf)if count==1 and m in ['shl','sal']else z3.Extract(w-1,w-1,a)==1 if count==1 and m=='shr'else z3.BoolVal(False)if count==1 and m=='sar'else None
   self.flags={'cf':cf,'of':of,'af':None,'zf':v==0,'sf':z3.Extract(w-1,w-1,v)==1,'pf':parity(v)};self.put(d,v);return
  if m in ['inc','dec','neg']:
   oldcf=self.flags['cf'];b=z3.BitVecVal(1,w)
   if m=='neg':v=-a;self.arithmetic(z3.BitVecVal(0,w),a,v,True)
   else:
    v=a+b if m=='inc'else a-b;self.arithmetic(a,b,v,m=='dec');self.flags['cf']=oldcf
   self.put(d,v);return
  if len(o)<2:raise ValueError('unsupported unary '+m)
  b=self.value(i,o[1]);b=z3.SignExt(w-b.size(),b)if b.size()<w else z3.Extract(w-1,0,b)if b.size()>w else b
  if m in ['mov','movzx','movsx']:
   b=self.value(i,o[1]);v=(z3.SignExt(w-b.size(),b)if m=='movsx'else z3.ZeroExt(w-b.size(),b))if b.size()<w else b;self.put(d,v);return
  if m=='xchg':
   if o[1].type!=C.X86_OP_REG:raise ValueError('memory XCHG')
   s=i.reg_name(o[1].reg);self.put(d,b);self.put(s,a);return
  if m in ['and','or','xor','test']:
   v=a&b if m in ['and','test']else a|b if m=='or'else a^b
   self.flags={'cf':z3.BoolVal(False),'of':z3.BoolVal(False),'af':None,'zf':v==0,'sf':z3.Extract(w-1,w-1,v)==1,'pf':parity(v)}
   if m!='test':self.put(d,v)
   return
  if m in ['add','sub','cmp']:
   v=a+b if m=='add'else a-b;self.arithmetic(a,b,v,m!='add')
   if m!='cmp':self.put(d,v)
   return
  raise ValueError('unmodeled '+m)
def compare(a,b):
 diffs={r:z3.simplify(a.regs[r]!=b.regs[r])for r in REGS};undefined=[]
 for f in NAMES:
  if a.flags[f]is None or b.flags[f]is None:undefined.append(f)
  else:diffs[f]=z3.simplify(a.flags[f]!=b.flags[f])
 solver=z3.Solver();solver.set(timeout=3000);solver.add(z3.Or(*diffs.values()));result=str(solver.check());query=solver.to_smt2();digest=hashlib.sha256(query.encode()).hexdigest();(OUT/'proofs'/(digest+'.smt2')).write_text(query)
 out={'defined_state_query':result,'query_sha256':digest,'undefined_flags_not_certified':undefined}
 if result=='sat':
  model=solver.model();out['input_registers']={r:model.eval(z3.BitVec(r,32),model_completion=True).as_long()for r in REGS};out['input_flags']={f:z3.is_true(model.eval(z3.Bool(f),model_completion=True))for f in NAMES};out['differing_components']=[r for r,e in diffs.items()if z3.is_true(model.eval(e,model_completion=True))];out['old_registers']={r:model.eval(a.regs[r],model_completion=True).as_long()for r in REGS};out['new_registers']={r:model.eval(b.regs[r],model_completion=True).as_long()for r in REGS}
 return out
def main():
 totals=collections.Counter();reports=[];examples=[]
 for path in(OLD/'bswap-pairs').glob('*.json'):
  if len(path.stem)!=64:continue
  report=json.loads(path.read_text());data=Path(report['source']).read_bytes();assert hashlib.sha256(data).hexdigest()==report['sha256'];aliases=report['aliases'];blocks={b['label']:b for b in reader.blocks(aliases[0],data)};items=[]
  for s in report['pairs']:
   b=blocks[s['block']];a=s['address'];end=s['end'];raw=b['buffer'][a-b['base']:end-b['base']];instructions=list(reader.details[s['mode']].disasm(raw,a));assert raw.hex()==''.join(i['bytes']for i in s['sequence'])
   result={'block':s['block'],'mode':s['mode'],'address':a,'end':end,'original_bytes':raw.hex(),'same_register':s['same_register'],'boundary_confirmed':s['boundary_confirmed'],'interior_direct_targets':s['interior_direct_targets'],'fixup_overlap':s['fixup_overlap'],'proposal':'Delete only the first and last BSWAP; retain every intervening instruction at its original address. This is a counterfactual analysis, not a code layout.','binary_change_applied':False,'strict_all_exception_equivalent':False}
   # Strengthen the previous fault classifier: MMX/x87/unknown and r16 BSWAP.
   result['strengthened_intermediate_hazards']=[{**rec(i),'reason':hazard(i,486)}for i in instructions[1:-1]if hazard(i,486)]
   if not s['same_register']:result['status']='different_endpoint_registers_not_cancellation'
   elif any(i.mnemonic=='bswap'and i.operands[0].size!=4 for i in instructions):result['status']='undefined_16bit_BSWAP_rejected'
   else:
    old=State();new=State();failure=None
    try:
     old.step(instructions[0]);first_checkpoint=None
     for i in instructions[1:-1]:
      why=hazard(i,486)
      if why:
       first_checkpoint=rec(i);first_checkpoint['reason']=why;result['checkpoint']=first_checkpoint;result['symbolic_comparison']=compare(old,new)
       q=result['symbolic_comparison'];result['status']='counterexample_at_intermediate_exception'if q['defined_state_query']=='sat'else'first_checkpoint_defined_state_equal_but_not_full_fusion_proof';break
      old.step(i);new.step(i)
     if first_checkpoint is None:
      old.step(instructions[-1]);result['final_comparison']=compare(old,new);q=result['final_comparison'];result['status']='normal_result_not_equal'if q['defined_state_query']=='sat'else'normal_defined_state_equal_no_operand_fault_in_window'
    except(Exception)as e:result['status']='unsupported_symbolic_prefix';result['reason']=str(e)
   result['strict_reason']='Removing BSWAP changes TF/debug retirement boundaries and intermediate register state; fetch faults, native #UD on 386, and old helper stack accesses require separate mapping. No handler/mapping is introduced.'
   items.append(result);totals[result['status']]+=1;totals['pairs']+=1;totals['with_strengthened_hazard']+=bool(result['strengthened_intermediate_hazards'])
   if s['boundary_confirmed']and result['status']=='counterexample_at_intermediate_exception':totals['confirmed_boundary_counterexamples']+=1
   if len(examples)<30 and result['status']=='counterexample_at_intermediate_exception':examples.append({'sha256':report['sha256'],'source':report['source'],'aliases':aliases,**result})
  (DEST/(path.stem+'.json')).write_text(json.dumps({'sha256':report['sha256'],'source':report['source'],'aliases':aliases,'pairs':items},indent=2));reports.extend(items)
 summary={'counts':dict(totals),'binary_changes_applied':0,'scope':'All 697 prior overlapping pair windows. Endpoint-cancellation proposal only; first synchronous checkpoint is enough to reject it, not enough to approve a different fusion. Different-register groups are not falsely treated as cancellation. Undefined BSWAP r16 is rejected. SMT prefix supports only modeled register instructions. Native 486 semantics is the reference; existing 386 helpers need separate fault mapping.','other_fusions_not_ruled_out_by_counterexample':True}
 (OUT/'bswap-summary.json').write_text(json.dumps(summary,indent=2));(OUT/'bswap-examples.json').write_text(json.dumps(examples,indent=2));print(json.dumps(summary),flush=True)
if __name__=='__main__':main()
