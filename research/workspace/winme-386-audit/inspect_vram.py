from pathlib import Path
root=Path(__file__).resolve().parent
for p in (root/'reports/setup-386').glob('vram-*.bin'):
 if 'current' in p.name:continue
 d=p.read_bytes();needle=b'System Configuration'
 for stride in [4,8]:
  for phase in range(stride):
   pos=d[phase::stride].find(needle)
   if pos>=0:
    off=pos*stride+phase
    print(p.name,'header',hex(off),'stride',stride,'context',d[max(0,off-16):off+8].hex())
    # BIOS summary title sits at column 2. Infer candidate start of text page.
    for row in range(0,10):
     base=off-(row*80+2)*stride-0x60000
     if base%16==0:print(' candidate VRAM allocation offset',hex(base),'title row',row)
