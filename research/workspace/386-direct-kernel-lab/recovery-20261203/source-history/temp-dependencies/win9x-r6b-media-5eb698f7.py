from pathlib import Path
import json,os,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media-b';O.mkdir(exist_ok=True);sha=lambda b:hashlib.sha256(b).hexdigest()
checks=json.loads((P/'r6/second-pass/acpi-caves-v2/tests.json').read_text());assert not checks['failures']and checks['actual_block_comparisons']==12288
assert not json.loads((P/'r6/second-pass/acpi-caves-v2/segment-tests.json').read_text())['failures']
manifest={s:{}for s in ['98fe','98se','me']}
for r in json.loads((P/'r6/second-pass/acpi-caves-v2/build.json').read_text()):
 system=r['system'];old=P/'r6/second-pass'/system/'ACPI.SYS';manifest[system]['acpi.sys']={'path':r['output'],'allowed_source_sha256':[sha(old.read_bytes())],'sha256':r['sha256']}
 root=O/'baseline-main'/system;root.mkdir(parents=True,exist_ok=True)
 for src in (P/'r6/media/cabs'/system/'validation').glob('*.CAB'):
  dst=root/src.name
  if not dst.exists():os.link(src,dst)
  else:assert sha(dst.read_bytes())==sha(src.read_bytes())
(O/'patches.json').write_text(json.dumps(manifest,indent=2))
code=(P/'r5/build_cabinets.py').read_text().replace("O=R/'386-direct-kernel-lab/r5'","O=R/'386-direct-kernel-lab/r6/media-b'");(O/'build_cabinets.py').write_text(code);exec(compile(code,'R6b-delta-CAB-builder','exec'),globals())
# Keep R6 and R5 ISOs intact; add the zero-growth initializer as a new R6b revision.
source=(Path(r'C:\Users\user\AppData\Local\Temp')/'win9x-r6-isos.py').read_text()
source=source.replace("O=P/'r6/media'","O=P/'r6/media-b'")
source=source.replace('Experimental R6 research build','Experimental R6b research build').replace('1394BUS initialization reuses old selector padding with zero file growth.','1394BUS and ACPI initialization reuse old selector padding with zero file growth.')
source=source.replace("source=R/(label+' - 386 ISA R5.iso');dest=R/(label+' - 386 ISA R6 experimental.iso')","source=R/(label+' - 386 ISA R6 experimental.iso');dest=R/(label+' - 386 ISA R6b experimental.iso')")
exec(compile(source,'R6b-ISO-wrapper','exec'),globals())
