from pathlib import Path
import json,os,hashlib
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media-d';O.mkdir(exist_ok=True);sha=lambda b:hashlib.sha256(b).hexdigest()
manifest={s:{}for s in ['98fe','98se','me']}
for label in ['GLU','XADD']:
 assert not json.loads((P/'r6/compact-imports'/label/'tests.json').read_text())['failures']
 for r in json.loads((P/'r6/compact-imports'/label/'build.json').read_text()):manifest[r['system']][Path(r['output']).name.lower()]={'path':r['output'],'allowed_source_sha256':[r['prior_prototype_sha256']],'sha256':r['sha256']}
for system in manifest:
 root=O/'baseline-main'/system;root.mkdir(parents=True,exist_ok=True)
 for src in(P/'r6/media-b/cabs'/system/'validation').glob('*.CAB'):
  dst=root/src.name
  if not dst.exists():os.link(src,dst)
  else:assert sha(dst.read_bytes())==sha(src.read_bytes())
(O/'patches.json').write_text(json.dumps(manifest,indent=2))
builder=(P/'r5/build_cabinets.py').read_text().replace("O=R/'386-direct-kernel-lab/r5'","O=R/'386-direct-kernel-lab/r6/media-d'");(O/'build_cabinets.py').write_text(builder);exec(compile(builder,'R6d-compact-metadata-CABs','exec'),{'__name__':'R6d_CAB_builder'})
(O/'tests.json').write_text(json.dumps({'failures':[],'scope':'1536 compact-import initializer comparisons plus the retained block/arena tests; Windows load checks separately.'},indent=2))
notes=(P/'r6/media-c/ISA386.TXT').read_bytes().replace(b'Experimental R6c',b'Experimental R6d')+b'\r\nR6d compacts DLL import metadata; no extra hot instruction is executed.\r\n';(O/'ISA386.TXT').write_bytes(notes)
s=(P/'r3/source/win9x-r3-isos.py').read_text().replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r6/media-d'")
a=s.index("notes='''");z=s.index('for system,label,sub',a);s=s[:a]+"notes=(O/'ISA386.TXT').read_bytes()\n"+s[z:]
s=s.replace("source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')","source=R/(label+' - 386 ISA R6c experimental.iso');dest=R/(label+' - 386 ISA R6d experimental.iso')\n assert not dest.exists(), 'Keep all earlier media revisions'")
s=s.replace("replacements['/CPUID386.TXT']=O/'ISA386.TXT'","replacements['/CPUID386.TXT']=O/'ISA386.TXT'\n replacements['/ISA386.TXT']=O/'ISA386.TXT'")
s=s.replace(" c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')",'')
exec(compile(s,'explicit-R6d-ISO-builder','exec'),{'__name__':'R6d_ISO_builder'})
