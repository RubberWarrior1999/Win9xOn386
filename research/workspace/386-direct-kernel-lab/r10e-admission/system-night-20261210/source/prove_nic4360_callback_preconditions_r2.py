"""Close local callback dominance and aligned target bounds, not global lifetime."""
from pathlib import Path
import sys,json,hashlib,datetime,collections
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
import capstone as C,pefile,z3 as Z
e=json.loads((N/'NIC4360-entry-audit.json').read_text());path=P/'full-audit/stock/me/BASE2/nic1394.sys';raw=path.read_bytes()
assert hashlib.sha256(raw).hexdigest()==e['source_SHA256'];pe=pefile.PE(data=raw)
r4=Path(json.loads((N/'NIC4360-PIT-preparation.json').read_text())['preserved_reference']);rp=pefile.PE(str(r4))
assert pe.get_data(0x430e,0x95)==rp.get_data(0x430e,0x95)
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True
ins={int(row['RVA'],16):next(md.disasm(bytes.fromhex(row['bytes']),int(row['RVA'],16))) for row in e['function_CFG']}
nodes=set(ins);root=0x430e;successors={a:set() for a in nodes};predecessors={a:set() for a in nodes}
for a,i in ins.items():
 if i.group(C.CS_GRP_RET):continue
 if i.group(C.CS_GRP_JUMP):
  assert i.operands[0].type==C.x86.X86_OP_IMM
  successors[a].add(i.operands[0].imm)
  if i.mnemonic!='jmp':successors[a].add(a+i.size)
 else:successors[a].add(a+i.size)
 assert successors[a]<=nodes,(hex(a),successors[a]-nodes)
 for b in successors[a]:predecessors[b].add(a)
dom={a:({a} if a==root else set(nodes)) for a in nodes}
changed=True
while changed:
 changed=False
 for a in sorted(nodes-{root}):
  d={a}|set.intersection(*(dom[b] for b in predecessors[a]))
  if d!=dom[a]:dom[a]=d;changed=True
required={0x4314:'signature check',0x4329:'KfAcquireSpinLock call',0x4335:'EDI = ESI+1Ch',
 0x433c:'actual leaf read helper',0x4341:'ECX = 10000h',0x4346:'previous-state TEST'}
assert set(required)<=dom[0x4360]
leaf=pe.get_data(0x65ba,9);assert leaf.hex()=='8b4424048b00c20400'
leaf_ins=list(md.disasm(leaf,0x65ba));writes=set()
for i in leaf_ins:
 _,w=i.regs_access();writes.update(i.reg_name(x) for x in w)
assert not writes&{'esi','edi','ecx'}
ancestors={0x4360};todo=[0x4360]
while todo:
 for a in predecessors[todo.pop()]:
  if a not in ancestors:ancestors.add(a);todo.append(a)
between=[a for a in nodes&ancestors if 0x4335<=a<0x4360]
assert all(not ins[a].group(C.CS_GRP_CALL) or a==0x433c for a in between)
queries=[];base=Z.BitVec('successful_allocation_base',32);target=base+0x24
assume=Z.And((base&3)==0,Z.ULE(base,Z.BitVecVal(0xffffffff-0x138,32)))
for name,bad in [('aligned-target', (target&3)!=0),('no-split-page',Z.UGT(target&0xfff,Z.BitVecVal(0xffc,32))),
 ('within-allocation',Z.Or(Z.ULT(target,base),Z.UGT(target+3,base+0x137)))]:
 s=Z.Solver();s.add(assume,bad);assert s.check()==Z.unsat
 p=N/('NIC4360-callback-'+name+'.smt2');assert not p.exists();p.write_text(s.to_smt2(),newline='\n')
 queries.append({'name':name,'result':'unsat','query':p.name,'SHA256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stock_SHA256':e['source_SHA256'],
 'R4_active_payload_SHA256':hashlib.sha256(r4.read_bytes()).hexdigest(),'callback_window_byte_equal_stock_R4':True,
 'CFG_instructions':len(nodes),'candidate_RVA':'0x4360','dominating_evidence':[{'RVA':hex(a),'meaning':text} for a,text in required.items()],
 'leaf_read_helper':{'RVA':'0x65ba','bytes':leaf.hex(),'does_not_write_ESI_EDI_ECX':True},'queries':queries,
 'conditional_local_preconditions_closed':['Candidate mask is exactly 10000h on every path from registered callback root',
  'EDI denotes callback context +1Ch, preserved by the actual leaf helper',
  'For a DWORD-aligned successful 138h-byte allocation with no wrap, target DWORD lies inside allocation and one 4KB page'],
 'external_contracts_not_inferred':['KfAcquireSpinLock preserves callee-saved ESI and does not invalidate callback context',
  'NDIS supplies a live context and allocations retain documented alignment/RW lifetime'],
 'remaining':['Live driver binding and actual callback invocation frequency','Global indirect entries and code observers',
  'Ownership/refcount and allocator lifetime across callbacks','Native timing and Windows recovery/regression'],
 'generic_NMI_exclusion_required_for_native_LOCK_OR':False,'admitted':False,'Windows_disks_ISOs_modified':False}
p=N/'NIC4360-callback-precondition-contract.json';assert not p.exists();p.write_text(json.dumps(out,indent=2))
print(json.dumps({'CFG_instructions':len(nodes),'dominators_closed':len(required),'SMT_UNSAT':len(queries),'admitted':False}))
