"""Conservative incoming/reference audit for the single25byte Performance block."""
from common import *
import sys,struct,collections
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import ne_roots,decode_graph,C as CAP;from ne_fastload import parse
raw=(C/'constructor-candidates/98fe/DIBENG.DLL').read_bytes();ne=parse(raw);roots=ne_roots(raw,ne);allroots={k:set(v) for k,v in roots.items()};incoming=[];values=[];unresolved=[];graphs={};range_start,range_end=0x9c1,0x9dc
# Every internal relocation is conservatively a potential entry for code.
for seg in ne['segments']:
 p,n=seg['file_start'],seg['file_body_size']
 if not p:continue
 for j in range(seg['fixup_count']):
  kind,flags,source,target,to=struct.unpack_from('<BBHHH',raw,p+n+2+8*j)
  if flags&3==0 and target not in (0,255):allroots.setdefault(target,set()).add(to)
for seg in ne['segments']:
 if seg['flags']&1 or not seg['file_start']:continue
 body=raw[seg['file_start']:seg['file_start']+seg['file_body_size']];graph,scope=decode_graph(body,CAP.CS_MODE_32 if seg['flags']&0x2000 else CAP.CS_MODE_16,0,allroots.get(seg['index'],set()));graphs[seg['index']]=(graph,scope)
 for pc,i in sorted(graph.items()):
  istransfer=i.group(CAP.CS_GRP_JUMP) or i.group(CAP.CS_GRP_CALL)
  if istransfer and i.operands and i.operands[0].type==CAP.x86.X86_OP_IMM and seg['index']==1 and range_start<=i.operands[0].imm<range_end:incoming.append({'segment':1,'from':hex(pc),'to':hex(i.operands[0].imm),'instruction':i.mnemonic+' '+i.op_str})
  if not istransfer:
   for op in i.operands:
    if op.type==CAP.x86.X86_OP_IMM and range_start<=op.imm<range_end:values.append({'segment':seg['index'],'offset':hex(pc),'instruction':i.mnemonic+' '+i.op_str,'value':hex(op.imm),'may_be_non_address_constant':True})
  if seg['index']==1 and istransfer and (i.mnemonic in ('ljmp','lcall') or not i.operands or i.operands[0].type!=CAP.x86.X86_OP_IMM):
   before=[{'offset':hex(q.address),'bytes':q.bytes.hex(),'instruction':q.mnemonic+' '+q.op_str} for k,q in sorted(graph.items()) if pc-24<=k<=pc]
   unresolved.append({'offset':hex(pc),'instruction':i.mnemonic+' '+i.op_str,'predecessor_window':before})
observed=json.loads((B/'all-copy-observers-98fe.json').read_text());conflicts=[r for r in observed['references'] if r['segment']==1 and max(range_start,r['start'])<min(range_end,r['end'])]
registry=json.loads((B/'code-byte-observer-registry.json').read_text());mods=[r for r in registry['modules'] if r['module_sha256']==hashlib.sha256(raw).hexdigest()]
result={'source_sha256':hashlib.sha256(raw).hexdigest(),'window_start':range_start,'window_end':range_end,'NE_entry_roots_in_window':[hex(x) for x in roots.get(1,set()) if range_start<=x<range_end],'conservative_internal_fixup_roots_in_window':[hex(x) for x in allroots.get(1,set()) if range_start<=x<range_end],'direct_incoming':incoming,'nontransfer_immediates_in_window':values,'known_copy_observer_conflicts':conflicts,'unresolved_segment1_transfers':unresolved,'graph_scopes':{k:s for k,(g,s) in graphs.items()},'registry_global_closure':[r.get('global_read_copy_closure') for r in mods],'negative_scan_is_not_indirect_entry_closure':True,'admission':'PENDING_PERFORMANCE_AND_INDIRECT_DISPATCH_ANALYSIS'}
write('09C3-block-entry-audit.json',result);print(json.dumps({k:v for k,v in result.items() if k not in ['unresolved_segment1_transfers','graph_scopes']},indent=2),flush=True)
