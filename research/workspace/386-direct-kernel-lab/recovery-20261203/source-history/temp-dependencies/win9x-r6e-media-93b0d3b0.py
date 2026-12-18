from pathlib import Path
import json,os,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media-e';O.mkdir(exist_ok=True);sha=lambda b:hashlib.sha256(b).hexdigest()
assert not json.loads((P/'r6/strict-final-arithmetic-gate.json').read_text())['failures'];assert not json.loads((P/'r6/compact-imports-strict/GLU/tests.json').read_text())['failures']
prior={r['system']:r for r in json.loads((P/'r6/compact-imports/GLU/build.json').read_text())};manifest={}
for r in json.loads((P/'r6/compact-imports-strict/GLU/build.json').read_text()):
 system=r['system'];manifest[system]={'glu32.dll':{'path':r['output'],'allowed_source_sha256':[prior[system]['sha256']],'sha256':r['sha256']}};root=O/'baseline-main'/system;root.mkdir(parents=True,exist_ok=True)
 for src in(P/'r6/media-d/cabs'/system/'validation').glob('*.CAB'):
  dst=root/src.name
  if not dst.exists():os.link(src,dst)
  else:assert sha(dst.read_bytes())==sha(src.read_bytes())
(O/'patches.json').write_text(json.dumps(manifest,indent=2));builder=(P/'r5/build_cabinets.py').read_text().replace("O=R/'386-direct-kernel-lab/r5'","O=R/'386-direct-kernel-lab/r6/media-e'");(O/'build_cabinets.py').write_text(builder);exec(compile(builder,'R6e-strict-GLU-CABs','exec'),{'__name__':'strict_GLU_CAB_builder'})
(O/'tests.json').write_text(json.dumps({'failures':[],'scope':'Strict final combined arithmetic flag gate and 768 three-site initializer cases; other blocks unchanged from R6d.'},indent=2))
notes=(P/'r6/media-d/ISA386.TXT').read_bytes().replace(b'Experimental R6d',b'Experimental R6e')+b'\r\nR6e retains only three GLU x5 sites per system; two x3 sites were withdrawn\r\nbecause their flags could be observed before a memory fault.\r\n';(O/'ISA386.TXT').write_bytes(notes)
s=(P/'r3/source/win9x-r3-isos.py').read_text().replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r6/media-e'")
a=s.index("notes='''");z=s.index('for system,label,sub',a);s=s[:a]+"notes=(O/'ISA386.TXT').read_bytes()\n"+s[z:]
s=s.replace("source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')","source=R/(label+' - 386 ISA R6d experimental.iso');dest=R/(label+' - 386 ISA R6e experimental.iso')\n assert not dest.exists(), 'Keep all earlier research revisions'")
s=s.replace("replacements['/CPUID386.TXT']=O/'ISA386.TXT'","replacements['/CPUID386.TXT']=O/'ISA386.TXT'\n replacements['/ISA386.TXT']=O/'ISA386.TXT'");s=s.replace(" c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')",'');exec(compile(s,'explicit-R6e-ISO-builder','exec'),{'__name__':'strict_GLU_ISO_builder'})
