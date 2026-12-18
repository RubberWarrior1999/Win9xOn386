from pathlib import Path
import sys
P=Path(r'C:\Users\user\Downloads');sys.path.insert(0,str(P/'nt4-386-audit/tools/python'));import keystone
k=keystone.Ks(keystone.KS_ARCH_X86,keystone.KS_MODE_32)
lines=(P/'386-direct-kernel-lab/r10d-session/guest-expanded/assembly-attempt.txt').read_text().splitlines();bad=[]
for n,line in enumerate(lines):
    if line.endswith(':'):continue
    try:k.asm(line,addr=0x401000)
    except keystone.KsError as e:
        if e.errno!=keystone.KS_ERR_ASM_SYMBOL_MISSING:bad.append((n+1,line,str(e)))
print('Bad standalone instructions',bad[:30],flush=True)
