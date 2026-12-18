from recipe_superopt import *
import gzip
from capstone import CS_GRP_RET
data=json.loads((F/'family-catalog.json').read_text());pairs=json.loads((O/'recipe-CPU-selection-proof.json').read_text())['existing_alternative_pairs'];choice={p['compatible_386_recipe']:p for p in pairs}
def parent(name):
    for full,aliases in {'eax':['eax','ax','al','ah'],'ebx':['ebx','bx','bl','bh'],'ecx':['ecx','cx','cl','ch'],'edx':['edx','dx','dl','dh'],'esi':['esi','si'],'edi':['edi','di'],'esp':['esp','sp'],'ebp':['ebp','bp']}.items():
        if name in aliases:return full
    return name
for r in data['recipes']:
    ins=decode(bytes.fromhex(r['bytes']));reads=set();writes=set()
    for i in ins:
        rr,ww=i.regs_access();reads.update(parent(i.reg_name(x)) for x in rr);writes.update(parent(i.reg_name(x)) for x in ww)
    r['explicit_read_parent_registers']=sorted(reads&set(REG));r['written_parent_registers']=sorted(writes&set(REG));r['preserved_parent_registers']=sorted(set(REG)-writes)
    r['instruction_boundaries']=[{'source_offset':r['source']+i.address,'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str} for i in ins]
    if r['recipe'] in choice:r['selection']={'predicate':'(__WINFLAGS &4)!=0','stage':'code generation','compatible_recipe':r['recipe'],'native_partner':choice[r['recipe']]['native_486_recipe'],'observed_FE_Am386_WinFlags':0x825,'observed_FE_Cx486DLC_WinFlags':0x829,'other_CPU_Windows_runtime_flags_not_measured_here':True,'fixup_resolved_symbol':'KERNEL.#178 __WINFLAGS'}
    r['shared_or_distinct_source_aliases']=[x['recipe'] for x in data['recipes'] if x['recipe']!=r['recipe'] and x['source']<r['source']+r['length'] and r['source']<x['source']+x['length']]
combinations=collections.defaultdict(lambda:dict(generations=0,entry_fetches=0,outside_entries=0,examples=[]))
for folder in ['generated-block-controls','generated-block-frequency','generated-block-retired']:
    case=O/folder/'original-am386'
    if not (case/'results.json').exists():continue
    objects=json.loads((case/'generated-objects.json').read_text())['objects'];copies=[json.loads(line) for line in gzip.open(case/'code-copy-references.jsonl.gz','rt')]
    for b in objects:
        fragments=[];body=(case/'objects'/f"object-{b['index']:04}.bin").read_bytes()
        for c in copies[b['first_copy']:b['last_copy']]:
            mask=c['recipe_mask'];at=c['destination_offset']
            if c['destination_base']!=b['base'] or not(mask and not(mask&(mask-1))):continue
            equal=body[at:at+c['length']].hex()==c['payload'];fragments.append({'recipe':mask.bit_length()-1,'destination':at,'length':c['length'],'copied_bytes_equal_final_generated_object':equal})
        fragments.sort(key=lambda x:x['destination']);key=tuple(x['recipe'] for x in fragments);record=combinations[str(key)];record['generations']+=1;record['entry_fetches']+=b['entry_fetches'];record['outside_entries']+=b['entries_from_outside_object']
        if len(record['examples'])<3:record['examples'].append({'case':folder,'object':b['index'],'fragments':fragments})
data['observed_recipe_combinations']=[{'ordered_recipes':key,**v} for key,v in sorted(combinations.items(),key=lambda x:-x[1]['entry_fetches'])]
case=O/'generated-block-controls/original-am386';loaded=(case/'post-fixup-stage-1/segment-05.bin').read_bytes()
exit_code=[]
for i in MD.disasm(loaded[0xe7:0x120],0xe7):
    exit_code.append({'offset':i.address,'bytes':i.bytes.hex(),'instruction':i.mnemonic+' '+i.op_str})
    if i.group(CS_GRP_RET):break
data['bridge_and_exit']={'generation_bridge':{'segment':5,'offset':0xe5,'bytes':'66cb','meaning':'Operand16 RETF from USE32 generator to executable alias of object19'},'observed_generated_entry':0x934,'terminal_exit':'Generated far jump to DIBENG segment5:E7','loaded_exit_instructions':exit_code,'bytes_after_first_RETF_are_not_linearly_classified_as_code':True,'exit_liveness_note':'E7 reloads saved ESP into EAX, restores SS and ESP, pops EBP and RETFs. Normal ABI liveness can be weaker than full-GPR local proofs; fault/recovery contracts still constrain exploiting it.'}
data['all_compatible_recipe_fixup_overlaps']=sum(len(r['fixup_overlaps']) for r in data['recipes'])
data['CPU_specific_adjustment_words']=[0x365f,0x3663,0x3667,0x366b]
data['source_tables_and_native_recipes_remain_unmodified']=True
(F/'family-catalog-context.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
print('Enriched32 recipes; fixup overlaps',data['all_compatible_recipe_fixup_overlaps'],'observed combinations',len(combinations),flush=True)
