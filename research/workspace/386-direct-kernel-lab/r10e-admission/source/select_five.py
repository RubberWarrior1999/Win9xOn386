"""Choose existing, observed proof pairs. Do not synthesize more prototypes."""
from common import *
import collections,sys,types
from resources import require,sample
require('select-five-existing-candidates',3_000_000)
objects=json.loads((D/'windows/fe-A3/generated-objects.json').read_text())['objects'];q3=json.loads((D/'windows/fe-A3/generated-code-qualification.json').read_text())['rows'];q2=json.loads((D/'windows/fe-A2/generated-code-qualification.json').read_text())['rows'];a=json.loads((D/'expanded-superopt/generated-block-analysis.json').read_text());bycode={}
for q,r in zip(q2,a['objects']):bycode[q['code_SHA256']]=r['approved_replacement_chunks']
groups={};reader=DContent()
try:
 for obj,q in zip(objects,q3):
  if obj['first_entry'][7]&0x400:continue
  freq=dict(json.loads((D/f"windows/fe-A3/objects/frequency-{obj['index']:04}.json").read_text())['sites']);raw=reader.get(obj['index'])
  for ch in bycode[q['code_SHA256']]:
   proof=ch['proof'];key=(proof['original'],proof['alternative'])
   assert all(x['result']=='unsat' for x in proof['proofs'])
   g=groups.setdefault(key,{'old':key[0],'new':key[1],'mode':32,'family':ch['family'],'precondition':'DF0','normal_and_operand_fault_locally_equal_in_R10d':True,'completed_starts':0,'bytes_saved_local':proof['bytes_before']-proof['bytes_after'],'access_count':proof['memory_access_count'],'sites':[]})
   n=freq.get(ch['start'],0);g['completed_starts']+=n
   assert raw[ch['start']:ch['start']+len(bytes.fromhex(ch['old_prefix']))]==bytes.fromhex(ch['old_prefix'])
   g['sites'].append({'object':obj['index'],'offset':ch['start'],'phase':obj['phase'],'completed_starts':n,'code_sha256':q['code_SHA256'],'chunk_bytes_saved':ch['bytes_recovered'],'original_proof':proof['proofs'],'native_CPU_path_unchanged':True})
finally:reader.close()
ranked=sorted(groups.values(),key=lambda r:(-r['completed_starts'],r['access_count'],-r['bytes_saved_local'],len(bytes.fromhex(r['new']))))
selected=ranked[:5]
for n,r in enumerate(selected,1):
 r['id']=f'P{n}';r['admission']='pending_applicability_and_global_contracts';r['pending']=['DF0 guaranteed on all relevant entries','generator template and length/fixup references','code/data observers for this recipe and generated range','segment permissions and boundary fault equivalence','bank callback variant composition','concurrency/reentry and CPU-specific selection','whole-body profitability and WindowsA/B']
# Explicitly distinguish the five illustrative positive pairs from actual sites.
local=json.loads((D/'model-domain-review.json').read_text())['tests'];modelpairs=[]
for r in local:
 if r['normal_exit']!='unsat' or r['operand_fault']!='unsat':continue
 matches=[g for g in groups.values() if g['old']==r['old'] and g['mode']==r['mode']]
 modelpairs.append({'mode':r['mode'],'old':r['old'],'new':r['new'],'exact_dynamic_prototype_matches':len(matches),'static_site':('DIBENG1:09C3' if r['old']=='f7d86bc00603f0' else None),'decision':'Use as local semantic model; not an installed-site certificate without exact binding.'})
write('five-candidates.json',{'selected':selected,'existing_unique_proof_pairs_considered':len(groups),'catalogue_growth':0,'illustrative_model_binding':modelpairs,'rule':'Observed completed frequency first, then local exception/access simplicity and size. No global certification inferred.','prior_195_unchanged':True})
update('five','running','five-candidates.json',closed='Five existing observed pairs selected without creating new prototypes; illustrative examples distinguished from actual binary sites.')
checkpoint('five-existing-pairs-selected')
print(json.dumps({'selected':[{k:v for k,v in r.items() if k not in ['sites','pending']} for r in selected],'model_pairs':modelpairs},indent=2),flush=True);sample('selected-five',True)
