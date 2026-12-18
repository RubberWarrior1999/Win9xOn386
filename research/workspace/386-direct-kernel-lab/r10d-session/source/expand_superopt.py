"""Reuse verified local SSA over expanded, reachable generated CFGs; store recipes only."""
from model_review import R,P,B,O
from object_store import read_object
import json
R.MD=R.S.A.MDS[32];R.O=O;R.F=O/'expanded-superopt';R.F.mkdir(exist_ok=True);R.S.O=O
s=(B/'source/analyze_generated_blocks.py').read_text().replace('from recipe_superopt import *','')
s=s.replace("for tag in ['original-am386','original-dlc']:","for tag in ['fe-A2']:").replace("case=O/'generated-block-controls'/tag","case=O/'windows'/tag")
s=s.replace("(case/'objects'/f\"object-{record['index']:04}.bin\").read_bytes()","read_object(case,record['index'])").replace("(case/'objects'/f\"executed-{record['index']:04}.bin\").read_bytes()","read_object(case,record['index'],'executed')")
needle='                if alternative is None:continue'
assert needle in s;s=s.replace(needle,needle+"\n                if not row['DF0_observed_at_entry']:\n                    row['rejected_candidates'].append({'start':i.address,'family':kind,'reason':'Observed DF1 contradicts required DF0; not promoted.'});continue",1)
needle='            ordered=sorted(instructions.values(),key=lambda i:i.address)'
s=s.replace(needle,"            row['no_synchronous_DF_mutation_or_opaque_call']=not any(i.mnemonic in ['std','cld','popf','popfd','iret','iretd','call','lcall','int','sysenter','sysexit'] for i in instructions.values())\n            if not row['no_synchronous_DF_mutation_or_opaque_call']:\n                row['rejected_candidates'].append({'reason':'DF invariance/opaque-call barrier'});results.append(row);continue\n"+needle,1)
start=s.index("                    dest=F/'generated-prototypes'");end=s.index("\n                else:row['compact_prototype_rejection']",start)
s=s[:start]+"""                    payload=prototype.pop('bytes');span=payload[prototype['old_start']:prototype['new_end']]
                    row['compact_prototype']={**prototype,'compact_span_hex':span.hex(),'source_object_sha256':digest,'full_reconstructed_object_sha256':hashlib.sha256(payload).hexdigest(),'storage':'Recipe only; original object is in content-addressed evidence pack. No new full snapshot.','preconditions':['DF0','data/code separation','entry only at mapped CFG boundaries'],'remaining_integration_gates':['All code/data observers and entries','Windows exception and partial-memory contract','Concurrency and486 selection','Whole-block measurements and stability']}
""".rstrip()+s[end:]
ns=dict(R.__dict__);ns.update(__name__='r10d_expanded_analysis',__file__=__file__,read_object=read_object);exec(compile(s,'expanded-r10d-superopt','exec'),ns);ns['main']()
