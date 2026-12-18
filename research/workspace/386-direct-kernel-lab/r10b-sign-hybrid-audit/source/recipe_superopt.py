"""Independent386 recipe family: byte-vector synthesis and memory-aware SSA.

No module, table or ISO is patched. A local proof is never an integration gate.
"""
from lab import *
import struct,itertools,collections,heapq
from capstone.x86 import *
from ne_fastload import parse
F=O/'recipe-superopt';F.mkdir(exist_ok=True)
MD=S.A.MDS[32];REG=S.A.REG;Q=S.Q

def decode(raw):
    ins=list(MD.disasm(raw,0))
    if sum(i.size for i in ins)!=len(raw):raise ValueError('Incomplete decode')
    return ins

def initial():
    return [z3.BitVec(n,32) for n in REG],{k:z3.Bool('initial_'+k) for k in S.FLAGS},z3.Array('initial_memory',z3.BitVecSort(32),z3.BitVecSort(8))

def effective(i,op,state):
    width=i.addr_size*8;m=op.mem;offset=z3.BitVecVal(m.disp,width)
    for r,scale in [(m.base,1),(m.index,m.scale)]:
        if r:offset+=Q.resize(Q.regread(state,i.reg_name(r)),width)*scale
    segment=i.reg_name(m.segment).upper() if m.segment else ('SS' if i.reg_name(m.base) in ['esp','ebp','sp','bp'] else 'DS')
    return segment,Q.resize(offset,32),z3.BitVec(segment+'_base',32)+Q.resize(offset,32)

def evaluate(raw):
    state,flags,mem=initial();trace=[];df=z3.Bool('initial_DF');ins=decode(raw)
    def read(segment,offset,address,n):
        trace.append({'kind':'read','segment':segment,'offset':offset,'linear':address,'width':n,'registers':list(state),'flags':dict(flags),'memory':mem})
        return z3.Concat(*[z3.Select(mem,address+j) for j in reversed(range(n))])
    for i in ins:
        if i.mnemonic=='xchg' and all(p.type==X86_OP_REG for p in i.operands):
            a,b=[i.reg_name(p.reg) for p in i.operands];av,bv=Q.regread(state,a),Q.regread(state,b);Q.regwrite(state,a,bv);Q.regwrite(state,b,av);continue
        if i.mnemonic=='bswap':
            name=i.reg_name(i.operands[0].reg);v=Q.regread(state,name)
            if v.size()!=32:raise ValueError('Undefined narrow BSWAP is not emulated')
            Q.regwrite(state,name,z3.Concat(*[z3.Extract(8*j+7,8*j,v) for j in range(4)]));continue
        if i.mnemonic.startswith('lods'):
            n={'lodsb':1,'lodsw':2,'lodsd':4}[i.mnemonic];idx='si' if i.addr_size==2 else 'esi';offset=Q.resize(Q.regread(state,idx),32);segment='DS';address=z3.BitVec('DS_base',32)+offset
            value=read(segment,offset,address,n);Q.regwrite(state,{1:'al',2:'ax',4:'eax'}[n],value);old=Q.regread(state,idx);Q.regwrite(state,idx,z3.If(df,old-n,old+n));continue
        if i.mnemonic.startswith('stos'):
            n={'stosb':1,'stosw':2,'stosd':4}[i.mnemonic];idx='di' if i.addr_size==2 else 'edi';offset=Q.resize(Q.regread(state,idx),32);address=z3.BitVec('ES_base',32)+offset
            trace.append({'kind':'write','segment':'ES','offset':offset,'linear':address,'width':n,'registers':list(state),'flags':dict(flags),'memory':mem});value=Q.regread(state,{1:'al',2:'ax',4:'eax'}[n])
            for j in range(n):mem=z3.Store(mem,address+j,z3.Extract(8*j+7,8*j,value))
            old=Q.regread(state,idx);Q.regwrite(state,idx,z3.If(df,old-n,old+n));continue
        if i.mnemonic=='mov' and any(op.type==X86_OP_MEM for op in i.operands):
            dst,src=i.operands
            if src.type==X86_OP_MEM:
                seg,offset,address=effective(i,src,state);value=read(seg,offset,address,src.size);Q.regwrite(state,i.reg_name(dst.reg),value)
            else:
                seg,offset,address=effective(i,dst,state);trace.append({'kind':'write','segment':seg,'offset':offset,'linear':address,'width':dst.size,'registers':list(state),'flags':dict(flags),'memory':mem});value=Q.regread(state,i.reg_name(src.reg)) if src.type==X86_OP_REG else z3.BitVecVal(src.imm,dst.size*8)
                for j in range(dst.size):mem=z3.Store(mem,address+j,z3.Extract(8*j+7,8*j,value))
        else:
            state,flags=S.step(i,list(state),dict(flags))
            # Logical AF is architecturally undefined, not a guaranteed zero.
            # Never let a convenient emulator value become an ISA guarantee.
            if i.mnemonic in ['and','or','xor','test']:flags['AF']=S.ub(i.mnemonic+'_AF')
    return dict(registers=state,flags=flags,memory=mem,accesses=trace,instructions=ins)

def defined(expr):return not any('undefined' in n for n in S.variables(expr))

def compare(old,new,pre=(),label='candidate'):
    a=evaluate(old);b=evaluate(new);constraints=[];skipped=[]
    constraints += [x!=y for x,y in zip(a['registers'],b['registers'])]+[a['memory']!=b['memory']]
    for f in S.FLAGS:
        if defined(a['flags'][f]):constraints.append(a['flags'][f]!=b['flags'][f])
        else:skipped.append(f)
    same=len(a['accesses'])==len(b['accesses']);fault=[]
    if same:
        for x,y in zip(a['accesses'],b['accesses']):
            if (x['kind'],x['segment'],x['width'])!=(y['kind'],y['segment'],y['width']):same=False;break
            constraints += [x['offset']!=y['offset'],x['linear']!=y['linear']]
            fault += [p!=q for p,q in zip(x['registers'],y['registers'])]+[x['memory']!=y['memory'],x['offset']!=y['offset'],x['linear']!=y['linear']]
            for f in S.FLAGS:
                if defined(x['flags'][f]):fault.append(x['flags'][f]!=y['flags'][f])
    feasible=z3.Solver();feasible.add(*pre);assert feasible.check()==z3.sat
    proofs=[]
    for name,conditions in [('normal_exit',constraints),('operand_fault_contexts',fault)]:
        q=z3.Solver();q.set(timeout=10000);q.add(*pre,z3.Or(*conditions) if same else z3.BoolVal(True));result=q.check();query=q.to_smt2();digest=hashlib.sha256(query.encode()).hexdigest();path=F/(label+'-'+name+'-'+digest[:12]+'.smt2');path.write_text(query,encoding='utf-8');row={'observation':name,'result':str(result),'SMT':str(path)}
        if result==z3.sat:row['counterexample']={str(v):str(q.model().eval(v,model_completion=True)) for v in [z3.BitVec(n,32) for n in REG]+[z3.Bool('initial_DF')]+[z3.Bool('initial_'+f) for f in S.FLAGS]}
        proofs.append(row)
    return {'original':old.hex(),'alternative':new.hex(),'bytes_before':len(old),'bytes_after':len(new),'preconditions':[str(x) for x in pre],'proofs':proofs,'original_final_undefined_flags_not_assumed_equal':skipped,'memory_access_count':len(a['accesses']),'same_segment_offset_width_and_order_required':True,'instruction_fetch_and_full_CFG_validation_separate':True,'integration_approved':False}

def permutation_synthesis():
    start=(0,1,2,3);goal=start[::-1];ops=[('xchg low bytes',2,3,lambda s:(s[1],s[0],s[2],s[3]))]
    for n in [1,2,3]:
        ops.append((f'rol32 {8*n}',3,3,lambda s,n=n:s[-n:]+s[:-n]))
        ops.append((f'ror32 {8*n}',3,3,lambda s,n=n:s[n:]+s[:n]))
        ops.append((f'shl32 {8*n}',3,3,lambda s,n=n:(None,)*n+s[:-n]))
        ops.append((f'shr32 {8*n}',3,3,lambda s,n=n:s[n:]+(None,)*n))
    todo=[(0,0,0,start,[])];best={start:(0,0)};serial=itertools.count(1);states=0;winner=None
    while todo:
        cycles,size,_,state,path=heapq.heappop(todo)
        if best[state]!=(cycles,size):continue
        states+=1
        if state==goal and winner is None:winner={'cycles':cycles,'bytes':size,'operations':path}
        for name,n,c,fn in ops:
            nxt=fn(state);score=(cycles+c,size+n)
            if nxt not in best or score<best[nxt]:best[nxt]=score;heapq.heappush(todo,(*score,next(serial),nxt,path+[name]))
    # Pure full-width LEA/ADD/SUB/SHL chains are affine modulo2^32.
    coefficient=z3.BitVec('affine_coefficient',32);constant=z3.BitVec('affine_constant',32);q=z3.Solver();q.add(constant==0,coefficient+constant==0x01000000,coefficient*256+constant==0x00010000);assert q.check()==z3.unsat
    (F/'LEA-affine-BSWAP-impossibility.smt2').write_text(q.to_smt2(),encoding='utf-8')
    return {'restricted_grammar':'Byte XCHG low0/1; full32 rotate/shift8,16,24. All reachable symbolic byte states exhausted, not all x86 instructions.','reachable_states':states,'minimum_cycles_then_bytes':winner,'original_BSWAP_replacement_is_optimal_in_this_grammar':winner['cycles']==9 and winner['bytes']==7,'flags_are_not_part_of_byte_permutation_search':'Every emitted alternative still needs SSA/flag proof. ROL and ROR can have different CF.','pure32_LEA_chain_cannot_implement_BSWAP':str(q.check()),'narrow_partial_writes_masks_and_nonlinear_operations_not_covered_by_affine_impossibility':True}

def fixup_sites(raw,a,segment):
    s=a['segments'][segment-1];out=[]
    if not s['fixup_bytes']:return out
    t=s['file_start']+s['file_body_size'];n=struct.unpack_from('<H',raw,t)[0]
    for j in range(n):
        kind,flags,at,target,off=struct.unpack_from('<BBHHH',raw,t+2+8*j);width={0:1,2:2,3:4,5:2,11:6,13:4}.get(kind&15,0);seen=set()
        while at!=65535 and at not in seen and at+max(width,2)<=s['file_body_size']:
            seen.add(at);out.append({'start':at,'end':at+width,'type':kind,'flags':flags,'target':target,'target_offset':off})
            if flags&4:break
            at=struct.unpack_from('<H',raw,s['file_start']+at)[0]
    return out

def main():
    m=json.loads((O/'template-maps/98fe-DIBENG.json').read_text());r=json.loads((O/'template-safe-modules/98fe/repair.json').read_text());raw=Path(r['original']).read_bytes();a=parse(raw);fixups=fixup_sites(raw,a,5);df0=z3.Not(z3.Bool('initial_DF'));catalog=[]
    for recipe in m['recipes']:
        if recipe['i386_incompatible_instructions']:continue
        data=bytes.fromhex(recipe['source_hex']);lo=recipe['source_offset'];hi=lo+len(data);ins=decode(data);freq=next((p for p in recipe['runtime_profiles'] if p['case']=='corrected-original-am386'),{})
        state=evaluate(data);used=set()
        for expr in state['registers']+list(state['flags'].values()):used.update(S.variables(expr))
        catalog.append({'recipe':recipe['recipe'],'source':lo,'length':len(data),'bytes':data.hex(),'instructions':[i.mnemonic+' '+i.op_str for i in ins],'fixup_overlaps':[f for f in fixups if lo<f['end'] and f['start']<hi],'input_parent_registers':sorted(set(REG)&used),'final_changed_parent_registers':[name for name,value in zip(REG,state['registers']) if not z3.is_true(z3.simplify(value==z3.BitVec(name,32)))],'flags_read_written_undefined':[{'instruction':i.mnemonic+' '+i.op_str,'capstone_EFLAGS_mask':hex(i.eflags)} for i in ins],'memory_contract':[{'kind':x['kind'],'segment':x['segment'],'offset':str(x['offset']),'width':x['width']} for x in state['accesses']],'source_used_as_data':True,'source_direct_execution_closure':False,'generation_count':freq.get('copied',0),'qualified_recipe_entry_fetches':freq.get('qualified_entry_fetches',0),'frequency_scope':'corrected original Am386 finite graphics workload, not system-wide frequency','descriptor':recipe['table_offset'],'generated_destinations':[x for x in recipe['runtime_destinations'] if x['case']=='corrected-original-am386'],'selection':recipe.get('builtin_386_predecessor','Shared or386-compatible recipe; not every row has a CPU choice.'),'full_generated_block_validation_required':True})
    proofs=[]
    for index,alt in [(4,'ad'),(7,'66ad'),(2,'ad86c4c1c01086c4'),(0,'ab')]:
        old=bytes.fromhex(m['recipes'][index]['source_hex']);new=bytes.fromhex(alt)
        p=compare(old,new,[df0],f'recipe{index}-isolated');p.update(recipe=index,theoretical_cycles_saved=1 if index!=0 else 0,flags_not_discarded=True,status='Isolated flag contract fails; only a certified enclosing block can authorize a shorter string form.');proofs.append(p)
    old=bytes.fromhex(m['recipes'][38]['source_hex']);alt=bytes.fromhex('8bc887d80fa4d81886c4c1c01086c4')
    # After XCHG, EBX holds original EAX, and ECX already copied original EAX.
    p=compare(old,alt,(), 'recipe38-exact15');p.update(recipe=38,exact_length=True,theoretical_cycles_before=16,theoretical_cycles_after=17,status='Exact-size register permutation alternative; slower by1 documented cycle, not promoted.');proofs.append(p)
    # A meaningful regression: flag differences disappear before the next operand
    # memory observation when a full flag-producing operation intervenes.
    context=bytes.fromhex('25ffffff00268907')
    p=compare(bytes.fromhex('8b0683c604')+context,bytes.fromhex('ad')+context,[df0],'contextual-load-AND-store');p['status']='Synthetic enclosing-block regression only, not an observed Windows optimization';proofs.append(p)
    p=compare(bytes.fromhex('8b0683c604268907'),bytes.fromhex('ad268907'),[df0],'load-store-fault-veto');p['status']='Counterexample must veto an unqualified load/store fusion';proofs.append(p)
    result={'system_family':['98fe','98se','me'],'new_independent_research_family':'original386_DIBENG_generator_recipes','recipes':sorted(catalog,key=lambda x:(-x['qualified_recipe_entry_fetches'],-x['generation_count'])),'proofs':proofs,'permutation_synthesis':permutation_synthesis(),'native486_templates_and_BSWAP_changed':False,'module_or_ISO_modified':False,'new_optimization_integrated':False,'Intel_costs_are_not_86Box_or_Windows_measurements':True,'references':['https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOV.htm','https://www.scs.stanford.edu/05au-cs240c/lab/i386/LODS.htm','https://www.scs.stanford.edu/05au-cs240c/lab/i386/STOS.htm','https://www.scs.stanford.edu/05au-cs240c/lab/i386/XCHG.htm']}
    (F/'family-catalog.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    assert proofs[-1]['proofs'][1]['result']=='sat'
    assert proofs[-2]['proofs'][0]['result']=='unsat' and proofs[-2]['proofs'][1]['result']=='unsat'
    assert proofs[4]['proofs'][0]['result']=='unsat'
    print('386 family',len(catalog),'recipes;',[(p.get('recipe',p['status'][:15]),[q['result'] for q in p['proofs']]) for p in proofs],result['permutation_synthesis'],flush=True)
if __name__=='__main__':main()
