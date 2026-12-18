from pathlib import Path
import json,hashlib,zipfile
R=Path(r'C:\Users\user\Downloads');O=R/'386-cpuid-dispatch-v2'
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
gt=json.loads((O/'guard-tests.json').read_text());nt=json.loads((O/'NE-guard-tests.json').read_text());native=json.loads((O/'native-tests.json').read_text());media=json.loads((O/'ISO-build.json').read_text());cabs=json.loads((O/'CAB-verification.json').read_text())
assert gt['guard_tests']==13720 and nt['guard_tests']==1816 and native['native_execution_comparisons']==1566
assert gt['no_CPUID_486_uses_native']and gt['CPUID_486_uses_native']and nt['word_aligned_486_no_CPUID_tests']==32
assert len(media)==3 and sum(r['folder_members_verified']for r in cabs)==1036
for r in media:assert sha(Path(r['output']))==r['output_sha256']
for name in['PE-build.json','NE-build.json','VMM-build.json']:
 for r in json.loads((O/name).read_text()):assert sha(Path(r['output']))==r['output_sha256']
# Legacy entry-point names are explicit aliases to the corrected suite,
# avoiding the obsolete v1 expectations for CPUID-less 486 processors.
for name in['test_guards.py','test_guards16.py']:(O/name).write_text('"""Compatibility entry point; run the revision-2 AC/ID suite."""\nfrom test_guards_v2 import *\n',encoding='utf-8')
pe=json.loads((O/'PE-build.json').read_text());ne=json.loads((O/'NE-build.json').read_text());vmm=json.loads((O/'VMM-build.json').read_text())
table='\n'.join('| '+r['system']+' | '+str(sum(len(x['sites'])for x in pe+ne+vmm if x['system']==r['system']))+' | '+str(r['modified_CABs'])+' | '+str(r['folder_members_verified'])+' |'for r in cabs)
files='\n'.join('- `'+Path(m['output']).name+'` — SHA-256 `'+m['output_sha256']+'`.'for m in media)
en='''# Revision 2: use the fallback only on a 386

28 November 2026. Applies to the FE, SE and Me patch sets. Revision 1 used
the fallback on a 486 too; revision 2 supersedes that CPU selection rule.

| Processor | Selected path |
| --- | --- |
| 386 without CPUID; AC cannot change | Historical 386 fallback |
| 486 without CPUID; AC can change | Original native instructions |
| 486 with CPUID, family 4 | Original native instructions |
| Family 5 and later | Original native instructions |

ID (EFLAGS bit 21) is tested and restored before CPUID. When leaf 1 is
available, family 4 or later selects the original instructions and a legacy
family below 4 selects the fallback. If CPUID or leaf 1 is unavailable, the
selector toggles AC (bit 18) and restores it. An immutable AC identifies the
386 path; a mutable AC identifies a 486-or-later instruction set. This does
not depend on a registry label. A reserved/invalid CPUID family below 4 is
handled conservatively as legacy; no support is claimed for invented or
contradictory processor signatures. The stock 286 rejection is retained.

The selector saves the original flags and general registers. Before probing
AC, it saves ESP, aligns the temporary stack down to a four-byte boundary,
and restores ESP afterward. This avoids misaligned dword stack accesses
while the probe temporarily enables AC on a normally word-aligned Win16
stack. Final registers, incoming AC/ID states, caller stack and tested flags
are restored before dispatch. Word-aligned (2 mod 4) stack tests start with
AC clear; tests starting with AC set use an aligned incoming stack.

The decision is made inside the binaries, not only during installation.
Switching the emulated CPU and rebooting does not require reinstalling to
select the other path. The native path uses original instructions relocated
behind the selector, which still adds overhead. The prior fallback bodies
remain unchanged. Real CPU-name detection and blank editable owner and
organization fields are retained. The existing Me real AC-detection fix is
common detection code, not an atomic-instruction fallback.

| System | Guard entries | Rebuilt CABs | Logical-folder members compared |
| --- | ---: | ---: | ---: |
'''+table+'''

FE includes installer and SYSDM selection. SE includes the nine runtime DLLs,
installer and SYSDM. Me includes the ten runtime PE modules, VMM, NTKERN,
installer and SYSDM, integrating all fourteen historical runtime stages.
The original media VMM and NTKERN code matches the diagnosed versions; only
their relevant code objects change, without unrelated installed drivers.
SE retains the optional FIX386 Java recovery kit and original Java CABs.

The same revision-1 packaging strategy is retained: PE code is appended to
the last section, with updated sizes, attributes, checksum and relocation
directory; native branches and absolute operands are relocated. NE code
segments are copied to aligned extents with segment indices and original
relocation tables preserved. Kernel guards fit existing object pages. CAB
member sizes, folder offsets, frame counts and continuations reflect growth.
Every affected logical-folder member is extracted through Microsoft FDI and
compared. Both ISO9660 and Joliet payloads are checked against the baseline
or their exact replacement; boot identity fields and absence of keys are
checked independently. Working installed disks and Drive originals are not
changed. The older v1 ISO files are retained separately.

## Verification

- 13,720 assembled 32-bit selector executions across 98 PE/VxD entries.
- 1,816 assembled 16-bit selector executions across eight NE entries, with
  32 cases specifically checking a word-aligned stack on a no-CPUID 486.
- Twelve CPU/feature profiles, both initial AC/ID values when mutable, two
  arithmetic-flag patterns and two code-load addresses. The old-CPU AC/ID
  write behavior and CPUID results are explicitly modeled in Unicorn.
- 1,566 original-versus-native PE execution comparisons across 87 entries,
  three native profiles (486 without CPUID, 486 with CPUID and Pentium),
  two load bases and three data values. Registers, flags, control-flow exit,
  target memory and live caller stack match. VMM/NTKERN have guard-route
  tests and distribution-object checks, not these PE comparisons.
- 1,036 logical-folder member instances compared through Microsoft FDI.

These are software execution and extraction checks. **A full installation
and real 86Box boots on a 386, a CPUID-less 486 and later CPUs remain
untested for this revision.** No new test of every historical fallback body
is claimed. Keep the known working images until guest validation succeeds.

## Output ISO files

'''+files+'''

The `.sha256.txt` files accompany the images. `test_guards_v2.py` is the
corrected guard suite; `test_native.py` compares native execution. Build
scripts and JSON evidence are included in the source/documentation ZIP;
Microsoft binaries, ISO/disk images, registry backups, keys and RAM captures
are excluded from that ZIP.

Architecture reference: [Intel AP-485, processor identification and CPUID](https://kib.kiev.ua/x86docs/Intel/AppNote485/241618-026.pdf),
including the AC-bit 386/486 distinction. Verification counts above come
from the local executable tests, not from the reference.
'''
es='''# Revisión 2: fallback únicamente para el 386

28 de noviembre de 2026. Aplicado a FE, SE y Me. La revisión 1 también
activaba fallback en un 486; la revisión 2 sustituye esa regla de selección.

| Procesador | Ruta elegida |
| --- | --- |
| 386 sin CPUID; AC no cambia | Fallback histórico del 386 |
| 486 sin CPUID; AC puede cambiar | Instrucciones originales nativas |
| 486 con CPUID, familia 4 | Instrucciones originales nativas |
| Familia 5 y posteriores | Instrucciones originales nativas |

Se comprueba y restaura ID (bit 21 de EFLAGS) antes de ejecutar CPUID. Si
existe la hoja 1, familia 4 o superior usa las instrucciones originales y
una familia antigua inferior a 4 usa el fallback. Si no hay CPUID o falta
la hoja 1, se intenta cambiar AC (bit 18) y después se restaura. AC inmutable
selecciona la ruta del 386; AC modificable identifica un juego de
instrucciones de 486 o posterior. No se usa una etiqueta del registro. Una
familia CPUID reservada/inválida inferior a 4 se trata prudentemente como
antigua; no se garantiza soporte para firmas inventadas o contradictorias.
Se mantiene el rechazo original del 286.

El selector guarda banderas y registros. Antes de probar AC, guarda ESP,
alinea la pila temporal a cuatro bytes y después restaura ESP. Así evita
accesos de pila dword desalineados mientras activa AC temporalmente en una
pila Win16 normalmente alineada a palabra. Se restauran registros, estados
AC/ID iniciales, pila activa y las banderas comprobadas antes de elegir la
ruta. Los casos de pila 2 módulo 4 parten de AC desactivado; con AC inicial
activado se usa una pila de entrada alineada.

La selección está dentro de los binarios, no solo en el instalador. Cambiar
la CPU emulada y reiniciar no exige reinstalar para elegir la otra ruta.
La ruta nativa ejecuta instrucciones originales reubicadas detrás del
selector, que añade trabajo. No cambian los cuerpos del fallback anterior.
Se conservan la identificación real y los campos editables de propietario
y organización vacíos. La detección real AC de Me sigue siendo común; no
es un fallback de las instrucciones atómicas.

| Sistema | Entradas con selector | CAB reconstruidos | Miembros de carpetas comparados |
| --- | ---: | ---: | ---: |
'''+table+'''

FE incluye selección en instalador y SYSDM. SE incluye nueve DLL, instalador
y SYSDM. Me incluye los diez módulos PE, VMM, NTKERN, instalador y SYSDM,
con las catorce etapas históricas de ejecución. VMM y NTKERN de los medios
coinciden con las versiones diagnosticadas; solo cambian los objetos de
código pertinentes, sin controladores ajenos de un equipo instalado. SE
conserva el kit Java opcional FIX386 y los CAB Java originales.

Se conserva la estrategia de empaquetado de v1: código PE al final de la
última sección, actualizando tamaños, atributos, checksum y reubicaciones;
se reubican saltos y operandos absolutos nativos. Los segmentos NE se copian
a posiciones alineadas, conservando índices y tablas de reubicación. Los
selectores de núcleo caben en sus páginas. Los tamaños, desplazamientos,
bloques y continuaciones CAB reflejan el crecimiento. Microsoft FDI extrae
y compara todos los miembros de las carpetas afectadas. ISO9660/Joliet se
comparan contra su base o reemplazo exacto; se comprueban los campos de
arranque vacíos y la ausencia de claves. No se modifican discos instalados
ni originales de Drive. Las ISO v1 anteriores quedan conservadas aparte.

## Verificación

- 13.720 ejecuciones de selectores ensamblados de 32 bits en 98 entradas.
- 1.816 ejecuciones de selectores de 16 bits en ocho entradas, incluidos
  32 casos de pila alineada a palabra en un 486 sin CPUID.
- Doce perfiles CPU/características, estados AC/ID iniciales cuando son
  modificables, dos patrones de banderas aritméticas y dos bases de carga.
  Se modelan expresamente la escritura de AC/ID y CPUID en Unicorn.
- 1.566 comparaciones entre ejecución PE original y ruta nativa en 87
  entradas: 486 sin CPUID, 486 con CPUID y Pentium, dos bases y tres valores.
  Coinciden registros, banderas, salida del flujo, memoria y pila activa.
  VMM/NTKERN tienen pruebas de ruta e identidad con la distribución, pero
  no estas comparaciones PE adicionales.
- 1.036 miembros de carpetas comparados mediante Microsoft FDI.

Son verificaciones de ejecución de software y extracción. **Faltan una
instalación completa y arranques reales en 86Box con 386, 486 sin CPUID y
CPU posteriores para esta revisión.** No se afirma haber repetido todos
los ensayos históricos de los cuerpos del fallback. Conviene conservar
las imágenes que ya funcionaban hasta completar esa validación.

## ISO resultantes

'''+files+'''

Los `.sha256.txt` acompañan las imágenes. La prueba actualizada es
`test_guards_v2.py`; `test_native.py` compara la ejecución nativa. El ZIP
contiene programas y evidencia JSON, excluyendo binarios Microsoft, ISO,
discos, copias de registro, claves y capturas de RAM.

Referencia de arquitectura: [Intel AP-485, identificación y CPUID](https://kib.kiev.ua/x86docs/Intel/AppNote485/241618-026.pdf),
incluida la distinción 386/486 mediante AC. Los recuentos proceden de las
pruebas ejecutables locales.
'''
(O/'README-EN.md').write_text(en,encoding='utf-8');(O/'README-ES.md').write_text(es,encoding='utf-8')
sources=[{'file':p.name,'sha256':sha(p)}for p in sorted(O.glob('*.py'))]
(O/'source-sha256.json').write_text(json.dumps(sources,indent=2))
verification={'revision':2,'policy':'386 fallback; 486+ native with or without CPUID, using AC when needed','selector_executions':gt['guard_tests']+nt['guard_tests'],'native_PE_comparisons':native['native_execution_comparisons'],'FDI_folder_members':1036,'guard_entries':106,'ISO_outputs':media,'full_Windows_installation_tested':False,'real_86Box_boots_tested':False,'installed_disks_modified':False,'Drive_originals_modified':False,'source_files':sources}
(O/'verification.json').write_text(json.dumps(verification,indent=2))
archive=R/'Windows-9x-386-only-fallback-v2-source-and-docs.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED)as z:
 for p in sorted(O.iterdir()):
  if p.is_file()and p.suffix in['.py','.json','.md']:z.write(p,arcname=O.name+'/'+p.name)
with zipfile.ZipFile(archive)as z:assert z.testzip()is None and not any(n.lower().endswith(('.iso','.img','.dll','.vxd','.cpl','.bin','.dat'))for n in z.namelist())
print(json.dumps({'revision':2,'ISO_files':len(media),'selector_executions':15536,'native_comparisons':1566,'FDI_members':1036,'documentation_zip':str(archive),'ZIP_bytes':archive.stat().st_size,'real_boot_tested':False},indent=2))
