from pathlib import Path
import json,hashlib,os
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r8-prefix-movzx/media';O.mkdir(exist_ok=True)
assert not json.loads((P/'r8-prefix-movzx/initializer-tests.json').read_text())['failures']
manifest={s:{}for s in['98fe','98se','me']}
for r in json.loads((P/'r8-prefix-movzx/build.json').read_text()):
 manifest[r['system']][r['file']]={'path':r['output'],'allowed_source_sha256':[r['sha256']],'sha256':r['output_sha256']}
(O/'patches.json').write_text(json.dumps(manifest,indent=2))
for system in manifest:
 dest=O/'baseline-main'/system;dest.mkdir(parents=True,exist_ok=True)
 for src in(P/'r6/media-e/cabs'/system/'validation').glob('*.CAB'):
  path=dest/src.name
  if not path.exists():os.link(src,path)
  else:assert path.read_bytes()==src.read_bytes()
builder=(P/'r5/build_cabinets.py').read_text().replace("O=R/'386-direct-kernel-lab/r5'","O=R/'386-direct-kernel-lab/r8-prefix-movzx/media'");(O/'build_cabinets.py').write_text(builder)
exec(compile(builder,'R8-independent-CAB-chains','exec'),{'__name__':'R8_CAB_builder'})
