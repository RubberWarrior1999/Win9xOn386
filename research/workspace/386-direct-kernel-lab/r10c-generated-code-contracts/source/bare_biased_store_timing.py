"""Measure actual equal10-byte chunks; EDI=82003h makes both effective stores aligned."""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit';sys.path.insert(0,str(B/'source'))
OUT=P/'r10c-generated-code-contracts'
assert sys.argv[1] in ['386','dx2','dx4','am5x86','am5x86_160']
assert not (OUT/'biased10-timing'/sys.argv[1]).exists(),'Keep the earlier run intact; use a fresh output root.'
outer=(B/'source/recipe_timing.py').read_text().replace('r10b-sign-hybrid-audit/recipe-superopt/timing',(OUT.relative_to(P)/'biased10-timing').as_posix()).replace("'push 2','popfd'","'push 1026','popfd'").replace("'mov edi,0x82000'","'mov edi,0x82003'").replace("ns['run'](sys.argv[1])",'')
scope={'__file__':__file__,'__name__':'biased10_timing_setup'};exec(compile(outer,'bare-biased10-PIT-setup','exec'),scope);ns=scope['ns']
ns['PAIRS']=[('biased_store_exact10','268947fd83ef0483c608','8d7ffdab8d7f0383c608',0x89abcdef)]
ns['CUSTOM_COSTS']={'biased_store_exact10':{'documented_386_predecoded_body_cycles':[6,10],'documented_base_costs_exclude_prefetch_decode_segment_override_memory_wait_states':True}}
ns['CUSTOM_SCOPE']='Equal10-byte bodies, USE32, DF1, EDI=82003h so effective store82000h is aligned in both.16 alternating AB/BA samples x1000calls; initializer outside body same. Normal-exit equivalence is SMT-proved; raw #PF context differs by EDI3, so this is a cost hypothesis, not Windows integration approval. No NOP, jump, trampoline, stack operation or per-operation selector in either body.'
ns['run'](sys.argv[1])
