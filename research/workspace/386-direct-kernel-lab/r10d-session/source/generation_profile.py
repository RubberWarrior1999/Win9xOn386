"""Retirement-based frequencies, separate generation events and conditional priorities."""
from resources import P,O,sample
from object_store import read_object
from pathlib import Path
import json,collections,statistics,hashlib
case=O/'windows/fe-A3';records=json.loads((case/'generated-objects.json').read_text())['objects']
qualified=json.loads((case/'generated-code-qualification.json').read_text())['rows']
prior=json.loads((O/'windows/fe-A2/generated-code-qualification.json').read_text())['rows']
prototypes=json.loads((O/'expanded-superopt/generated-block-analysis.json').read_text())['objects']
chunks={}
for r,p in zip(prior,prototypes):
 assert r['object']==p['record']
 signature=r['code_SHA256'];current=p.get('approved_replacement_chunks',[])
 if signature in chunks:
  assert [(x['start'],x['old_prefix'],x['new_prefix']) for x in chunks[signature]]==[(x['start'],x['old_prefix'],x['new_prefix']) for x in current]
 else:chunks[signature]=current
totals=collections.Counter();forms={};families=collections.Counter();potential=[];vetoed=[]
for b,q in zip(records,qualified):
 assert b['index']==q['object'];index=b['index'];ret=json.loads((case/'objects'/f'retirement-{index:04}.json').read_text());freq=json.loads((case/'objects'/f'frequency-{index:04}.json').read_text());assert not freq['overflow'];sites=dict(freq['sites']);assert sum(sites.values())==ret['retired']
 counts={'generated_objects':1,'copy_events':b['copy_events'],'recipe_copy_events':b['recipe_copy_events'],'external_entries':b['entries_from_outside_object'],'entry_fetches_with_backedges':b['entry_fetches'],'pre_fetches':b['instruction_fetches'],'completed_instructions_or_REPs':ret['retired'],'aborted':ret['aborted'],'partial_REP':ret['partial_REP']};totals.update(counts)
 form=forms.setdefault(q['code_SHA256'],collections.Counter());form.update(counts)
 raw=None
 for c in chunks[q['code_SHA256']]:
  if b['first_entry'][7]&0x400:
   vetoed.append({'object':index,'offset':hex(c['start']),'reason':'DF1 contradicts DF0 local contract'});continue
  if raw is None:raw=read_object(case,index)
  old=bytes.fromhex(c['old_prefix']);assert raw[c['start']:c['start']+len(old)]==old
  n=sites.get(c['start'],0);families[c['family']]+=n
  potential.append({'object':index,'phase':b['phase'],'code_sha256':q['code_SHA256'],'offset':hex(c['start']),'family':c['family'],'old':c['old_prefix'],'new':c['new_prefix'],'completed_start_count':n,'potential_bytes_per_generated_instance':c['bytes_recovered'],'measured_cycle_saving_for_this_exact_context':None,'Windows_integration_approved':False})
assert totals['pre_fetches']==totals['completed_instructions_or_REPs']+totals['aborted']+totals['partial_REP']
hot=[{'code_sha256':h,**dict(c),'completed_share':c['completed_instructions_or_REPs']/totals['completed_instructions_or_REPs']} for h,c in sorted(forms.items(),key=lambda p:p[1]['completed_instructions_or_REPs'],reverse=True)]
result={'case':'fe-A3','totals':dict(totals),'unique_executed_CFG_forms':len(forms),'hot_forms':hot,'candidate_family_completed_starts':dict(families),'conditional_candidates':potential,'attempts_reconciled_with_retirement_and_abort':True,'no_unqualified_site_weights':True,'generation_vs_execution_time':'Copy events and retirements are separately observed. No accurate end-to-end generation-cycle timer was collected; amortization and Windows throughput gains remain unmeasured.','break_even_contract':'Executions*proved contextual saving must exceed extra generation, selector, compacting and validation cost. Until both sides are measured and global contracts close, no dynamic optimizer is installed.','allocation':'No persistent space is certified; integer allocation has no eligible helper destinations. Cross-module or cross-generation byte pooling is forbidden.','priority':['close banked fault/observer contracts for high-retirement forms','XADD helper if persistent same-module storage is certified','CMPXCHG helper if complete atomic contract closes','BSWAP helper'],'Windows_changes':False}
result['current_run_DF_precondition_checked_per_object']=True;result['DF_vetoes']=vetoed
(O/'generated-frequency-priorities.json').write_text(json.dumps(result,indent=2));print({'totals':dict(totals),'families':dict(families),'candidate_instances':len(potential),'DF_vetoes':len(vetoed),'top5':hot[:5]},flush=True);sample('generation-frequency-analysis',True)
