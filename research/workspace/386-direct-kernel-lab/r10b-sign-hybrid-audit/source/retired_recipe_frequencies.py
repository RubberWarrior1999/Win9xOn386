"""Generation copies and completed recipe-entry opcodes from the same signed run."""
from pathlib import Path
import json,gzip,collections,csv
O=Path(__file__).resolve().parent.parent;case=O/'generated-block-retired/original-am386'
meta=json.loads((case/'generated-objects.json').read_text());objects=meta['objects']
copies=[json.loads(x) for x in gzip.open(case/'code-copy-references.jsonl.gz','rt')]
analysis=json.loads((O/'recipe-superopt/generated-retired-analysis.json').read_text())
byid={r['record']:r for r in analysis['objects'] if r['case'].startswith('retired-')}
totals={r:dict(recipe=r,confirmed_generation_copies=0,generated_objects_with_fragment=0,completed_recipe_entry_opcodes=0,examples=[]) for r in range(42)}
unconfirmed=[]
for b in objects:
    body=(case/'objects'/f"object-{b['index']:04}.bin").read_bytes();freq=dict(byid[b['index']]['retired_instruction_counts']);seen=set();which=set()
    for c in copies[b['first_copy']:b['last_copy']]:
        mask=c['recipe_mask'];at=c['destination_offset']
        if c['destination_base']!=b['base'] or not mask:continue
        if mask&(mask-1):unconfirmed.append({'object':b['index'],'copy':c['index'],'reason':'ambiguous recipe mask'});continue
        r=mask.bit_length()-1;sample=bytes.fromhex(c['payload']);n=c['length']
        if not c['completed'] or len(sample)!=n or body[at:at+n]!=sample:
            unconfirmed.append({'object':b['index'],'copy':c['index'],'reason':'not a complete exact copy matching the emitted object'});continue
        t=totals[r];t['confirmed_generation_copies']+=1;which.add(r)
        # Identical repeated writes to one entry are multiple generations, not multiple executions.
        key=(r,at,n)
        if key in seen:continue
        seen.add(key);t['completed_recipe_entry_opcodes']+=freq.get(at,0)
        if len(t['examples'])<4:t['examples'].append({'object':b['index'],'copy':c['index'],'destination':at,'entry_opcode_completions':freq.get(at,0)})
    for r in which:totals[r]['generated_objects_with_fragment']+=1
run=json.loads((case/'results.json').read_text())['run_id']
result={'case':str(case),'run_id':run,'objects':len(objects),'rows':list(totals.values()),'unconfirmed':unconfirmed,'entry_count_is_not_whole_recipe_completion':True,'zero_means_not_observed_in_this_workload':True,'same_generation_and_execution_run':True,'counts_exclude_aborted_entry_opcodes':True,'scope':'Completed entry opcodes associated with complete byte-exact copied recipes. Internal backedges can reenter a fragment. Shared entries/duplicates are deduplicated per recipe and emitted object; entries are not independent kernel calls.'}
target=O/'recipe-superopt/retired-recipe-frequencies.json';target.write_text(json.dumps(result,indent=2),encoding='utf-8')
with target.with_suffix('.csv').open('w',newline='',encoding='utf-8-sig') as f:
    names=['recipe','confirmed_generation_copies','generated_objects_with_fragment','completed_recipe_entry_opcodes'];w=csv.DictWriter(f,fieldnames=names);w.writeheader();w.writerows({k:r[k] for k in names} for r in result['rows'])
print('Same-run recipe frequencies:',len(objects),'objects;',len(unconfirmed),'unconfirmed fragments',flush=True)
