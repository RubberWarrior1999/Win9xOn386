"""Whole sequences that separate speed, size and functional flag conditions."""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');sys.path.insert(0,str(P/'r8-prefix-movzx/source'));import lea67_timing as B
B.O=P/'r9-maximum-performance/sequence-controls';B.O.mkdir(exist_ok=True);B.PROFILES['am5x86_160']=('am5x86',160000000,4,'486sp3c');a=0x89abcdef;b=0x1234ffff;s=0x87650001;mask=0xffffffff
B.PAIRS=[('three-LEA-to-one','8d4473018d40048d4008','8d44730d',(b+s*2+13)&mask),('shorter-IMUL-can-be-slower','8d045b01c0','6bc306',(b*6)&mask),('AND-accumulator-versus-ModRM','25ffff0000','81e0ffff0000',a&65535),('ADD-short-versus-full-immediate','83c0ff','05ffffffff',(a-1)&mask)]
B.CUSTOM_SCOPE='Complete sequence and alternative-encoding controls. Same data/checksum and common call/RET/loop overhead. Shorter IMUL case compares GPR output only: its flags differ and require liveness proof before any functional substitution. These controls are not Windows patches. PIT is the pinned 86Box model, not physical-hardware or global Windows timing.'
B.CUSTOM_COSTS={name:{'scope':'Compare measured whole sequences; individual costs are not assumed additive.'}for name,*_ in B.PAIRS};B.run(sys.argv[1])
