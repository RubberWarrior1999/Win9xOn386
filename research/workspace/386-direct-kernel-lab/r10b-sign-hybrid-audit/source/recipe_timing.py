"""PIT A/B of memory recipes, with no GPR reserved as the harness counter."""
from lab import *
import sys
s=(P/'r8-prefix-movzx/source/lea67_timing.py').read_text()
s=s.replace("O=P/'r8-prefix-movzx/lea67/timing'","O=P/'r10b-sign-hybrid-audit/recipe-superopt/timing'")
s=s.replace("f'mov edi,{ITERATIONS}'","f'mov dword ptr [{MAIL+0x2000}],{ITERATIONS}'").replace("'dec edi'","f'dec dword ptr [{MAIL+0x2000}]'")
s=s.replace("'mov esi,0x87650001'","'mov esi,0x80000'")
s=s.replace("label+':','mov eax,0x89abcdef'","label+':','mov ecx,0x1357ffff','mov edx,0x2468abcd','mov edi,0x82000','push 2','popfd','mov eax,0x89abcdef'")
s=s.replace("'cld','mov al,0xff'","'cld','mov dword ptr [0x80000],0x89abcdef','mov al,0xff'",1)
s=s.replace("payload=image.ljust","assert len(machinecode)<MAIL-MAIN,'Do not overwrite mailbox';payload=image.ljust",1)
ns={'__file__':__file__,'__name__':'recipe_private_timing'}
exec(compile(s,'386-recipe-USE32-PIT','exec'),ns)
ns['PROFILES']['am5x86_160']=('am5x86',160000000,4,'486sp3c')
ns['PAIRS']=[
 ('load4','8b0683c604','ad',0x89abcdef),
 ('load16','668b0683c602','66ad',0x89abcdef),
 ('load_bswap','8b0683c60486c4c1c01086c4','ad86c4c1c01086c4',0xefcdab89),
 ('store0','26890783c704','ab',0x89abcdef),
 ('recipe38_exact15','8bc80facd8088bd986c4c1c01086c4','8bc887d80fa4d81886c4c1c01086c4',0xcdab89ff),
 ('actual_generated_store_block','8b0683c60426890783c70481c6f8ffffff','8b0683c604ab81c6f8ffffff',0x89abcdef)
]
ns['CUSTOM_SCOPE']='Bare-metal protected USE32, paging disabled; source80000h, destination82000h, stack90000h, loop counter private62000h. All non-stack GPRs may be modified by a body, inputs/DF0 reset each iteration.16 alternating AB/BA samples x1000 calls. PIT measures86Box interpreter only; isolated LODS/STOS flag differences are NOT a functional approval. No NOP or CPU selector in a measured body.'
ns['CUSTOM_COSTS']={name:{'Intel_80386_documented_body_cycles':{'load4':[6,5],'load16':[6,5],'load_bswap':[15,14],'store0':[4,4],'recipe38_exact15':[16,17],'actual_generated_store_block':[12,12]}[name],'prefetch_decode_segment_override_and_wait_states_excluded':True} for name,*_ in ns['PAIRS']}
ns['run'](sys.argv[1])
