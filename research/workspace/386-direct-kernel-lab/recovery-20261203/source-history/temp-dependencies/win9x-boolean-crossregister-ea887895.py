from pathlib import Path
import json,sys,types,collections,time,hashlib
T=Path(r'C:\Users\user\AppData\Local\Temp');R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/boolean-crossregister';O.mkdir(exist_ok=True);(O/'proofs').mkdir(exist_ok=True)
sys.path[:0]=[str(T/'win9x-z3'),str(R/'xp486-cpuid/tools/python'),str(R/'nt4-386-audit/tools/python')];import z3,keystone
reader=types.ModuleType('reader');exec((T/'win9x-multiply-inventory.py').read_text().split('started=time.monotonic();reports=[]')[0],reader.__dict__)
live=types.ModuleType('live');exec((T/'win9x-status-liveness.py').read_text(),live.__dict__);ks={m:keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_16 if m==16 else keystone.KS_MODE_32)for m in [16,32]}
bitproofs={};proofreports=[]
for width in [16,32]:
 x,mask=z3.BitVecs('x mask',width);onehot=z3.And(mask!=0,mask&(mask-1)==0)
 def operation(op,value):return value|mask if op=='bts'else value&~mask if op=='btr'else value^mask if op=='btc'else value
 for first in ['bts','btr','btc']:
  for second in ['bts','btr','btc']:
   final=operation(second,operation(first,x));cf=(operation(first,x)&mask)!=0
   last='stc'if first=='bts'else'clc'if first=='btr'else'cmc';newop=second if second!='btc'else'btr'if first=='bts'else'bts'if first=='btr'else'bt'
   newcf=z3.BoolVal(True)if last=='stc'else z3.BoolVal(False)if last=='clc'else z3.Not((x&mask)!=0)
   s=z3.Solver();s.add(onehot,z3.Or(final!=operation(newop,x),cf!=newcf));assert s.check()==z3.unsat;query=s.to_smt2();h=hashlib.sha256(query.encode()).hexdigest();(O/'proofs'/(h+'.smt2')).write_text(query);bitproofs[(width,first,second)]=(newop,last,h);proofreports.append({'width':width,'first':first,'second':second,'replacement':[newop,last],'data_and_CF':'unsat','other_status_flags':'Unproved/undefined; require defined overwrite before observation or fault','query_sha256':h})
(O/'bit-theorems.json').write_text(json.dumps(proofreports,indent=2))
def reg(n):return reader.aliases.get(n)
def independent(x,y):
 a=reg(x);b=reg(y)
 return bool(a and b and a[1]==b[1]and(a[0]!=b[0]or a[2]+a[1]<=b[2]or b[2]+b[1]<=a[2]))
def parsed(i):
 a,z,mn,op=i;parts=op.split(', ');return mn,parts
def negate(i):
 mn,pp=parsed(i)
 if mn=='not'and len(pp)==1 and reg(pp[0]):return(pp[0],False)
 if mn=='xor'and len(pp)==2 and reg(pp[0]):
  try:k=int(pp[1],0)
  except ValueError:return None
  if k&((1<<reg(pp[0])[1])-1)==(1<<reg(pp[0])[1])-1:return(pp[0],True)
 return None
def dead(seq,start,mask):
 for _,_,mn,op in seq[start:start+32]:
  if not mask:return True
  read,kill,known=live.model(mn,op)
  if read&mask:return False
  mask&=~kill
  if mn.startswith(('j','loop'))or mn in ['call','lcall','ret','retf','int','int3']or not known:return not mask
 return not mask
started=time.monotonic();reports=[]
for index,(sha,aliases)in enumerate(reader.groups.items(),1):
 cache=O/(sha+'.json')
 if cache.exists():reports.append(json.loads(cache.read_text()));continue
 row=aliases[0];sites=[]
 try:
  for block in reader.blocks(row,Path(row['path']).read_bytes()):
   seq=list(reader.mds[block['mode']].disasm_lite(block['buffer'],block['base']));targets=set()
   for a,z,mn,op in seq:
    if mn.startswith(('j','loop'))or mn=='call':
     try:targets.add(int(op,0))
     except ValueError:pass
   def add(j,length,assembly,identity,flagmask,theorem):
    window=seq[j:j+length]
    if len(window)!=length or any(window[k][0]+window[k][1]!=window[k+1][0]for k in range(len(window)-1)):return
    a=window[0][0];end=window[-1][0]+window[-1][1];old=block['buffer'][a-block['base']:end-block['base']]
    try:raw=bytes(ks[block['mode']].asm(assembly)[0])
    except Exception:return
    if len(raw)>=len(old):return
    decoded=list(reader.details[block['mode']].disasm(raw,0));assert sum(i.size for i in decoded)==len(raw)and not any(i.mnemonic in ['jmp','call','ret','nop']for i in decoded)
    theory=all(mn in ['and','or','xor','not','mov','test','cmp']for a,z,mn,op in window)and all(i.mnemonic in ['and','or','xor','not','mov','test','cmp']for i in decoded)
    sites.append({'block':block['label'],'mode':block['mode'],'address':a,'end':end,'identity':identity,'original_bytes':old.hex(),'original_instructions':'; '.join(m+' '+o for a,z,m,o in window),'replacement_bytes':raw.hex(),'replacement_instructions':'; '.join(i.mnemonic+' '+i.op_str for i in decoded),'bytes_recoverable_if_compacted':len(old)-len(raw),'nominal_386_execution_clocks_saved':2*(len(window)-len(decoded))if theory else None,'strong_boundary':block['strong']is not None and a in block['strong'],'known_interior_targets':sorted(x for x in targets if a<x<end),'fixup_overlap':any(x in block['covered']for x in range(a,end)),'changed_or_unproved_flag_mask':flagmask,'changed_flags_killed_before_observation':dead(seq,j+length,flagmask),'proof':theorem,'decision':'Candidate only; no binary change. Requires complete entries, relocation/compaction and intermediate exception/debug/fetch proof before reintegration.'})
   for j in range(len(seq)-1):
    m,p=parsed(seq[j]);n,q=parsed(seq[j+1])
    if len(p)==len(q)==2 and p==q and independent(*p):
     if m==n and m in ['and','or']:add(j,2,m+' '+','.join(p),'register idempotence',4,'89-identity Z3 catalog, universal idempotence; final logical value flags equal except undefined AF')
     if m==n=='xor':add(j,2,'test '+p[0]+','+p[0],'XOR cancellation with unchanged source',4,'Z3 universal XOR cancellation; source/destination slices disjoint, TEST generates flags from restored result')
     if(m,n)in [('and','or'),('or','and')]:add(j,2,'mov '+p[0]+','+p[1],'register absorption',63,'Z3 absorption/commutativity catalog; disjoint source preserved; MOV does not reproduce logical flags without later overwrite')
    if seq[j][2:]==seq[j+1][2:]and m in ['test','cmp']and len(p)==2 and all(reg(x)for x in p):add(j,2,m+' '+','.join(p),'redundant comparison/test',4 if m=='test'else 0,'Same unchanged register inputs; second producer yields identical defined flags. TEST AF remains unproved.')
    if m in ['bts','btr','btc']and n in ['bts','btr','btc']and len(p)==len(q)==2 and p[0]==q[0]and reg(p[0]):
     width=reg(p[0])[1]
     try:bit=int(p[1],0)&(width-1);other=int(q[1],0)&(width-1)
     except ValueError:continue
     if width in [16,32]and bit==other:
      op,last,h=bitproofs[(width,m,n)];add(j,2,op+' '+p[0]+','+str(bit)+';'+last,'bit transformation with CF reconstruction',62,{'SMT':'proofs/'+h+'.smt2','data_and_CF':'universally equal for every one-hot mask','other_flags':'Require later defined overwrite'})
    if j+5<=len(seq):
     g=seq[j:j+5];a=negate(g[0]);b=negate(g[1]);c=negate(g[3]);d=negate(g[4]);center,pp=parsed(g[2])
     if a and b and c and d and a[0]==c[0]and b[0]==d[0]and independent(a[0],b[0])and center in ['and','or']and pp==[a[0],b[0]]:
      flags=30 if d[1]else 4 if c[1]else 28
      add(j,5,('or'if center=='and'else'and')+' '+a[0]+','+b[0],'De Morgan with restored auxiliary register',flags,{'catalog':'De Morgan + double-negation universal Z3 proofs','partial_registers':'Source and destination bit slices are disjoint; auxiliary restored','flags':'CF/OF remain clear; final XOR-on-destination reproduces output flags if auxiliary restore is NOT, otherwise conservative SF/ZF/PF/AF mask'})
  report={'sha256':sha,'aliases':aliases,'source':row['path'],'sites':sites}
 except Exception as exc:report={'sha256':sha,'source':row['path'],'error':str(exc),'sites':sites}
 cache.write_text(json.dumps(report,indent=2));reports.append(report)
 if index%200==0:print('cross-register modules',index,'/',len(reader.groups),'seconds',round(time.monotonic()-started),flush=True)
summary={'modules':len(reports),'errors':sum('error'in r for r in reports),'candidate_windows':sum(len(r['sites'])for r in reports),'identities':dict(collections.Counter(s['identity']for r in reports for s in r['sites'])),'data_and_CF_bit_theorems':len(proofreports),'binary_changes_applied':0,'scope':'Adjacent register-register identities, identical TEST/CMP, five-operation De Morgan with restored auxiliary (NOT or XOR-all-ones), and paired BTS/BTR/BTC with exact CF reconstruction. Normalized partial-register slices and bit indices. Excludes memory/concurrency; arbitrary nonadjacent dataflow remains open.'};(O/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary),flush=True)
