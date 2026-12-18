"""Additional supported CPU, in its own directory, preserving R8 references."""
from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab');sys.path.insert(0,str(P/'r8-prefix-movzx/source'));s=(P/'r8-prefix-movzx/source/lea_sequence_timing.py').read_text();s=s.replace("B.P/'r8-prefix-movzx/lea-sequences/timing'","B.P/'r9-maximum-performance/extended-profile-timing'");s=s.replace("B.O.parent/'seed-proofs.json'","B.P/'r8-prefix-movzx/lea-sequences/seed-proofs.json'");s=s.replace('B.run(sys.argv[1])',"B.PROFILES['am5x86_160']=('am5x86',160000000,4,'486sp3c')\nB.run(sys.argv[1])");exec(compile(s,'additional-Am5x86-160-profile-PIT','exec'),{'__name__':'private_extended_profile','__file__':__file__})
