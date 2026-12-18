from pathlib import Path
import json,shutil
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media-c';O.mkdir(exist_ok=True)
for system in ['98fe','98se','me']:
 d=O/'cabs'/system;d.mkdir(parents=True,exist_ok=True);shutil.copy2(P/'r6/media-b/cabs'/system/'build.json',d/'build.json')
shutil.copy2(P/'r6/media-b/CAB-verification.json',O/'CAB-verification.json');shutil.copy2(P/'r6/media-b/tests.json',O/'tests.json')
notes=(P/'r6/media-b/ISA386.TXT').read_bytes().replace(b'Experimental R6b',b'Experimental R6c');(O/'ISA386.TXT').write_bytes(notes)
s=(P/'r3/source/win9x-r3-isos.py').read_text().replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r6/media-c'")
a=s.index("notes='''");z=s.index('for system,label,sub',a);s=s[:a]+"notes=(O/'ISA386.TXT').read_bytes()\n"+s[z:]
s=s.replace("source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')","source=R/(label+' - 386 ISA R6 experimental.iso');dest=R/(label+' - 386 ISA R6c experimental.iso')\n assert not dest.exists(), 'Keep all preceding media revisions'")
s=s.replace("replacements['/CPUID386.TXT']=O/'ISA386.TXT'","replacements['/CPUID386.TXT']=O/'ISA386.TXT'\n replacements['/ISA386.TXT']=O/'ISA386.TXT'")
s=s.replace(" c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')",'')
exec(compile(s,'explicit-R6c-ISO-builder','exec'),globals())
assert [r['changed_cabinets']for r in json.loads((O/'ISO-build.json').read_text())]==[2,2,1]
