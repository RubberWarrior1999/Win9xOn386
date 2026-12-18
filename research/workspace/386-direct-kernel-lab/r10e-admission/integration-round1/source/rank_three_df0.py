"""Choose three existing sites. No new proof or unqualified timing weight."""
from pathlib import Path
import sys
E=Path(__file__).resolve().parents[2];sys.path.insert(0,str(E/'source'))
from common import *
pairs=read('five-candidates.json')['selected'];selected=[]
for priority,index in enumerate([4,2,0],1):
 pair=pairs[index];site=max(pair['sites'],key=lambda s:s['completed_starts'])
 selected.append({'priority':priority,'existing_pair':'P'+str(index+1),'source_case':'R10d FE-A3, not Me','object':site['object'],'offset':hex(site['offset']),'code_sha256':site['code_sha256'],'completed_starts':site['completed_starts'],'old':pair['old'],'new':pair['new'],'bytes_saved_if_admitted':5,'measured_cycle_saving_in_this_Windows_context':None,'local_Z3_and_rooted_DF0_direct_entries':'Reused from existing certificates, not rerun','emitter':{4:'Direct7byte source atDIBENG5:3376',2:'Recipe sources90D0/948E, descriptor/copy relation known',0:'Copy/emitter origin still unbound'}[index],'remaining':['indirect entry and code-observer closure','publication/later aliases/lifetime and banked-memory recovery','exact-context timing and generation-cost amortization'],'Windows_integration_approved':False})
write('integration-round1/three-DF0-priorities.json',{'UTC':now(),'criterion':'Known emitter and manageable contract first, then recorded dynamic starts; not an invented cycles score','selected':selected,'at_most_three_sites':True,'native_486_route_preserved':True,'persistent_certified_free_bytes':0,'eligible_XADD_CMPXCHG_BSWAP_destinations':0,'resource_allocation_decision':'No eligible semantic/storage contracts, so no helper movement is permitted; finite generated savings are not persistent module caves.','catalogue_growth':0,'new_Windows_optimizations':0})
print([(r['existing_pair'],r['object'],r['offset'],r['completed_starts'])for r in selected],flush=True)
