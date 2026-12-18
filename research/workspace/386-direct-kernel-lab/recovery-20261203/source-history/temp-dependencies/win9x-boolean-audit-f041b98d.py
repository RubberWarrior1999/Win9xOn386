from pathlib import Path
import sys,json,types,collections,hashlib,time,functools
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/boolean-v2';O.mkdir(exist_ok=True);(O/'proofs').mkdir(exist_ok=True)
sys.path[:0]=[str(T/'win9x-z3'),str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')]
import z3,keystone,capstone
reader=types.ModuleType('reader');exec((T/'win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__)
live=types.ModuleType('live');exec((T/'win9x-status-liveness.py').read_text(),live.__dict__)
eq=types.ModuleType('eq');exec((T/'win9x-equivalent-encodings.py').read_text(),eq.__dict__)
aliases=reader.aliases;flagbits={'cf':1,'pf':2,'af':4,'zf':8,'sf':16,'of':32};proofcache={};reports=[];started=time.monotonic();prooflog=(O/'SMT-proofs.jsonl').open('a',encoding='utf-8')
universalpath=P/'r6/boolean-normalization/theorems.json';universal=json.loads(universalpath.read_text());assert len(universal['proofs'])==32 and all(p['result']=='unsat'for p in universal['proofs']);universalsha=hashlib.sha256(universalpath.read_bytes()).hexdigest()
ks={m:keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32 if m==32 else keystone.KS_MODE_16)for m in [16,32]}
def swap(v):return int.from_bytes(v.to_bytes(4,'little'),'big')
def parity(x):return z3.Not(functools.reduce(z3.Xor,[z3.Extract(j,j,x)==1 for j in range(8)]))
def evaluate(ops,width):
 x=z3.BitVec('x',width);v=x;f={k:z3.Bool('initial_'+k)for k in flagbits}
 for mn,k in ops:
  before=v
  if mn=='and':v=v&k
  elif mn=='or':v=v|k
  elif mn=='xor':v=v^k
  elif mn=='not':v=~v
  elif mn=='mov':v=z3.BitVecVal(k,width)
  elif mn=='bswap':v=z3.Concat(*[z3.Extract(j+7,j,v)for j in range(0,32,8)])
  elif mn in ['bts','btr','btc']:
   bit=k&(width-1);f={key:None for key in flagbits};f['cf']=z3.Extract(bit,bit,before)==1
   v=before|(1<<bit)if mn=='bts'else before&~(1<<bit)if mn=='btr'else before^(1<<bit)
  elif mn in ['test','testself','cmp']:pass
  if mn in ['and','or','xor','test','testself']:
   out=before if mn=='testself'else v if mn!='test'else before&k
   f={'cf':z3.BoolVal(False),'of':z3.BoolVal(False),'af':None,'zf':out==0,'sf':z3.Extract(width-1,width-1,out)==1,'pf':parity(out)}
  if mn=='cmp':
   rhs=z3.BitVecVal(k,width);out=before-rhs;sa=z3.Extract(width-1,width-1,before);sb=z3.Extract(width-1,width-1,rhs);sr=z3.Extract(width-1,width-1,out)
   f={'cf':z3.ULT(before,rhs),'of':z3.And(sa!=sb,sa!=sr),'af':z3.Extract(4,4,before^rhs^out)==1,'zf':out==0,'sf':sr==1,'pf':parity(out)}
 return v,f
def proof(old,new,width):
 key=(tuple(old),tuple(new),width)
 if key in proofcache:return proofcache[key]
 # A checked composition of universally quantified mask rules is a proof for
 # every input, not sampling. It avoids rebuilding identical SAT problems for
 # thousands of concrete immediates. Keep flag reasoning separate.
 def signature(ops):
  full=(1<<width)-1;A=full;B=0;permuted=False
  for mn,k in ops:
   if mn=='and':A&=k;B&=k
   elif mn=='or':A&=~k;B|=k
   elif mn=='xor':B^=k
   elif mn=='not':B^=full
   elif mn=='mov':A=0;B=k
   elif mn=='bswap':A=swap(A);B=swap(B);permuted=not permuted
   elif mn in ['bts','btr','btc']:
    bit=k&(width-1)
    if mn=='bts':A&=~(1<<bit);B|=1<<bit
    elif mn=='btr':A&=~(1<<bit);B&=~(1<<bit)
    else:B^=1<<bit
   elif mn not in ['test','testself','cmp']:raise ValueError('Unsupported canonical operation '+mn)
   A&=full;B&=full
  return(A,B,permuted if A else False)
 original=signature(old);replacement=signature(new);assert original==replacement,(old,new,width,original,replacement)
 logical=lambda ops:bool(ops)and(ops[-1][0]in ['and','or','xor','testself']or ops[-1][0]=='test'and ops[-1][1]==(1<<width)-1)
 pure=lambda ops:all(m in ['not','bswap','mov']for m,k in ops)
 changed=4 if logical(old)and logical(new)else 0 if pure(old)and pure(new)else 63
 cert={'original':old,'replacement':new,'width':width,'original_canonical':original,'replacement_canonical':replacement,'universal_theorems_sha256':universalsha,'changed_status_mask':changed};serialized=json.dumps(cert,sort_keys=True);h=hashlib.sha256(serialized.encode()).hexdigest();prooflog.write(json.dumps({'id':h,'certificate':cert,'method':'Composition of Z3-proven universal bit-vector normalization rules'})+'\n')
 out={'data_equivalence':'unsat','method':'Checked canonical composition using 32 universal Z3 theorems','certificate_sha256':h,'proof_id':h,'certificate_log':'SMT-proofs.jsonl','universal_theorems':'../boolean-normalization/theorems.json','changed_or_undefined_status_mask':changed,'width':width,'flag_proof':'If both final flag producers are logical on the proved-equal final value, CF/OF/SF/ZF/PF agree and AF remains unproved. Pure NOT/BSWAP/MOV paths preserve flags. Other cases conservatively require all status flags dead.'};proofcache[key]=out;return out
 a,af=evaluate(old,width);b,bf=evaluate(new,width);s=z3.Solver();s.set(timeout=1000);s.add(a!=b);result=str(s.check());changed=0
 logical=lambda ops:bool(ops)and(ops[-1][0]in ['and','or','xor','testself']or ops[-1][0]=='test'and ops[-1][1]==(1<<width)-1)
 identityflags=lambda ops:all(m in ['not','bswap','mov']for m,k in ops)
 shortcut=result=='unsat'and logical(old)and logical(new)
 pureflags=identityflags(old)and identityflags(new)
 for f,mask in flagbits.items():
  if shortcut:
   if f=='af':changed|=mask
   continue
  if pureflags:continue
  if af[f]is None or bf[f]is None:changed|=mask;continue
  difference=z3.simplify(af[f]!=bf[f])
  if z3.is_false(difference):continue
  fs=z3.Solver();fs.set(timeout=1000);fs.add(difference)
  if fs.check()!=z3.unsat:changed|=mask
 query=s.to_smt2();h=hashlib.sha256((str(key)+query).encode()).hexdigest();querysha=hashlib.sha256(query.encode()).hexdigest();prooflog.write(json.dumps({'id':h,'query_sha256':querysha,'original':old,'replacement':new,'width':width,'query':query,'result':result})+'\n')
 out={'data_equivalence':result,'changed_or_undefined_status_mask':changed,'proof_id':h,'smt2_sha256':querysha,'SMT_log':'SMT-proofs.jsonl','original_expression':str(z3.simplify(a)),'replacement_expression':str(z3.simplify(b)),'width':width}
 proofcache[key]=out;return out
def flags_dead(instructions,start,mask):
 if not mask:return True
 remaining=mask
 for _,_,mn,op in instructions[start:start+32]:
  read,kill,known=live.model(mn,op)
  if read&remaining:return False
  remaining&=~kill
  if not remaining:return True
  if mn.startswith(('j','loop'))or mn in ['call','lcall','ret','retf','int','int3']or not known:return False
 return False
def parseop(mn,op):
 parts=op.split(', ');reg=parts[0]
 if reg not in aliases:return None
 width=aliases[reg][1]
 if mn=='not'and len(parts)==1:return reg,width,None
 if mn=='bswap'and len(parts)==1 and width==32:return reg,width,None
 if mn not in ['and','or','xor','bts','btr','btc','test','cmp']or len(parts)!=2:return None
 try:k=int(parts[1],0)
 except ValueError:return None
 if width==8 and mn in ['bts','btr','btc']:return None
 return reg,width,k&((1<<width)-1)
for n,(sha,rr)in enumerate(reader.groups.items(),1):
 cache=O/(sha+'.json')
 if cache.exists():reports.append(json.loads(cache.read_text()));continue
 row=rr[0];sites=[]
 try:
  for block in reader.blocks(row,Path(row['path']).read_bytes()):
   seq=list(reader.mds[block['mode']].disasm_lite(block['buffer'],block['base']));incoming=set()
   for a,z,mn,op in seq:
    if mn.startswith(('j','loop'))or mn in ['call','lcall']:
     try:incoming.add(int(op,0))
     except ValueError:pass
   for j,(address,size,mn,op)in enumerate(seq):
    parsed=parseop(mn,op)
    if not parsed:continue
    reg,width,_=parsed;full=(1<<width)-1;A=full;B=0;swapped=False;old=[]
    for end in range(j,min(j+8,len(seq))):
     a,z,m,o=seq[end];q=parseop(m,o)
     if not q or q[:2]!=(reg,width)or(end>j and a!=seq[end-1][0]+seq[end-1][1]):break
     k=q[2];old.append((m,k))
     if m=='and':A&=k;B&=k
     elif m=='or':A&=~k;B|=k
     elif m=='xor':B^=k
     elif m=='not':B^=full
     elif m=='bswap':A=swap(A);B=swap(B);swapped=not swapped
     elif m in ['bts','btr','btc']:
      bit=k&(width-1)
      if m=='bts':A&=~(1<<bit);B|=1<<bit
      elif m=='btr':A&=~(1<<bit);B&=~(1<<bit)
      else:B^=1<<bit
     A&=full;B&=full
     if end==j or swapped:continue
     proposals=[]
     if A==full and B==0:proposals.extend([[],[('testself',None)]])
     elif A==0:
      proposals.append([('mov',B)])
      if B==0:proposals.append([('and',0)])
      elif B==full:proposals.append([('or',full)])
     elif A==full:
      proposals.append([('xor',B)])
      if B==full:proposals.append([('not',None)])
     elif B==0:proposals.append([('and',A)])
     elif A==(~B&full):proposals.append([('or',B)])
     elif len(old)>2:proposals.append([('and',A),('xor',B)])
     original=block['buffer'][address-block['base']:a+z-block['base']];alts=[]
     for new in proposals:
      if len(new)>=len(old):continue
      lines=[('test '+reg+','+reg)if m=='testself'else m+' '+reg+(''if k is None else','+str(k))for m,k in new]
      try:raw=bytes(ks[block['mode']].asm('; '.join(lines))[0])if lines else b''
      except Exception:continue
      if len(raw)>=len(original):continue
      pr=proof(old,new,width)
      if pr['data_equivalence']!='unsat':continue
      mask=pr['changed_or_undefined_status_mask'];same=[]
      if raw:
       ii=list(reader.details[block['mode']].disasm(raw,0))
       if len(ii)==1:same=[x for x in eq.encodings(raw,reader.details[block['mode']])if x['length']==len(original)]
      alts.append({'instructions':'; '.join(lines)or'<remove identity>','bytes':raw.hex(),'bytes_recoverable_if_compacted':len(original)-len(raw),'nominal_386_execution_clocks_before':2*len(old)if all(m!='bswap'for m,k in old)else None,'nominal_386_execution_clocks_after':2*len(new),'proof':pr,'changed_flags_killed_before_observation':flags_dead(seq,end+1,mask),'exact_size_encodings':same})
     if alts:
      strong=block['strong']is not None and address in block['strong'];interior=sorted(x for x in incoming if address<x<a+z);overlap=any(x in block['covered']for x in range(address,a+z))
      sites.append({'block':block['label'],'address':address,'end':a+z,'mode':block['mode'],'register':reg,'width':width,'original_bytes':original.hex(),'original_instructions':'; '.join(m+' '+reg+(''if k is None else','+str(k))for m,k in old),'canonical_and_mask':A,'canonical_xor_mask':B,'strong_boundary':strong,'known_interior_entries':interior,'fixup_overlap':overlap,'alternatives':alts,'decision':'Candidate only; not integrated. Full indirect entries, exception/debug boundaries and load-time CPU policy must be certified. Register-only unary mask synthesis covers different immediate encodings and partial registers; arbitrary auxiliary-register logic remains pending.'})
  report={'sha256':sha,'aliases':rr,'source':row['path'],'sites':sites,'scope':'Linear declared code plus NE/LE strong boundary tags; consecutive unary logical/mask/bit/BSWAP windows up to eight instructions. Not an exhaustive solver for arbitrary auxiliary-register/dataflow programs.'}
 except Exception as exc:report={'sha256':sha,'source':row['path'],'error':str(exc),'sites':sites}
 prooflog.flush();cache.write_text(json.dumps(report,indent=2));reports.append(report)
 if n%100==0:print('Boolean modules',n,'/',len(reader.groups),'seconds',round(time.monotonic()-started),'proofs',len(proofcache),flush=True)
summary={'modules':len(reports),'errors':sum('error'in r for r in reports),'candidate_windows':sum(len(r['sites'])for r in reports),'windows_with_changed_flags_killed':sum(any(a['changed_flags_killed_before_observation']for a in s['alternatives'])for r in reports for s in r['sites']),'strong_NE_LE_candidate_windows':sum(s['strong_boundary']for r in reports for s in r['sites']),'unique_proof_certificates_this_run':len(proofcache),'universal_normalization_theorems':32,'solver':z3.get_full_version(),'binary_changes_applied':0,'bytes_physically_recovered':0,'scope':'Data proven by per-instance bit-vectors in early reports or composition of universal Z3-proven mask rules with checked concrete certificates. Defined flag equality is separate; unproved/undefined differences require a defined overwrite before any observer/fault. Candidate byte savings overlap and cannot be summed as realized savings. Memory/LOCK/concurrent accesses are excluded; nonadjacent auxiliary-register patterns remain pending.'}
prooflog.close();(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
