from pathlib import Path
import json,hashlib,zipfile
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch'
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
media=json.loads((O/'ISO-build.json').read_text());pe=json.loads((O/'PE-build.json').read_text());ne=json.loads((O/'NE-build.json').read_text());vmm=json.loads((O/'VMM-build.json').read_text())
gt=json.loads((O/'guard-tests.json').read_text());nt=json.loads((O/'NE-guard-tests.json').read_text());native=json.loads((O/'native-tests.json').read_text());cabs=json.loads((O/'CAB-verification.json').read_text())
assert len(media)==3 and gt['guard_tests']==3136 and nt['NE16_guard_tests']==268 and native['native_execution_comparisons']==522
assert sum(r['folder_members_verified']for r in cabs)==1036
assert all(sha(Path(m['output']))==m['output_sha256']for m in media)
for row in pe+ne+vmm:assert sha(Path(row['output']))==row['output_sha256']
table_en='\n'.join('| '+r['system']+' | '+str(len([x for x in pe+ne if x['system']==r['system']])+(2 if r['system']=='me'else 0))+' | '+str(sum(len(x['sites'])for x in pe+ne+vmm if x['system']==r['system']))+' | '+str(r['modified_CABs'])+' | '+str(r['folder_members_verified'])+' |'for r in cabs)
files_en='\n'.join('- `'+Path(m['output']).name+'` — SHA-256 `'+m['output_sha256']+'`.'for m in media)
english='''# CPU-family dispatch for Windows 98 FE, 98 SE and Me

Revision: 28 November 2026. Experimental ISO images; no installed disk or original Drive image was modified.

The selector first tests whether EFLAGS.ID (bit 21) can change and restores the original flags. Only then may it execute CPUID. It checks that basic leaf 1 is available before reading the processor signature. Base family 5 or above executes copied original instructions; base family 4 or below uses the previous compatibility routine. A 486 with CPUID deliberately uses the fallback. When CPUID or leaf 1 is unavailable, selection conservatively uses the fallback. Extended family is relevant only for base family 15, already above the threshold. Registers, flags and the caller's live stack are restored before either path. The selector runs at patched entries inside Windows and the installer, so changing the emulated CPU does not require reinstalling to choose a route. There is selector overhead even on the native path; no performance claim is made.

Installers also test their existing legacy CPU flags before entering any 386-only instruction, preserving stock rejection of a 286. No 286 support is claimed. Real processor naming is retained without a fixed registry label, and owner/organization fields remain blank. The existing Me AC-bit correction remains a common detection correction; it is not an emulation of the patched atomic instructions.

| System | Changed binary files, including installer | Guard entries | Rebuilt CABs | Folder members verified |
| --- | ---: | ---: | ---: | ---: |
'''+table_en+'''

FE receives guarded installer and SYSDM paths. SE receives guarded versions of its nine runtime DLLs, installer and SYSDM. Me receives its ten historical runtime PE modules, VMM and NTKERN code, installer and SYSDM, with automatic processor detection retained. The earlier archived Me ISO contained only installer/detection changes; this revision additionally integrates all fourteen historical runtime repair stages. The media VMM32 contains only the matching distribution VMM; NTKERN is patched in its own distribution file. The entire driver set of an installed machine is not transplanted.

For PE modules the guarded code is appended to the last section. Section sizes/attributes, image size, checksum and base-relocation directory are updated. Native stolen instruction blocks retain relative branch destinations and relocated absolute operands. Existing imports and exports remain at their old RVAs. Kernel guards fit within existing VMM/NTKERN object pages; page counts and unrelated code/fixups are retained. In NE files the changed code segment is copied to an appended aligned extent, keeping its segment index, original offsets and relocation table, with updated segment file position, length and allocation. Both original and compatibility conditional branches are retained.

CAB members grew. Their sizes and folder offsets are updated; whole affected logical folder chains are recompressed as MSZIP. Cabinet continuations move to account for growth. Original names, folder indices and cabinet links remain, while compressed frame counts and file tables reflect the new bytes. Microsoft FDI extracted and compared every member of the affected logical folders: 1,036 member instances total, including unchanged files. ISO9660 and Joliet comparisons verify every baseline file against its original or exact intended replacement. Embedded startup images use blank editable identity fields and contain no product key. SE's optional FIX386 Java recovery kit is retained.

## Verification and limits

- 3,136 actual 32-bit guard executions across 98 PE/VxD entries, eight explicitly modeled CPU/CPUID profiles, two load bases and two flag states.
- 268 actual 16-bit guard executions across eight NE entries, including 286 stock rejection without reaching 386 instructions, no-CPUID 386/486, CPUID 486, Pentium, P6, extended family and unavailable leaf 1.
- 522 original-versus-guarded native PE execution comparisons at two bases, including registers, flags, target memory, caller stack and control-flow exit. These cover 87 PE entries. VMM/NTKERN have route/register/flag tests and distribution-object identity checks, not these additional PE execution comparisons.
- Historical fallback code was retained and its destinations preserved. The earlier semantic tests remain historical evidence; no fresh full execution comparison of every fallback body is claimed in this revision.
- **A full new Windows installation and 86Box boot on both a 386 and a family-5-or-later CPU have not yet been tested.** Old-CPU ID-bit and CPUID behavior is explicitly modeled in Unicorn; this is not a hardware run. Existing working Drive ISO images and installed VM disks are preserved.

## Outputs

'''+files_en+'''

The accompanying `.sha256.txt` files contain the hashes. Build scripts and JSON evidence are in this folder; source/verification ZIP intentionally excludes Microsoft binaries, ISO images, disk images, registry backups, product keys and memory captures.

Architecture reference: [Intel IA-32 basic architecture manual, CPUID and EFLAGS.ID](https://cdrdv2-public.intel.com/843827/253665-sdm-vol-1-dec-24.pdf). The local execution tests, rather than this reference, support the validation counts above.
'''
spanish='''# Selección por familia de CPU para Windows 98 FE, 98 SE y Me

Revisión: 28 de noviembre de 2026. ISO experimentales; no se modificó ningún disco instalado ni las imágenes originales de Drive.

El selector comprueba primero si puede cambiar EFLAGS.ID (bit 21) y restaura las banderas originales. Solo entonces puede ejecutar CPUID. Verifica que exista la hoja básica 1 antes de leer la firma. Una familia base 5 o superior ejecuta las instrucciones originales copiadas; una familia 4 o inferior usa la rutina de compatibilidad anterior. Un 486 con CPUID también usa deliberadamente el fallback. Si no hay CPUID o falta la hoja 1, se elige el fallback por prudencia. La familia extendida solo corresponde a familia base 15, que ya supera el umbral. Antes de entrar a cualquiera de las rutas se restauran registros, banderas y pila activa del llamador. El selector está en las entradas parcheadas de Windows y del instalador; cambiar la CPU emulada no requiere reinstalar para elegir la ruta. El selector añade trabajo incluso en la ruta nativa; no se promete el rendimiento del binario sin modificar.

Los instaladores comprueban sus banderas antiguas de CPU antes de alcanzar instrucciones exclusivas del 386, conservando el rechazo original del 286. No se ofrece soporte para 286. Se mantiene la identificación real, sin un nombre fijo en el registro, y los campos de propietario/organización siguen vacíos. La corrección AC de Me continúa como detección común; no emula las instrucciones atómicas parcheadas.

| Sistema | Binarios modificados, incluido instalador | Entradas con selector | CAB reconstruidos | Miembros de carpetas verificados |
| --- | ---: | ---: | ---: | ---: |
'''+table_en+'''

FE recibe selección en instalador y SYSDM. SE recibe las nueve DLL, instalador y SYSDM con selección. Me recibe sus diez módulos PE históricos, el código de VMM y NTKERN, instalador y SYSDM, conservando la detección automática. La ISO anterior de Me solo contenía cambios del instalador/detección; esta revisión también integra las catorce etapas históricas de ejecución. VMM32 de los medios contiene únicamente el VMM de distribución de la misma versión; NTKERN se modifica en su propio archivo de distribución. No se trasplanta el conjunto completo de controladores de un sistema instalado.

En PE se añaden los selectores al final de la última sección. Se actualizan tamaños, atributos, tamaño de imagen, checksum y directorio de reubicaciones. Las instrucciones originales copiadas conservan destinos de saltos y operandos absolutos reubicados. Importaciones y exportaciones conservan sus RVA. Los selectores de VMM/NTKERN caben en las páginas existentes; se conservan cantidades de páginas, código ajeno y fixups. En NE se copia el segmento modificado a una posición alineada al final, conservando índice, desplazamientos originales y tabla de reubicaciones; cambian posición de archivo, longitud y asignación. Se conservan las dos rutas de saltos condicionales.

Los miembros CAB crecieron. Se actualizan tamaños y desplazamientos dentro de carpetas; las cadenas completas afectadas se recomprimen como MSZIP. Las continuaciones entre CAB se desplazan según el crecimiento. Se conservan nombres, índices de carpetas y enlaces entre CAB; cambian recuentos de bloques y tablas para reflejar los datos nuevos. Microsoft FDI extrajo y comparó los 1.036 miembros de las carpetas afectadas, incluidos archivos sin cambios. La comparación ISO9660/Joliet verifica todos los archivos previos contra su original o reemplazo previsto. Los arranques incorporados tienen identidad vacía y editable y no contienen clave. Se mantiene el kit Java opcional FIX386 de SE.

## Verificación y límites

- 3.136 ejecuciones de selectores de 32 bits en 98 entradas PE/VxD, ocho perfiles CPU/CPUID modelados expresamente, dos bases de carga y dos estados de banderas.
- 268 ejecuciones de selectores de 16 bits en ocho entradas NE, incluido el rechazo original del 286 sin instrucciones del 386, 386/486 sin CPUID, 486 con CPUID, Pentium, P6, familia extendida y hoja 1 ausente.
- 522 comparaciones entre ejecución original y ruta nativa PE con selector, a dos bases: registros, banderas, memoria, pila activa y salida del flujo. Cubren 87 entradas PE. VMM/NTKERN tienen pruebas de ruta/registros/banderas e identidad con la distribución, pero no estas comparaciones PE adicionales.
- Se conservaron las rutinas y destinos del fallback. Los ensayos semánticos anteriores son evidencia histórica; no se afirma haber repetido una comparación completa de cada cuerpo de fallback en esta revisión.
- **Faltan una instalación nueva completa y arranques en 86Box tanto en 386 como en familia 5 o superior.** Se modelan explícitamente ID y CPUID en Unicorn; no es una prueba en hardware. Se conservan las ISO de Drive y los discos instalados que ya funcionaban.

## Archivos

'''+files_en+'''

Los `.sha256.txt` contienen los hashes. Esta carpeta contiene programas de construcción y evidencia JSON. El ZIP de fuentes/verificación excluye deliberadamente binarios Microsoft, ISO, discos, copias de registro, claves y capturas de memoria.

Referencia de arquitectura: [manual Intel IA-32, CPUID y EFLAGS.ID](https://cdrdv2-public.intel.com/843827/253665-sdm-vol-1-dec-24.pdf). Los recuentos de validación proceden de las pruebas locales.
'''
(O/'README-EN.md').write_text(english,encoding='utf-8');(O/'README-ES.md').write_text(spanish,encoding='utf-8')
scripts=sorted(O.glob('*.py'));sources=[{'path':p.name,'sha256':sha(p)}for p in scripts];(O/'source-sha256.json').write_text(json.dumps(sources,indent=2))
verification={'ISO_outputs':media,'CPUID_guard_executions':gt['guard_tests']+nt['NE16_guard_tests'],'native_PE_comparisons':native['native_execution_comparisons'],'FDI_folder_member_instances':1036,'guard_entries':106,'full_fresh_Setup_tested':False,'full_guest_boot_tested':False,'existing_VM_disks_modified':False,'original_Drive_ISOs_modified':False,'source_sha256':sources}
(O/'verification.json').write_text(json.dumps(verification,indent=2))
archive=R/'386-CPUID-family-dispatch-source-and-docs.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED)as z:
 for p in sorted(O.iterdir()):
  if p.is_file()and p.suffix in['.py','.json','.md']:z.write(p,arcname='386-cpuid-dispatch/'+p.name)
with zipfile.ZipFile(archive)as z:assert z.testzip()is None and not any(n.lower().endswith(('.iso','.img','.dll','.vxd','.cpl','.bin','.dat'))for n in z.namelist())
print(json.dumps({'ISOs':len(media),'dispatch_tests':3404,'native_comparisons':522,'FDI_members':1036,'documentation_zip':str(archive),'ZIP_bytes':archive.stat().st_size,'full_boot_tested':False},indent=2))
