"""DF propagation and internal incoming edges for selected existing instances.

This closes the recorded-root CFG scope, not unknown external entries.
"""
from common import *
from resources import require
import sys,collections
sys.path.insert(0,str(B/'source'));from graphics_template_inventory import decode_graph,C as CAP
require('selected-CFG-DF-and-direct-entries',3_000_000)
objects=json.loads((D/'windows/fe-A3/generated-objects.json').read_text())['objects'];selected=read('five-candidates.json')['selected'];reader=DContent();cache={};rows=[]
try:
 for r in selected:
  sites=[]
  for site in r['sites']:
   index=site['object'];obj=objects[index]
   if index not in cache:
    raw=reader.get(index);graph,scope=decode_graph(raw,CAP.CS_MODE_32,0,[obj['entry']]);edges={};unknown=[]
    for pc,i in graph.items():
     out=[];transfer=i.group(CAP.CS_GRP_JUMP) or i.group(CAP.CS_GRP_CALL)
     if transfer:
      if i.operands and i.operands[0].type==CAP.x86.X86_OP_IMM and i.mnemonic not in ('ljmp','lcall'):
       if i.operands[0].imm in graph:out.append(i.operands[0].imm)
      else:unknown.append(pc)
     if not i.group(CAP.CS_GRP_RET) and i.mnemonic not in ['jmp','ljmp','iret','iretd','hlt'] and pc+i.size in graph:out.append(pc+i.size)
     edges[pc]=out
    states=collections.defaultdict(set);states[obj['entry']].add(1 if obj['first_entry'][7]&0x400 else 0);todo=collections.deque([obj['entry']])
    while todo:
     pc=todo.popleft();i=graph[pc];state=set(states[pc])
     if i.mnemonic=='cld':state={0}
     elif i.mnemonic=='std':state={1}
     elif i.mnemonic in ['popf','popfd','iret','iretd'] or i.group(CAP.CS_GRP_CALL):state={0,1}
     for to in edges[pc]:
      old=len(states[to]);states[to].update(state)
      if len(states[to])!=old:todo.append(to)
    cache[index]=(graph,scope,edges,states,unknown)
   graph,scope,edges,states,unknown=cache[index];start=site['offset'];end=start+len(bytes.fromhex(r['old']));inside=[{'from':hex(pc),'to':hex(to)} for pc,out in edges.items() for to in out if start<to<end and not(start<=pc<end)];state=states.get(start,set())
   sites.append({'object':index,'offset':hex(start),'DF_states_from_recorded_root':sorted(state),'DF0_closed_in_this_scope':state=={0},'outside_direct_edges_into_consumed_interior':inside,'other_unresolved_transfers':list(map(hex,unknown)),'CFG_budget_exhausted':scope['budget_exhausted'],'CFG_overlapping_decodes':scope['overlapping_decodes'],'recorded_root':hex(obj['entry']),'does_not_certify_unknown_external_entries':True})
  rows.append({'candidate':r['id'],'sites':sites,'all_recorded_root_paths_DF0':all(s['DF0_closed_in_this_scope'] for s in sites),'all_consumed_interiors_have_no_outside_direct_edge':all(not s['outside_direct_edges_into_consumed_interior'] for s in sites),'all_graphs_complete_within_static_budget':all(not s['CFG_budget_exhausted'] and not s['CFG_overlapping_decodes'] for s in sites)})
finally:reader.close()
result={'candidates':rows,'analysis':'Conservative worklist DF lattice over rooted actual generated CFGs, all direct branch paths included, POPF/calls treated unknown.','unknown_external_entry_and_byte_observers_still_open':True,'new_synthesis_patterns':0,'Windows_integration_approved':False};write('selected-CFG-DF-certificates.json',result);update('five','scoped_CFG_checked','selected-CFG-DF-certificates.json',closed='Per-site DF propagation and outside-direct-edge checks completed on full recorded generated CFGs; unknown entries not inferred closed.');checkpoint('selected-CFG-DF-and-direct-edges');print([(r['candidate'],len(r['sites']),r['all_recorded_root_paths_DF0'],r['all_consumed_interiors_have_no_outside_direct_edge']) for r in rows],flush=True)
