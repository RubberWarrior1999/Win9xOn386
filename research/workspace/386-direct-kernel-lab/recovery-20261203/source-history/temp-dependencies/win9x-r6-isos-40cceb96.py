from pathlib import Path
import json
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r6/media'
notes='''Experimental R6 research build - Windows 98 FE, 98 SE and Me

Preserves R5 repairs and all previous ISO revisions. No product key, personal
name or organization is embedded. The interactive boot image is unchanged.

386-only load initialization selects the reviewed GLU32 IMUL/LEA sites,
WBEMCOMN in-place LOCK ADD, ACPI in-place protected OR block, and direct
1394BUS BSWAP fallback routes. 486 and newer keep their prior native paths.
1394BUS initialization reuses old selector padding with zero file growth.
No new operation-local CPU selector is added. Old backups/helpers remain.

Kernel atomic substitutions retain the existing uniprocessor, ordinary
resident nonfaulting RAM contract; no claim covers MMIO, DMA/NMI mutation
or arbitrary fault handlers. The newest intermediate-exception criterion
prevents speculative BSWAP-pair or Boolean fusions from entering this build.
Those remain audit candidates, not applied replacements.

Actual block tests and hidden emulator microbenchmarks are separate from
full Windows installation/device tests. Isolated timing gains are not whole
Windows speedups. See the bilingual R6 host reports for exact validation,
bytes, original instructions, rejected candidates and remaining limits.

ES: compilacion experimental de investigacion. Se conservan las reparaciones
R5, las versiones anteriores y las rutas nativas del 486 o superior. El 386
selecciona cambios durante la carga, sin selector nuevo en cada operacion.
El selector 1394BUS reutiliza relleno anterior sin agrandar el archivo.
No se integran fusiones BSWAP ni identidades booleanas sin prueba completa.
Las medidas por bloques no equivalen a mejoras de Windows completo.
Las pruebas de instalacion nueva y de dispositivos opcionales siguen
siendo comprobaciones diferentes. Consulta los informes EN y ES del host.
'''.replace('\n','\r\n').encode('ascii')
(O/'ISA386.TXT').write_bytes(notes);(O/'tests.json').write_text(json.dumps({'failures':[],'scope':'Only previously completed initializer/block equivalence tests; full installation/device validation is separate.'},indent=2))
s=(P/'r3/source/win9x-r3-isos.py').read_text().replace("O=R/'386-direct-kernel-lab/r3'","O=R/'386-direct-kernel-lab/r6/media'")
a=s.index("notes='''");z=s.index('for system,label,sub',a);s=s[:a]+"notes=(O/'ISA386.TXT').read_bytes()\n"+s[z:]
s=s.replace("source=R/(label+' - CPU family fallback v2.iso');dest=R/(label+' - 386 ISA R3.iso')","source=R/(label+' - 386 ISA R5.iso');dest=R/(label+' - 386 ISA R6 experimental.iso')\n assert not dest.exists(), 'Keep all previous media revisions'")
s=s.replace("replacements['/CPUID386.TXT']=O/'ISA386.TXT'","replacements['/CPUID386.TXT']=O/'ISA386.TXT'\n replacements['/ISA386.TXT']=O/'ISA386.TXT'")
s=s.replace(" c.add_file(str(O/'ISA386.TXT'),iso_path='/ISA386.TXT',joliet_path='/ISA386.TXT')",'')
exec(compile(s,'R6-experimental-ISO-builder','exec'),globals())
