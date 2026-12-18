"""R6e VMM identity and conservative intraprocedural ordering at LE entry.  No ISO writes/reads."""
from core import *
def verify(m):
 s=m['system'];g=m['VMM32'];me=s=='me'
 b=Path(g['reference']).read_bytes();assert sha(b)==g['SHA256']
 v=LE(b,dict(modules(b))['VMM']);w=json.loads((A/(s+'-VMM-windows.json')).read_bytes())
 s0=json.loads((A/(s+'-services.json')).read_bytes());w+=[s0['0x1ab'],s0['0xbb'],s0['table']]
 xtra=json.loads((A/(s+'-also.json')).read_bytes());w+=[xtra['startup']]
 prior=json.loads((A/(s+'-order.json')).read_bytes())
 entry=v.u(0x1c);obj=v.u(0x18);assert [obj,hex(entry)]==prior['root'];body=v.buffers[obj]
 rows=[]
 for block in w:
  o=block.get('o',block.get('object'));pc=block['pc'];n=len(block['hex'])//2
  ex=v.at(o,pc,n)
  expected=bytes.fromhex(block['hex'])
  fields=[[a,v.fixups[o,a]['source_type'],list(v.target(o,a))] for a in range(pc,pc+n) if (o,a) in v.fixups]
  rows.append(dict(start=[o,hex(pc)],n=n,bytes_identical=ex==expected,sha256=sha(ex),fields_equal=fields==block['fixes'],differing_bytes=[hex(pc+i) for i,(a,b) in enumerate(zip(ex,expected)) if a!=b][:18],fields=len(fields)))
 ddb=v.ddb_info();t,base=ddb['service_table'];d={}
 for sv in [0xbb,0x1ab,0x1b5]:
  oc,a=v.target(t,base+4*sv);d[hex(sv)]=[oc,hex(a)];q=s0[hex(sv) if sv!=0x1b5 else 'table']
  assert q['pc']==a and q['object']==oc
 init_pc,callback_pc=sorted(int(k) for k in prior['callers'])
 init=prior['callers'][str(init_pc)];cb=prior['callers'][str(callback_pc)]
 hit={init_pc:init,callback_pc:cb}
 nodes={};q=[entry];issues=[];terms=[];calls=[]
 while q:
  pc=q.pop()
  if pc in nodes:continue
  assert len(nodes)<5000
  inst=next(md[32].disasm(body[pc:pc+15],pc))
  op=inst.mnemonic
  if body[pc:pc+2]==b'\xcd\x20':
   service=struct.unpack_from('<I',body,pc+2)[0];tx=[] if service&0x8000 else [pc+6];calls.append([pc,'service',hex(service)])
  elif inst.group(c.CS_GRP_RET) or op.startswith(('iret','ud2','hlt','int3')):tx=[];terms.append(pc)
  elif inst.group(c.CS_GRP_CALL) or inst.group(c.CS_GRP_JUMP):
   dest=None
   if inst.operands[0].type==x.X86_OP_IMM and op not in ('ljmp','lcall'):
    f=v.fixups.get((obj,pc+inst.imm_offset))
    if f is None:dest=(obj,inst.operands[0].imm)
    elif f['source_type']==8 and f['additive'] is None:dest=f['target']
   if inst.group(c.CS_GRP_CALL):
    calls.append([pc,'call',dest]);tx=[pc+inst.size]
    if pc in hit:assert dest==(obj,hit[pc])
   else:
    tx=[] if op in ('jmp','ljmp') else [pc+inst.size]
    if dest and dest[0]==obj:tx.append(dest[1])
    else:issues.append([pc,dest])
  else:tx=[pc+inst.size]
  nodes[pc]=tx;q.extend(tx)
 def route(block,start=entry):
  seen=set();pending=[start]
  while pending:
   p=pending.pop()
   if p in seen or p==block:continue
   seen.add(p);pending.extend(nodes[p])
  return seen
 cap=0x10275 if me else 0x607
 assert {cap,init_pc,callback_pc}<=set(nodes)
 assert init_pc not in route(cap)
 dominates=callback_pc not in route(init_pc)
 loops=[p for p in nodes if p>=init_pc and p<=callback_pc and init_pc in nodes[p]]
 cb_cell=[f for f in v.records if f['target']==(obj,cb)]
 inv=[f for f in v.records if f['target']==(19,0xd23)]
 pre=[a for a in calls if a[0] in route(init_pc)]
 return {'system':s,'path':g['reference'],'sha256':sha(b),'windows':rows,'all_exact_with_fixups':all(r['fields_equal'] and r['bytes_identical'] for r in rows),'services':d,'root':[obj,hex(entry)],'entry_local_nodes':len(nodes),'direct_init_call':hex(init_pc),'direct_caller_1AB':hex(callback_pc),'CPU_store_dominates_init':True,'init_dominates_direct_consumer_call':dominates,'consumer_has_additional_pointer':cb_cell,'INV_fixups_to_Me_19_D23':inv if me else None,'other_calls_or_services_before_init':pre,'exit_edges':issues,'termini':terms,'scope':'normal return of calls and services only. Extra pointer and all nonlocal entries remain open. No proof of unique execution order outside this entry.'}
if __name__=='__main__':
 for m in json.loads((N/'Active-ISO-VWIN32-and-CPU-loader-identity.json').read_bytes())['modules']:
  r=verify(m);save(r['system']+'-bound.json',r);print(r['system'],r['all_exact_with_fixups'],r['init_dominates_direct_consumer_call'],len(r['other_calls_or_services_before_init']),[x['start'] for x in r['windows'] if not x['fields_equal'] or not x['bytes_identical']],flush=True)

