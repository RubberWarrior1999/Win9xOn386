from pathlib import Path
import json
O=Path(__file__).resolve().parent.parent
assert (O/'generated-block-retired/original-am386/results.json').exists(),'Wait for the private controller to finish and quit'
s=(O/'source/analyze_generated_blocks.py').read_text()
needle="    for tag in ['original-am386','original-dlc']:\n        case=O/'generated-block-controls'/tag"
replacement="    for tag,case in [('retired-original-am386',O/'generated-block-retired/original-am386'),('original-dlc',O/'generated-block-controls/original-dlc')]:"
assert needle in s;s=s.replace(needle,replacement,1)
s=s.replace("F/'generated-prototypes'","F/'generated-prototypes-retired'").replace("F/'generated-block-analysis.json'","F/'generated-retired-analysis.json'")
needle="            if tag=='original-dlc':row['native_reference_only']=True;results.append(row);continue"
extra="""            if tag!='original-dlc':
                frequency=json.loads((case/'objects'/f"frequency-{record['index']:04}.json").read_text());retirement=json.loads((case/'objects'/f"retirement-{record['index']:04}.json").read_text())
                sites=dict(frequency['sites']);assert sum(sites.values())==retirement['retired'] and not frequency['overflow']
                row['retirement']=retirement;row['retired_instruction_counts']=frequency['sites'];row['retired_entry_instruction_count']=sites.get(record['entry'],0)
                row['completed_external_kernel_exits']=sum(sites.get(i.address,0) for i in instructions.values() if i.mnemonic=='ljmp')
                row['post_callback_unaccounted_fetches']=record['instruction_fetches']-retirement['retired']-retirement['aborted']-retirement['partial_REP']
"""
assert needle in s;s=s.replace(needle,extra+needle,1)
needle="            if row['approved_replacement_chunks']:"
extra="""            for chunk in row['approved_replacement_chunks']:
                count=sites.get(chunk['start'],0);chunk['measured_retired_site_count']=count
                saving=6 if chunk['new_prefix']=='ab' else 1 if chunk['new_prefix'] in ['ad','66ad'] else None
                chunk['projected_model_cycles_saved_if_microcost_transfers']=None if saving is None else saving*count
                chunk['projection_excludes_generation_selection_compaction_cost_and_is_not_a_Windows_measurement']=True
"""
assert needle in s;s=s.replace(needle,extra+needle,1)
exec(compile(s,'retirement-qualified-generated-block-analysis','exec'),dict(__file__=__file__,__name__='__main__'))
