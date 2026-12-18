"""Bilingual current-state guides backed by the preserved historical manifests."""
from pathlib import Path
import json
R=Path(__file__).resolve().parent
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def main():
 current=load(R/'retained-media.json')['systems'];capture=load(R/'ISO-capture-verification.json');build=load(R/'documentation-build.json');ledger=load(R/'instruction-offset-ledger.json')['records'];glu=load(R/'history/386-direct-kernel-lab/r6/replacement-ledger.json');vga=load(R/'history/386-direct-kernel-lab/r5/vga-review/build.json');r4=load(R/'history/386-direct-kernel-lab/r4/build.json');acpi=load(R/'history/386-direct-kernel-lab/r6/second-pass/acpi-caves-v2/build.json');labels={'98fe':'Windows 98 FE','98se':'Windows 98 SE','me':'Windows Me'}
 common_en='''## CPU selection and compatibility semantics

The compatibility path is intended for a 386. EFLAGS.ID is probed and restored before CPUID. A usable leaf 1 with family 4 or greater selects native instructions; without CPUID or a usable signature, EFLAGS.AC distinguishes the 386 from a no-CPUID 486. A no-CPUID 486 takes the native path. The temporary AC probe uses an aligned stack and restores the original ESP, registers and flags. An ordinary CPU-name registry label is not the selector.

Original BSWAP, XADD and CMPXCHG instructions remain available on the 486-and-later compatibility routes. This does not mean every byte of every 486 path is stock: the separately proved portable VGA arithmetic edits apply without a CPU selector. R6 moves selected hot choices to module initialization; it does not remove every older per-operation guard throughout Windows.

BSWAP on a 386 is implemented with native byte swaps and rotates, preserving required flags, commonly PUSHFD / XCHG low-byte,high-byte / ROL register,16 / XCHG low-byte,high-byte / POPFD. A trampoline is used where the original two-byte slot cannot contain the sequence. BSWAP grouping is not approved merely because final registers match: intermediate memory-fault contexts can expose the difference.

XADD is replaced by a single LOCK ADD only when the returned old register value is proved unused. An explicit zero displacement can fill the original encoding length: F0 0F C1 01 33 C0 becomes F0 01 41 00 33 C0 at the selected WBEM return path. Other XADD cases reconstruct the old/new result and flags. In kernel protected sequences, PUSHFD/CLI and restoration retain incoming IF, including IF=0; there is no unconditional STI. User-mode components do not receive CLI.

CMPXCHG is conditional. Fixed-exchange retry loops can use XCHG only when the entire loop, old-value return, success flags and concurrency conditions permit it. Arithmetic/bit loops may use LOCK INC/DEC/ADD/SUB/AND/OR after whole-loop analysis. KERNEL32 InterlockedExchange already uses XCHG and is retained. InterlockedCompareExchange is not globally changed into unconditional Exchange. CMPXCHG8B keeps its full 64-bit semantics; INVLPG receives no new R6–R9 optimization allocation.

Protected kernel shortcuts have a uniprocessor, ordinary-RAM contract. NMI, DMA, MMIO, SMP and arbitrary page-fault handlers are not certified by these tests. IF=0 shortcuts in RT are not assumed safe with IF=1: that route retains the original loads/branches and protects each conditional atomic update separately. These constraints remain part of the patch, including the maximum-performance research line.

## Historical phases and scoped counts

The installation work first bypassed the installer CPU gate, then repaired incompatible runtime instructions and registration failures. SYSDM later gained real detection instead of a temporary registry label. Me's AC detection was corrected rather than returning a fabricated 486 result. SE required nine runtime DLLs, MSXML/MSJAVA repairs and Java package recovery after SYSMD/CAB-copy and registration failures. The historical reports preserve the original messages, modified instruction bytes, helpers and recorded attempts.

The historical Me inventory counts 72 incompatible instruction instances: 41 CMPXCHG, 16 XADD and 15 BSWAP, including a preventive MSJAVA site. It separately counts entry-region instructions, installer changes and helpers. Two fresh Me installation lineages and fourteen runtime stages were recorded; there is no invented total of every manual restart. These are historical counts, not the current total after later driver expansion.

CPUID selector v2 superseded the first selector, which also sent a 486 to the fallback. R2 expanded BSWAP and safe exchange/add handling. R3 integrated 55 updated binaries across the systems, serving 1,570 original BSWAP instances including prior conversions. R4 added thirteen kernel caller-loop alternatives across five binaries: four LOCK OR, six LOCK SUB, two LOCK ADD and one LOCK AND. These are thirteen loops, not thirteen deleted generic CMPXCHG opcodes.

R5 added 63 same-size runtime VGA.DRV SHL register,1 → ADD register,register changes per system, 189 overall, and four Me RT.SYS CAS paths. The VGA proof requires every decoded successor to overwrite AF before an observer; an arbitrary SHL→ADD edit does not satisfy that requirement. All defined CF/OF/SF/ZF/PF match and operand memory/port accesses are unchanged. Installer MINI variants remain unchanged. The Intel reference saving is one execution clock per executed replacement; no global graphics speedup is established.

R6 through R6e added three load-time GLU x5→LEA edits per system, eighteen 1394BUS dispatch bypasses per system, an ACPI caller-body reintegration per system and an exact-length WBEM LOCK ADD reintegration per system. Across all three there are six helper reintegrations and 54 dispatch bypasses, avoiding 72 hot transfer edges. This is not 72 physically deleted trampoline bodies. BSWAP/ACPI initialization reuses 1,524 producer-owned bytes without growing those six modules. Compact import metadata reclaims 24,576 file bytes relative to earlier R6 DLL prototypes, not relative to stock.

R6e withdraws two proposed GLU x3 edits per system because flags may be visible before a memory fault; it retains only the three x5 sites. R6b was found to contain stale R6 CAB payloads and was superseded. These earlier images remain identifiable recovery snapshots, not recommended releases.

R7 audited exception/debug equivalence. R8 investigated LEA, MOV/MOVZX, 0x66/0x67 and code-vs-jump-table evidence. R9 introduced the separate maximum-performance criterion, full/partial-register bit-vector modelling, bounded synthesis, normalized proof caching and per-CPU PIT tests. Old TF/#DB traces may differ in R9, but functional, atomic, memory and exception constraints remain. No new R7/R8/R9 Windows binary optimization was integrated into the active R6e ISOs.

R9's bounded priority pass reviewed 13 module hashes and obtained 124 unique local UNSAT alternatives. Its 229 timing rows include isolated controls; they are not Windows performance measurements. The DIBENG USE16 mask-order candidate reduces 17→16 bytes and saves about 2.011 interpreter cycles per call on the Am386 fixture, with ties on DX2/DX4/Am5x86. It is still pending all-entry, relocation, fetch/handler and installed-system validation, and is not in the ISO.

## Architectural and media checks

Addresses must be interpreted with their recorded coordinate: PE RVA is not automatically a file offset; NE segment:offset is not a flat RVA; LE/VxD object/page offsets depend on loader metadata. Apply a patch only to its recorded SHA-256 and expected original bytes. Preserve relocations, all direct/indirect/shared entries, full and partial registers, needed flags, stack ABI, segments and exception state. The central ledger deliberately retains overlapping phase records instead of presenting their sum as a number of changed instructions.

CAB work preserves whole logical-folder chains, filenames, ownership, continuation relationships, frame cuts and adjusted offsets. Earlier complete main-media FDI extraction covers 71 MSCF cabinets/6,491 member instances in FE, 77/6,980 in SE and 24/6,670 in Me, composed with subsequent changed-folder checks. Me CATALOG.CAB is a byte-preserved non-MSCF passthrough. ISO9660/Joliet files and the interactive El Torito boot image were checked. The latest media do not hardcode an owner, organization or product key. A host extraction or a byte-exact regeneration is not a new Setup or driver-workload test.

Historical user-completed installations are distinct from later generated media. FE/Me strict-GLU clones booted and load-tested the three selected GLU sites. A complete fresh R6e installation, all-device workloads, prolonged stability and a reproducible whole-Windows speedup remain unestablished. No missing SE disk is replaced with a synthetic claim of an installed system.
'''
 common_es='''## Selección de CPU y semántica de compatibilidad

El fallback está destinado al 386. Se prueba y restaura EFLAGS.ID antes de ejecutar CPUID. La hoja 1 utilizable con familia 4 o superior selecciona las instrucciones nativas; sin CPUID o sin una firma utilizable, EFLAGS.AC distingue el 386 del 486. Un 486 sin CPUID utiliza la ruta nativa. La prueba temporal de AC alinea la pila y restaura ESP, registros y flags. Una etiqueta del registro con el nombre de CPU no decide la ruta.

Las instrucciones originales BSWAP, XADD y CMPXCHG siguen disponibles en las rutas compatibles del 486 y superiores. Esto no significa que todos los bytes de esas CPU sean originales: las sustituciones aritméticas portables de VGA se aplican sin selector. R6 lleva algunas decisiones frecuentes a la inicialización del módulo; no elimina todos los selectores por operación del sistema.

El fallback de BSWAP utiliza intercambios de bytes y rotaciones nativas del 386, conservando los flags necesarios; por ejemplo PUSHFD / XCHG byte bajo,byte alto / ROL registro,16 / XCHG byte bajo,byte alto / POPFD. Se usa un trampolín cuando los dos bytes originales no permiten alojar la secuencia. La igualdad final de registros no basta para fusionar BSWAP: un fallo intermedio de memoria puede revelar otro estado.

XADD solo se convierte en un LOCK ADD individual cuando se demuestra que no se utiliza el valor anterior devuelto. Un desplazamiento cero explícito permite ocupar el tamaño original: F0 0F C1 01 33 C0 pasa a F0 01 41 00 33 C0 en el retorno seleccionado de WBEM. Los demás casos reconstruyen el resultado antiguo/nuevo y los flags. En kernel, PUSHFD/CLI y su restauración conservan IF de entrada, también IF=0; no se utiliza STI incondicional. No se introduce CLI en modo usuario.

CMPXCHG es condicional. Un bucle de intercambio fijo solo admite XCHG cuando lo permiten el algoritmo completo, el valor devuelto, los flags de éxito y la concurrencia. Algunos bucles admiten LOCK INC/DEC/ADD/SUB/AND/OR después de analizarlos completos. KERNEL32 InterlockedExchange ya usa XCHG y se conserva. No se convierte la API general InterlockedCompareExchange en un intercambio incondicional. CMPXCHG8B conserva la semántica completa de 64 bits; INVLPG no recibe una nueva asignación de optimización R6–R9.

Los atajos protegidos del kernel tienen un contrato de un procesador y RAM ordinaria. Las pruebas no certifican NMI, DMA, MMIO, SMP ni manejadores arbitrarios de fallos de página. Los atajos RT con IF=0 no se suponen válidos con IF=1: esa ruta conserva las cargas y condiciones originales y protege cada actualización condicional. Estas condiciones también se mantienen en la investigación de máximo rendimiento.

## Etapas y recuentos con su alcance

Primero se modificó la comprobación del instalador y después las instrucciones incompatibles y los fallos de registro de componentes. SYSDM recibió detección real, sustituyendo una etiqueta temporal del registro. Se corrigió la comprobación AC de Me para no fabricar un resultado 486. SE necesitó nueve DLL, reparaciones MSXML/MSJAVA y recuperación de paquetes Java tras fallos de copia SYSDM/CAB y de registro. Los informes históricos conservan los avisos, bytes, auxiliares e intentos registrados.

El inventario histórico de Me cuenta 72 instancias incompatibles: 41 CMPXCHG, 16 XADD y 15 BSWAP, incluida una preventiva de MSJAVA. Distingue las instrucciones originales de entrada, el instalador y el código auxiliar. Se registraron dos líneas de instalación nueva de Me y catorce etapas del sistema; no se inventa un total de reinicios manuales. Son recuentos históricos, no el total actual después de ampliar los controladores.

El selector CPUID v2 reemplazó al primero, que también enviaba al 486 al fallback. R2 amplió BSWAP y los casos de intercambio/suma seguros. R3 integró 55 binarios actualizados entre los tres sistemas y atendió 1.570 BSWAP originales, incluidas conversiones previas. R4 añadió trece alternativas de bucles del kernel en cinco binarios: cuatro LOCK OR, seis LOCK SUB, dos LOCK ADD y un LOCK AND. Son trece bucles; no trece opcodes CMPXCHG genéricos eliminados.

R5 añadió 63 sustituciones del mismo tamaño SHL registro,1 → ADD registro,registro en VGA.DRV por sistema, 189 en total, y cuatro caminos CAS en RT.SYS de Me. La prueba de VGA exige que todos los sucesores decodificados sobrescriban AF antes de observarlo; una sustitución arbitraria no cumple esa condición. Coinciden los flags definidos CF/OF/SF/ZF/PF y se conservan los accesos a memoria y puertos. Las variantes MINI del instalador no cambian. La referencia Intel ahorra un ciclo de ejecución por sustitución ejecutada; no demuestra un porcentaje de mejora gráfica global.

R6–R6e añadieron tres sitios GLU x5→LEA por sistema durante la carga, dieciocho desvíos de selector evitados en 1394BUS por sistema, una reintegración del cuerpo de ACPI por sistema y una reintegración WBEM mediante LOCK ADD del tamaño exacto por sistema. Entre los tres son seis reintegraciones y 54 selectores evitados: 72 aristas frecuentes menos. No son 72 cuerpos de trampolín borrados. La inicialización BSWAP/ACPI reutiliza 1.524 bytes del espacio reservado por su productor sin aumentar esos seis módulos. La compactación de imports recupera 24.576 bytes frente a prototipos R6 anteriores, no frente a los originales de Microsoft.

R6e retira dos propuestas GLU x3 por sistema porque sus flags podían observarse antes de un fallo de memoria; conserva solo los tres sitios x5. Se detectó que R6b contenía CAB de R6 sin actualizar y se sustituyó esa revisión. Sus imágenes anteriores son instantáneas de investigación identificables, no versiones recomendadas.

R7 auditó excepciones y depuración. R8 estudió LEA, MOV/MOVZX, 0x66/0x67 y cómo distinguir código de tablas de saltos. R9 añadió una línea independiente de máximo rendimiento, modelado de registros completos/parciales, síntesis acotada, caché normalizada de pruebas y mediciones PIT por CPU. R9 permite cambiar la traza TF/#DB original, pero mantiene las condiciones funcionales, atómicas, de memoria y de excepciones. Ninguna optimización nueva R7/R8/R9 se integró en las ISO R6e activas.

La pasada prioritaria acotada R9 revisó 13 hashes de módulos y obtuvo 124 alternativas únicas con prueba local UNSAT. Sus 229 filas de medición incluyen controles aislados, no rendimiento de Windows. El candidato USE16 de DIBENG reduce 17→16 bytes y ahorra unos 2,011 ciclos del intérprete por llamada en el Am386, con empate en DX2/DX4/Am5x86. Aún requiere entradas completas, reubicaciones, recuperación de lectura de instrucciones y validación dentro del sistema; no está aplicado a la ISO.

## Comprobaciones de arquitectura y medios

Cada dirección conserva su sistema de coordenadas: un RVA PE no es automáticamente un offset de archivo; segmento:offset NE no es un RVA plano; los offsets de objetos/páginas LE/VxD dependen del cargador. Solo se aplica un parche al SHA-256 y los bytes de entrada registrados. Se conservan reubicaciones, entradas directas/indirectas/compartidas, registros completos y parciales, flags necesarios, pila, segmentos y recuperación de excepciones. El catálogo central mantiene registros solapados de distintas etapas; sumarlos no da el número de instrucciones originales modificadas.

La reconstrucción CAB conserva las cadenas completas de carpeta lógica, nombres, pertenencia, continuaciones, cortes de trama y offsets ajustados. La extracción completa anterior con FDI cubre 71 CAB MSCF/6.491 instancias de miembros en FE, 77/6.980 en SE y 24/6.670 en Me, compuesta con las comprobaciones posteriores de carpetas cambiadas. CATALOG.CAB de Me se conserva byte a byte y no es MSCF. Se comprobaron ISO9660/Joliet y el arranque El Torito interactivo. Los medios actuales no fijan nombre, organización ni clave de producto. Extraer correctamente o regenerar bytes no equivale a repetir Setup o probar todos los controladores.

Las instalaciones completadas históricamente por el usuario se distinguen de los medios posteriores. Los clones estrictos FE/Me arrancaron y comprobaron la carga de los tres sitios GLU seleccionados. No se certifican una instalación R6e nueva completa, todos los dispositivos, estabilidad prolongada ni una mejora reproducible de todo Windows. La ausencia del disco SE no se sustituye por afirmar que existe una instalación.
'''
 for media in current:
  system=media['system'];label=labels[system];folder=R/system;site_rows=[x for x in ledger if system in x['system'].split('|')];release=next(x for x in capture['releases']if x['system']==system and 'r6e-experimental'in x['id']);kept=Path(media['ISO']).name;disk_en=f"`{media['disk']}` ({media['disk_bytes']} bytes), SHA-256 `{media['disk_sha256']}`."if media['disk']else'No installed SE HDD image exists in the inspected local project folders. The ISO is retained; no empty disk is labelled as an installed system.';disk_es=f"`{media['disk']}` ({media['disk_bytes']} bytes), SHA-256 `{media['disk_sha256']}`."if media['disk']else'No existe un disco duro instalado de SE en las carpetas locales inspeccionadas. Se conserva la ISO; no se presenta un disco vacío como sistema instalado.'
  specific={'98fe':('The initial FE installer gate and automatic SYSDM edits are separate from later compatibility coverage. The original temporary registry workaround is historical, not the intended current detection mechanism.','La comprobación inicial de Setup y SYSDM automático son cambios distintos de la ampliación posterior. El valor temporal del registro es histórico; la detección actual debe provenir del código.'),'98se':('SE inherited the complete runtime repair set, including nine DLLs, rather than an installer-only bypass. Java recovery material and interactive identity are retained. The user previously completed an SE installation, but its current HDD image could not be located and is not certified by a later ISO build.','SE conserva el conjunto de reparación de nueve DLL y no solo la comprobación del instalador. Mantiene la recuperación Java y la identidad interactiva. El usuario completó una instalación anterior, pero su imagen de disco actual no apareció y una reconstrucción posterior de ISO no la certifica.'),'me':('Me required the staged VMM/NTKERN and user-mode runtime repairs, real AC detection and automatic SYSDM naming. MSINFO32 failures were investigated as runtime/component faults, not evidence that a registry label could fix unsupported instructions. The latest retained HDD is a GLU validation clone and may contain diagnostic instrumentation.','Me necesitó las reparaciones por etapas de VMM/NTKERN y componentes de usuario, comprobación AC real y nombre automático en SYSDM. Los fallos de MSINFO32 se investigaron como errores de componentes/instrucciones, no como problemas resueltos cambiando una etiqueta del registro. El HDD conservado es un clon de validación GLU y puede contener instrumentación diagnóstica.')}[system]
  def table_header(es=False):return '| Module | Coordinate | Original | Replacement |\n|---|---|---|---|\n'
  table=table_header()
  for row in glu:
   if row['system']!=system:continue
   for site in row.get('sites',[]):
    where='; '.join(k+'='+hex(v)for k,v in site.items()if k in['rva','file_offset','entry_rva']and isinstance(v,int));old=site.get('instruction',site.get('old_entry_hex',site.get('original_native_bytes',site.get('original_span',site.get('bytes','see ledger')))));new=site.get('replacement_instruction',site.get('replacement',site.get('replacement_entry_hex',site.get('body','see ledger'))))
    if row['module']=='ACPI.SYS':a=next(x for x in acpi if x['system']==system);old=site['original_loop'];new=a['inlined_payload_hex']
    table+=f"| {row['module']} | {where} | `{old}` | `{new}` |\n"
  vga_row=next(x for x in vga if x['system']==system);vga_count=len(vga_row['sites'])
  restore=f'''```powershell
$recoveryScript = '{R / 'recover_iso.py'}'
python $recoveryScript list --system {system}
python $recoveryScript restore --release {release['id']} --output '{R / 'regenerated' / (system+'-R6e-restored.iso')}'
Get-FileHash -LiteralPath '{R / 'regenerated' / (system+'-R6e-restored.iso')}' -Algorithm SHA256
```
'''
  en=f'''# {label} complete patch history and ISO recovery

The retained installation image is **R6e experimental**. This guide consolidates the instruction history, offsets, CPU routes, known limits and recovery procedure through R9 on 3 December 2026. Historical reports keep their original dated claims; the current retention state is governed by the cleanup report in this recovery folder.

## Retained media

ISO: `{kept}`, {media['ISO_bytes']} bytes. SHA-256: `{media['ISO_sha256']}`.

Latest existing installed test HDD: {disk_en}

{specific[0]}

The ISO is not the HDD. Recovering installation media does not recover deleted old guest data or saved VM states. Retained FE/Me disks predate a complete fresh R6e install and must not be described as such.

{common_en}

## Exact instruction and offset records

This system has {len(site_rows)} indexed phase/proof/context records, including overlapping versions. `instructions-offsets.json` retains full original/new encodings, input/output hashes, helpers, selectors and the exact source JSON path. `OFFSETS.md` provides the readable index. `../instruction-offset-ledger.json` also retains common or unresolved-system records. None of these record totals is an additive global instruction count.

The runtime VGA producer records exactly {vga_count} accepted sites here, with NE segment offsets, physical file offsets and AF-overwrite witnesses in the preserved `r5/vga-review/build.json`. The R6e module ledger records the following current-load edits and bodies; full initializer and metadata bytes remain in its JSON evidence.

{table}

## Byte exact regeneration and rollback

The local recovery store contains **31 deduplicated ISO snapshots** across the three systems, including R3–R6e, earlier automatic-detection media and CPU-selector v2. Payloads occupy approximately {capture['payload_bytes']/2**30:.3f} GiB, plus approximately {capture['layout_bytes']/2**20:.1f} MiB of compressed layout data. The store is shared; keep the complete `iso-recovery` directory with this script.

The manifest preserves every file extent and every remaining raw byte, including directories, Joliet, boot catalogue/image and padding. Restoration uses Python standard-library code, the manifest, content blobs and compressed layout. It does **not** read the removed source ISO, rely on a temporary old builder, or change binary patch decisions. No old ISO or test HDD is hidden under another image filename.

{restore}

Use a new output path; the tool refuses to overwrite an existing file. The expected SHA-256 is the retained ISO hash above. A fresh disk-write reconstruction was verified for each current system, in addition to virtual byte-exact reconstruction of all 31 snapshots. After deleting the old source ISOs, R5 was also written again and hash-verified for all three systems; those validation copies were then removed. All 31 archived releases were reverified after cleanup. See `../ISO-actual-regeneration-tests.json`, `../ISO-capture-verification.json` and `../post-cleanup-verification.json`.

To investigate a regression, list this system's release IDs, select a suitable earlier snapshot such as R5 or selector v2, and restore it into a different test filename. Keep the active R6e ISO until its replacement has the expected hash and the relevant install/boot/component checks pass. Do not choose superseded R6b or withdrawn five-site GLU prototypes merely because their name is newer than another baseline.

Snapshot restoration reproduces an existing revision. Developing a new patch revision is a different process: start from the exact original hashes, use the matching source/manifests for binary edits, preserve CPU routes and relocations, rebuild complete CAB folder chains, compare every changed-folder member with FDI, preserve both ISO namespaces and interactive boot identity, then validate the actual extracted final binaries and run guest tests. The archived source chain documents these producers, but old absolute-path scripts may expect deleted ISO names or historical temporary scripts; do not blindly run the old final builder after this cleanup. The tested recovery command above is the direct replacement for regenerating an existing release.

## Evidence and deletion scope

`../source-evidence.json` hashes the original audit inputs and their retained copies. `../history` preserves historical English/Spanish reports and JSON inventories; `../source-history` preserves producer/test scripts. Text copies record any product-key redaction; original sources are left in place. Exact applied counts and recorded attempt measures retain their original definitions and are not summed across reruns.

The cleanup removes older project ISO files, older installed-test HDDs and reproducible generated microbenchmark floppies. It retains this system's latest existing HDD, the R6e ISO, boot/source inputs required by legacy reproduction, original/extracted sources, patch binaries, CABs, scripts, manifests, test logs and the deduplicated recovery store. Other operating-system projects and Google Drive files are outside this local cleanup. See `../cleanup-plan.json` and `../cleanup-report.json` for exact paths and measured byte totals.
'''
  es=f'''# {label} historial completo del parche y recuperación de ISO

La imagen de instalación conservada es **R6e experimental**. Esta guía reúne instrucciones, offsets, rutas de CPU, límites y recuperación hasta R9, al 3 de diciembre de 2026. Los informes históricos conservan sus afirmaciones y fechas originales; la retención actual se define en el informe de limpieza de esta carpeta.

## Medios conservados

ISO: `{kept}`, {media['ISO_bytes']} bytes. SHA-256: `{media['ISO_sha256']}`.

Último HDD de pruebas instalado disponible: {disk_es}

{specific[1]}

La ISO no es el HDD. Regenerar el medio de instalación no recupera datos ni estados guardados de los discos antiguos borrados. Los discos FE/Me conservados no representan una instalación R6e nueva completa.

{common_es}

## Instrucciones y offsets exactos

Este sistema tiene {len(site_rows)} registros indexados de etapas/pruebas/contextos, con versiones solapadas. `instructions-offsets.json` conserva bytes anteriores/nuevos completos, hashes de entrada/salida, auxiliares, selectores y la ruta JSON de cada fuente. `OFFSETS.md` proporciona el índice legible. `../instruction-offset-ledger.json` conserva además registros comunes o sin sistema resuelto. Estos totales no equivalen a un número global sumable de instrucciones cambiadas.

El productor VGA registra exactamente {vga_count} sitios aceptados aquí, con segmento NE, offset de archivo y testigos de sobrescritura de AF en `r5/vga-review/build.json` preservado. El manifiesto de módulos R6e registra los siguientes cambios durante la carga; los bytes de inicializadores y metadatos completos están en su evidencia JSON.

{table}

## Regeneración exacta y vuelta a una revisión anterior

La recuperación local contiene **31 instantáneas deduplicadas de ISO** entre los tres sistemas: R3–R6e, medios anteriores de detección automática y selector v2. Los datos compartidos ocupan aproximadamente {capture['payload_bytes']/2**30:.3f} GiB, más unos {capture['layout_bytes']/2**20:.1f} MiB de disposición comprimida. Conserva la carpeta completa `iso-recovery` junto con el script; el almacén es compartido.

El manifiesto registra cada extensión de archivo y todos los demás bytes, incluidos directorios, Joliet, catálogo/imagen de arranque y relleno. La restauración utiliza la biblioteca estándar de Python, manifiestos, blobs y disposición comprimida. **No lee la ISO de origen borrada**, no depende de un constructor temporal antiguo y no cambia las decisiones del parche. No se ocultan ISO o HDD viejos completos bajo otro nombre de imagen.

{restore}

Usa una ruta de salida nueva: la herramienta se niega a sobrescribir archivos. El SHA-256 esperado es el de la ISO conservada indicado arriba. Se verificó una escritura nueva de la ISO actual de cada sistema y la reconstrucción virtual exacta de las 31 instantáneas. Después de borrar las ISO originales antiguas, se escribieron y comprobaron también las R5 de los tres sistemas; esas copias de validación se eliminaron después. Las 31 revisiones se volvieron a verificar tras la limpieza. Evidencias: `../ISO-actual-regeneration-tests.json`, `../ISO-capture-verification.json` y `../post-cleanup-verification.json`.

Para investigar una regresión, lista las revisiones de este sistema, selecciona una instantánea anterior adecuada —por ejemplo R5 o selector v2— y restáurala con otro nombre de prueba. Conserva la ISO activa hasta comprobar el hash y las pruebas pertinentes de instalación/arranque/componentes del reemplazo. R6b fue sustituida y los prototipos GLU de cinco sitios retirados; no se eligen como referencia solo por su nombre.

Restaurar una instantánea reproduce una revisión existente. Crear una revisión nueva es otro proceso: partir de los hashes originales exactos, usar sus fuentes/manifiestos, conservar rutas y reubicaciones, reconstruir las cadenas completas de carpeta CAB, comparar todos los miembros afectados mediante FDI, mantener ambos espacios de nombres de ISO y el arranque interactivo, comprobar los binarios realmente extraídos y después probar el invitado. Las fuentes archivadas documentan esos productores, pero los constructores antiguos pueden exigir nombres de ISO borrados o scripts temporales históricos. No basta con ejecutar ciegamente el último constructor antiguo: para regenerar una revisión existente se utiliza el comando probado de arriba.

## Evidencias y alcance de la limpieza

`../source-evidence.json` identifica los originales y las copias conservadas por hash. `../history` reúne informes históricos en inglés/español e inventarios JSON; `../source-history` conserva productores y pruebas. Las copias de texto registran cualquier omisión de clave de producto; los originales quedan en su ubicación. Los recuentos aplicados y los intentos documentados mantienen sus definiciones, sin sumar reejecuciones.

La limpieza elimina ISO anteriores del proyecto, HDD de pruebas anteriores y disquetes microbenchmark generados que pueden reproducirse. Conserva el HDD más reciente disponible, la ISO R6e, entradas de arranque/fuentes necesarias para reproducción histórica, originales extraídos, binarios parcheados, CAB, scripts, manifiestos, resultados y el almacén deduplicado. Otros proyectos de Windows y Google Drive quedan fuera de esta limpieza local. `../cleanup-plan.json` y `../cleanup-report.json` registran las rutas y cantidades exactas.
'''
  (folder/'COMPLETE-EN.md').write_text(en,encoding='utf-8');(folder/'COMPLETO-ES.md').write_text(es,encoding='utf-8')
 index=['# Documentación completa y recuperación de Windows 98 FE 98 SE y Me','', 'Estado al 3 de diciembre de 2026. Medios actuales: R6e experimental. R7–R9 siguen como investigación. Se conserva una ISO y el último HDD de pruebas existente por sistema; SE no tiene HDD instalado localizable. Las instantáneas de recuperación se deduplican y no necesitan las ISO antiguas.','', '| Sistema | Español | English | Instrucciones y offsets |','|---|---|---|---|']
 for system in ['98fe','98se','me']:index.append(f'| {labels[system]} | [{labels[system]} completo]({system}/COMPLETO-ES.md) | [Complete report]({system}/COMPLETE-EN.md) | [Catálogo]({system}/OFFSETS.md) |')
 index+=['','## Regeneración y comprobaciones','', 'La guía de cada sistema contiene el comando exacto de restore y el SHA-256 esperado. `recover_iso.py list` enumera las 31 revisiones recuperables; `recover_iso.py restore --release ID --output RUTA_NUEVA.iso` las reconstruye. Listar, verificar y restaurar no necesitan dependencias de Python externas. `capture-all` sí necesita PyCdlib y las imágenes presentes durante esta captura.','', f"Las {build['source_files']} fuentes preservadas se identifican en source-evidence.json. instruction-offset-ledger.json mantiene los registros de dirección sin confundir RVA, offset de archivo, segmento NE y objeto LE. Se separan cambios aplicados, prototipos y candidatos rechazados.",'','ISO-capture-verification.json verifica las 31 instantáneas; ISO-actual-regeneration-tests.json registra la escritura exacta de las tres actuales. cleanup-report.json y cleanup-plan.json describen los archivos eliminados y conservados. Las afirmaciones de conservación de informes históricos corresponden a su fecha y quedan sustituidas por el estado de limpieza actual.','', 'El paquete ZIP de documentación excluye los blobs de Windows, las ISO y los HDD. La carpeta local iso-recovery es necesaria para restaurar imágenes y debe conservarse. El inventario recovery-store-inventory.json permite respaldarla aparte sin duplicar las revisiones completas.']
 (R/'README-ES.md').write_text('\n'.join(index)+'\n',encoding='utf-8');(R/'README-EN.md').write_text('# Complete Windows 98 FE 98 SE and Me patch history and recovery\n\nRead each system\'s COMPLETE-EN.md and OFFSETS.md. Current media are R6e experimental; R7–R9 remain separate research. recover_iso.py reconstructs any of the 31 captured releases using deduplicated payloads and exact raw metadata, without old ISO images. See the Spanish index for all links, or open 98fe/COMPLETE-EN.md, 98se/COMPLETE-EN.md and me/COMPLETE-EN.md.\n\nThe documentation ZIP excludes ISO images, guest HDDs and the local Windows payload store. Keep iso-recovery with the recovery script for actual restoration. Historical retention claims are superseded by cleanup-report.json.\n',encoding='utf-8');print('Wrote six complete guides, bilingual index and offset links',flush=True)
if __name__=='__main__':main()
