from pathlib import Path
import zlib,json,re
R=Path(__file__).resolve().parents[1]
raw=zlib.decompress((R/'SB16AWE.INF.zlib').read_bytes());text=raw.decode('cp1252');sections={};section=''
for line in text.splitlines():
 if line.strip().startswith('['):section=line.strip();sections[section]=[]
 else:sections.setdefault(section,[]).append(line)
names=['[Creative]','[PNPB003_Device]','[PNPB003_Device.FactDef]','[SB16.CopyList]','[CTL0001_Device]','[SB16.AddReg]']
out={n:sections.get(n)for n in names};(R/'Me-installed-audio-INF-sections.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
