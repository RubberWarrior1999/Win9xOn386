"""Extend local string fusion to SUB/DF1 while keeping independent CPU/DF gates."""
from pathlib import Path
import sys,json
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';O=P/'r10c-generated-code-contracts'
sys.path.insert(0,str(B/'source'))
import recipe_superopt as R
R.O=O;R.F=O/'directional-superopt';R.F.mkdir(exist_ok=True);R.S.O=O
s=(B/'source/analyze_generated_blocks.py').read_text()
needle="    for tag in ['original-am386','original-dlc']:\n        case=O/'generated-block-controls'/tag"
assert needle in s;s=s.replace(needle,"    for tag,case in [('original-am386',O/'windows/original-am386')]:",1)
for reg,size in [('edi','s.size'),('esi','d.size')]:
    needle=f"if n.mnemonic=='add' and n.op_str==f'{reg}, {{{size}}}':"
    assert needle in s;s=s.replace(needle,f"if n.mnemonic in ['add','sub'] and n.op_str==f'{reg}, {{{size}}}':",1)
needle="                if alternative is None:continue"
replace=needle+"\n                reverse=n.mnemonic=='sub'\n                actual_DF=bool(record['first_entry'][7]&0x400)\n                if reverse!=actual_DF:\n                    row['rejected_candidates'].append({'start':i.address,'family':kind,'reason':'Observed DF does not match pointer direction; per-operation CLD/STD is not introduced.'});continue\n"
assert needle in s;s=s.replace(needle,replace,1)
needle="[z3.Not(z3.Bool('initial_DF'))]";assert needle in s;s=s.replace(needle,"[z3.Bool('initial_DF') if reverse else z3.Not(z3.Bool('initial_DF'))]",1)
needle="'family':kind,'bytes_recovered':len(prefix)-len(alternative)"
assert needle in s;s=s.replace(needle,"'family':kind,'required_DF':1 if reverse else 0,'bytes_recovered':len(prefix)-len(alternative)",1)
needle="            if row['approved_replacement_chunks']:"
replace="""            frequency=json.loads((case/'objects'/f"frequency-{record['index']:04}.json").read_text());sites=dict(frequency['sites']);row['retired_instruction_counts']=frequency['sites']
            row['no_DF_mutation_or_opaque_call_in_CFG']=not any(i.mnemonic in ['std','cld','popf','popfd','iret','iretd','call','lcall','int','sysenter','sysexit'] for i in instructions.values())
            for chunk in row['approved_replacement_chunks']:
                chunk['completed_site_opcodes']=sites.get(chunk['start'],0)
                chunk['CPU_profile_approval']=False
                chunk['Windows_integration_approved']=False
            if not row['no_DF_mutation_or_opaque_call_in_CFG']:
                row['rejected_candidates'].append({'reason':'Synchronous DF invariance/unknown-call proof not closed.'});row['approved_replacement_chunks']=[]
"""+needle
assert needle in s;s=s.replace(needle,replace,1)
s=s.replace("F/'generated-block-analysis.json'","F/'directional-analysis.json'")
exec(compile(s,'direction-qualified-generated-block-analysis','exec'),dict(__file__=__file__,__name__='__main__'))
