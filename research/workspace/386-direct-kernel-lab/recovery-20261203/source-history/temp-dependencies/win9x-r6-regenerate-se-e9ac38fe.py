from pathlib import Path
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6';O.mkdir(exist_ok=True)
s=(P/'r3/source/win9x-r3-isos.py').read_text()
s=s.replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r5'")
a=s.index("notes='''");z=s.index("for system,label,sub",a)
s=s[:a]+"notes=(O/'ISA386.TXT').read_bytes()\n"+s[z:]
s=s.replace("[('98fe','Windows 98 FE','WIN98'),('98se','Windows 98 SE','WIN98'),('me','Windows Me','WIN9X')]","[('98se','Windows 98 SE','WIN98')]")
s=s.replace("source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')","source=R/(label+' - 386 ISA R4.iso');dest=R/(label+' - 386 ISA R5 regenerated.iso')\n assert not dest.exists(), 'Preserve previous regeneration'")
s=s.replace("replacements['/CPUID386.TXT']=O/'ISA386.TXT'","replacements['/CPUID386.TXT']=O/'ISA386.TXT'\n replacements['/ISA386.TXT']=O/'ISA386.TXT'")
s=s.replace(" c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')",'')
s=s.replace("(O/'ISO-build.json').write_text","(P/'r6/SE-regeneration.json').write_text")
exec(compile(s,str(P/'r3/source/win9x-r3-isos.py'),'exec'),globals())
