"""Expand the actual MOVZX/CMP/JA indexed switch under explicit table conditions.
Loader-initial targets are not a runtime-writer or universal entry certificate.
"""
from pathlib import Path
import sys,json,hashlib,struct,datetime
N=Path(__file__).resolve().parents[1];P=N.parent.parent
sys.path[:0]=[str(N/'source'),str(P.parent/'xp486-cpuid/tools/python'),str(P/'r10-performance-integration/tools/python')]
from le_readonly_v3 import LE
import capstone as C,z3 as Z
md=C.Cs(C.CS_ARCH_X86,C.CS_MODE_32);md.detail=True;X=C.x86
contexts=json.loads((N/'Win32-compare-unresolved-contexts.json').read_text());contracts=json.loads((N/'Win32-Interlocked-worker-contracts.json').read_text())
w=(N/'source/audit_compare_unresolved_contexts.py').read_text();prefix=w[:w.index("contracts=json.loads(")]
space={'__file__':str(__file__),'__name__':'reuse_CFG_context_library'};exec(compile(prefix,'reuse-CFG-with-new-initial-switch-roots','exec'),space);audit=space['ns']['audit']
rows=[]
for m in contracts['modules']:
 system=m['system'];old=next(x for x in contexts['modules'] if x['system']==system);raw=Path(m['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==m['source_sha256'];le=LE(raw)
 sites=[t for t in old['witnesses'] if t['asm']=='jmp dword ptr [eax*4]'];assert len(sites)==1
 site=sites[0];o=site['object'];a=int(site['offset'],16);trail=list(reversed(site['one_reverse_rooted_path'][:4]));instructions=[]
 for item in trail:instructions.append(next(md.disasm(bytes.fromhex(item['instruction']['bytes']),int(item['offset'],16))))
 assert [i.mnemonic for i in instructions]==['movzx','cmp','ja','jmp']
 assert instructions[0].reg_name(instructions[0].operands[0].reg)=='eax' and instructions[0].operands[1].size==1
 assert instructions[1].op_str=='eax, 0x15';maximum=instructions[1].operands[1].imm
 assert all(x['via']=='fallthrough' for x in site['one_reverse_rooted_path'][:3])
 table=le.target(o,a+3);assert table
 targets=[]
 for k in range(maximum+1):
  cell=(table[0],table[1]+4*k);t=le.target(*cell);assert t and le.objects[t[0]-1]['flags']&4 and le.objects[t[0]-1]['flags']&0x2000
  targets.append({'index':k,'cell':cell,'target':t})
 byte=Z.BitVec(system+'_switch_input',8);idx=Z.ZeroExt(24,byte);base=Z.BitVec(system+'_table_object_base',32);length=len(le.buffers[table[0]]);begin=base+table[1];addr=begin+idx*4
 s=Z.Solver();s.add(Z.ULE(base,Z.BitVecVal(0xffffffff-length,32)),Z.ULE(idx,Z.BitVecVal(maximum,32)),Z.Or(Z.ULT(addr,begin),Z.UGE(addr+3,begin+4*(maximum+1))))
 assert s.check()==Z.unsat;q=N/('VWIN32-switch-bounds-'+system+'.smt2');q.write_text(s.to_smt2(),encoding='utf-8',newline='\n')
 reg=m['Win32_registration'];to,ta=reg['table'];roots={}
 for k in range(reg['count']):
  t=le.target(to,ta+8*(k+1))
  if t:roots[tuple(t)]='registered Win32 function '+hex(k)
 for t in targets:roots[tuple(t['target'])]='bounded initial indexed switch '+hex(a)+' index'+str(t['index'])
 graph=audit(le,roots);worker=next(w for w in m['workers'] if w['ordinal']=='0x5a');start=worker['target'][1]
 into=lambda t:t and t[0]==1 and start+16<=t[1]<start+24
 incoming=[t for t in graph['indirect_and_direct_transfers'] if any(into(u) for u in t['targets'])]
 reads=[t for t in graph['code_read_operands'] if into(t['target'])]
 rows.append({'system':system,'source_SHA256':m['source_sha256'],'site':[o,hex(a)],'dominating_local_prefix':trail,
 'table':table,'maximum_index':maximum,'initial_table_entries':targets,'query':q.name,'query_SHA256':hashlib.sha256(q.read_bytes()).hexdigest(),'result':'unsat',
 'old_rooted_instructions':old['same_rooted_instruction_count'],'new_rooted_instructions':graph['rooted_instruction_count'],'new_unresolved_transfer_count':graph['unresolved_transfers'],
 'unresolved_contexts':graph['unresolved_contexts'],'known_transfers_into_exact32_changed_interval':incoming,'known_code_reads_into_exact32_changed_interval':reads,
 'initial_switch_points_into_exact32_changed_interval':any(into(t['target']) for t in targets)})
 assert not incoming and not reads
out={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'modules':rows,'closed_subcontract':'Under the recorded local MOVZX/CMP/JA path and unchanged loader-initial table, the22 targets and index bounds are explicit; new targets are included in rooted analysis.',
 'open':['All-reaching-path dominance including indirect entries','Runtime table writers and selector/segment context','Remaining computed/externally supplied control and code observers'],
 'global_indirect_closure':False,'Windows_or_ISO_modified':False,'admitted':False}
p=N/'VWIN32-bounded-switch-expansion.json';assert not p.exists();p.write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps([{'system':r['system'],'instructions':r['new_rooted_instructions'],'unresolved':r['new_unresolved_transfer_count'],'table_entries':len(r['initial_table_entries'])} for r in rows]))
