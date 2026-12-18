"""PIT measurements for DF1 load/store and a size-preserving biased-store hypothesis."""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');B=P/'r10b-sign-hybrid-audit'
OUT=P/'r10c-generated-code-contracts'
assert sys.argv[1] in ['386','dx2','dx4','am5x86','am5x86_160']
assert not (OUT/'directional-timing'/sys.argv[1]).exists(),'Keep the earlier run intact; use a fresh output root.'
sys.path.insert(0,str(B/'source'))
outer=(B/'source/recipe_timing.py').read_text().replace('r10b-sign-hybrid-audit/recipe-superopt/timing',(OUT.relative_to(P)/'directional-timing').as_posix())
outer=outer.replace("'push 2','popfd'","'push 1026','popfd'")
outer=outer.replace("ns['run'](sys.argv[1])",'')
scope={'__file__':__file__,'__name__':'directional_timing_setup'};exec(compile(outer,'DF1-PIT-setup','exec'),scope);ns=scope['ns']
ns['PAIRS']=[('reverse_load4','8b0683ee04','ad',0x89abcdef),('reverse_load16','668b0683ee02','66ad',0x89abcdef),('reverse_store','26890783ef04','ab',0x89abcdef),('biased_store_restore_each_call','8d7f03268947fd83ef0483c608','8d7f038d7ffdab8d7f0383c608',0x89abcdef)]
ns['CUSTOM_COSTS']={'reverse_load4':{'documented_386_predecoded_body_cycles':[6,5]},'reverse_load16':{'documented_386_predecoded_body_cycles':[6,5]},'reverse_store':{'documented_386_predecoded_body_cycles':[4,4]},'biased_store_restore_each_call':{'documented_386_predecoded_body_cycles':[8,12],'not_a_documented_cycle_saving':True}}
ns['CUSTOM_SCOPE']='Bare-metal protected USE32; DF=1 reset outside each body with flags0x402; source80000h, destination82000h, stack90000h, private counter62000h.16 alternating AB/BA samples x1000calls. Model-only measurements, no Windows/MMIO/COW claim. Biased store includes both pointer LEAs in every call, same13-byte bodies and aligned effective write82000h. Its EDI differs at the memory fault checkpoint: functional promotion requires a separate relational restart proof.'
ns['run'](sys.argv[1])
