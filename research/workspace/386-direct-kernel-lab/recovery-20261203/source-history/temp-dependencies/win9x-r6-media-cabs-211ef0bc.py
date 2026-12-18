from pathlib import Path
import json,sys,os,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media';O.mkdir(exist_ok=True)
manifest={s:{}for s in ['98fe','98se','me']};sha=lambda b:hashlib.sha256(b).hexdigest()
for folder in ['graphics-selector','second-pass','second-pass/xadd','second-pass/bswap-caves']:
 for r in json.loads((P/'r6'/folder/'build.json').read_text()):
  path=Path(r['output']);original=Path(r.get('baseline',r.get('source')))
  manifest[r['system']][path.name.lower()]={'path':str(path),'allowed_source_sha256':[sha(original.read_bytes())],'sha256':sha(path.read_bytes())}
for system in manifest:
 dst=O/'baseline-main'/system;dst.mkdir(parents=True,exist_ok=True)
 for src in (P/'r5/baseline-main'/system).glob('*.CAB'):
  overlay=P/'r5/cabs'/system/src.name;actual=overlay if overlay.exists()else src;target=dst/src.name
  if target.exists():assert sha(target.read_bytes())==sha(actual.read_bytes())
  else:os.link(actual,target)
(O/'patches.json').write_text(json.dumps(manifest,indent=2))
script=(P/'r5/build_cabinets.py').read_text().replace("O=R/'386-direct-kernel-lab/r5'","O=R/'386-direct-kernel-lab/r6/media'")
(O/'build_cabinets.py').write_text(script)
exec(compile(script,'R6-experimental-CAB-builder','exec'),globals())
