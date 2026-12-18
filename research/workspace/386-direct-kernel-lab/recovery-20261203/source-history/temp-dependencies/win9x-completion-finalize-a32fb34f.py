from pathlib import Path
import hashlib,json,shutil,zipfile,collections
R=Path(r'C:\Users\user\Downloads');P=R/'386-direct-kernel-lab';O=P/'r4';C=P/'completion-review';TMP=Path(r'C:\Users\user\AppData\Local\Temp')
read=lambda p:json.loads(p.read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
build=read(O/'build.json');tests=read(O/'tests.json');isos=read(O/'ISO-build.json');cab=read(O/'CAB-verification.json');counts=read(O/'instruction-counts.json');preserve=read(O/'binary-preservation.json')
discovery=read(C/'discovery-summary.json');raw=read(C/'raw-summary.json');nested=read(C/'nested-summary.json');decisions=read(C/'decision-summary.json');tabletests=read(C/'WIN87EM-table-tests.json')
assert tests['actual_loop_comparisons']==106496 and len(tests['loops'])==13 and not tests['failures']
assert len(build)==5 and sum(len(x['sites'])for x in build)==13 and all(x['all_other_earlier_bytes_exact']for x in preserve)
assert len(isos)==3 and sum(x['folder_members_verified']for x in cab)==242 and all(x['all_FDI_members_exact']for x in cab)
for r in isos:
 with Path(r['output']).open('rb')as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
summary={'date':'2026-12-02','revision':'R4','previous_revision':'R3','new_kernel_CAS_caller_loops':13,'modified_binary_files':5,'operations':counts['native_LOCK_operations'],'actual_loop_comparisons':106496,'WIN87EM_actual_dispatch_fixture_inputs':tabletests['inputs'],'CPU_profiles':tests['profiles'],'new_user_mode_CLI':0,'full_guest_boots':0,'all_previous_non_gateway_non_header_binary_bytes_preserved':True,'CAB_members_verified':242,'CAB_files_rebuilt':sum(x['modified_CABs']for x in cab),'expanded_discovery':discovery,'raw_discovery':raw,'nested_discovery':nested,'decision_reconciliation':decisions,'ISO':isos,'all_possible_CAS_paths_exhausted':False,'limits':'Finite static inventories, bounded direct/pointer flow and instruction fixtures. Conditional algorithms and 64-bit width are preserved. Unknown indirect/generated paths, opaque code/data, alternate overlapping entries, signed packages and complete guest behavior remain unproved. Protected alternatives assume UP ordinary non-faulting RAM, maskable interrupts and operands disjoint from transient stack scratch.'}
(O/'summary.json').write_text(json.dumps(summary,indent=2));(C/'summary.json').write_text(json.dumps({'revision':'R4',**discovery,'raw_scan':raw,'nested_scan':nested,'reconciliation':decisions,'accepted_new_caller_loops':13,'all_possible_paths_exhausted':False},indent=2))
rows_es=['| Sistema | Archivo | Cabeza | Llamada CAS | Operación del fallback |','| --- | --- | --- | --- | --- |']
for r in build:
 for s in r['sites']:rows_es.append('| '+r['system']+' | '+r['file']+' | '+hex(s['head'])+' | '+hex(s['call'])+(' (EDI)'if s.get('register_call')else'')+' | '+s['operation']+' |')
table='\n'.join(rows_es)
es='''# Windows 98 FE, 98 SE y Me: revisión ISA R4 para 386

2 de diciembre de 2026. R4 incorpora **13 alternativas nuevas de bucles CAS de controladores en cinco binarios**, además de todas las reparaciones de R3. Las tres ISO se construyeron y verificaron. **No se ha demostrado que todos los caminos CAS posibles estén agotados y no hubo arranques nuevos ni instalaciones completas en 86Box.**

## Cambios concretos

'''+table+'''

Son cuatro LOCK OR, seis LOCK SUB, dos LOCK ADD y un LOCK AND. Dos restas de KS se descubrieron siguiendo el puntero importado a través de EDI; el inventario anterior de llamadas directas no las incluía.

Se modifica el sitio que llama al auxiliar y reintenta, sin convertir InterlockedCompareExchange en un intercambio incondicional. En un 386 la alternativa ejecuta la operación nativa de memoria dentro de una región protegida y reconstruye los registros con el valor anterior y el nuevo. También conserva la variable local de ACPI y las banderas de la comparación final exitosa. Por ejemplo, la suma de KS carga el valor anterior en EBP, usa LOCK ADD, calcula el valor nuevo de EDX y devuelve el anterior en EAX. No se supone que esos resultados estén muertos.

PUSHFD/CLI protege la lectura y actualización; POPFD restaura el IF de entrada, incluido IF=0. La comparación final reproduce las banderas originales. No hay STI incondicional. Solo se modifican archivos SYS de núcleo; no se introduce CLI en modo usuario.

El selector se conserva: 386 toma el fallback; 486 o superior conserva el bucle y auxiliar originales. EFLAGS.ID protege CPUID y EFLAGS.AC distingue el 386 del 486 sin CPUID. El destino nativo ejecuta las instrucciones desplazadas y vuelve al cuerpo original. Un reintento nativo puede volver a pasar por el selector; no se midió su rendimiento.

Las alternativas protegidas requieren un solo procesador, RAM ordinaria que no provoque fallos de página y destinos separados del espacio temporal de la pila. No se ha probado seguridad frente a SMP, NMI, MMIO, DMA ni fallos de página dentro de la región. Son límites del parche experimental, no resultados de las pruebas de instrucciones.

## Cantidades y trazabilidad

- Trece sitios de llamada/bucle actualizados, cinco archivos: ACPI de cada sistema, KS y NIC1394 de Me.
- Treinta y siete instrucciones originales desplazadas por las entradas de salto y conservadas en la ruta nativa.
- Ciento ocho instrucciones en los trece cuerpos originales de bucle, sin contar el cuerpo del auxiliar llamado ni repeticiones dinámicas.
- Seiscientas once instrucciones estáticas entre los trece selectores.
- Ciento cincuenta y una instrucciones estáticas en los fallbacks, incluidos sus trece saltos de salida. Cada uno contiene una operación LOCK de la tabla.

**No significa que se hayan eliminado trece opcodes CMPXCHG de los archivos.** Los llamadores comparten auxiliares NTKERN; sus instrucciones originales permanecen para las CPU compatibles y para otros consumidores. instruction-counts.json y build.json contienen el detalle por sitio, bytes, RVA, fuentes, hashes, reubicaciones y destinos.

La comparación binaria con el baseline R3 confirma que los demás bytes anteriores permanecen exactos. Solo cambian las entradas previstas y los campos PE necesarios para ampliar la sección, las reubicaciones y el checksum; el código nuevo se añade al final. binary-preservation.json contiene las comprobaciones de los cinco archivos.

## Validación y medios

Pasaron **106.496 comparaciones de los trece bucles originales frente a las imágenes PE R4**, hasta sus continuaciones originales. Se utilizó el cuerpo real del auxiliar fastcall NTKERN de cada sistema, verificado byte por byte: ECX es el puntero, EDX el deseado, el comparando va en la pila, EAX devuelve el anterior y RET 4 limpia el argumento. Los resultados comparados incluyen todos los registros generales, EFLAGS, destino, pila viva y la variable local de ACPI.

Se cubrieron 386, 486 sin CPUID, 486 con CPUID y Pentium; IF activado/desactivado; cuatro alineaciones; valores límite; interferencia de RAM y carga en las bases 0x10000 y 0x1000000. La interferencia representa un cambio de RAM que conserva el contexto: antes del CAS nativo o antes de CLI en la alternativa protegida, cuando IF=1. No es una simulación del planificador completo de Windows.

Se reconstruyeron cinco CAB y Microsoft FDI extrajo y comparó sus **242 miembros**, incluidos los no modificados. Cada ISO parte de la R3 completa. Se compararon todos los archivos anteriores en ISO9660 y Joliet: 5.134 en FE, 3.542 en SE y 956 en Me por espacio de nombres. Solo difieren los CAB previstos y las notas. La imagen interactiva El Torito se conserva byte por byte; no se añaden nombres, organización ni clave al arranque.

Las ISO finales son Windows 98 FE - 386 ISA R4.iso, Windows 98 SE - 386 ISA R4.iso y Windows Me - 386 ISA R4.iso, en Descargas. ISO-build.json y los archivos SHA256 adyacentes identifican exactamente los medios. No se modificaron discos invitados.

## Búsqueda ampliada

Se revisaron 4.165 PE y se resolvieron los imports CompareExchange con nombre o por ordinal de KERNEL32. No aparecieron imports CAS adicionales por ordinal. La propagación de punteros de importación encontró diez llamadas nuevas mediante registros; dos forman los nuevos bucles de resta de KS. Las otras ocho conservan comparaciones condicionales o de 64 bits.

Se hizo además un barrido por cada posición de bytes de 3.117 módulos de núcleo/segmentos. Quedaron 414 coincidencias tras excluir campos PE declarados; 369 no estaban en la lista lineal original. Ninguna de sus 24 nuevas vecindades con un salto hacia atrás tenía un cuerpo que decodificara completo hasta el CAS candidato. Se identificaron 18 coincidencias PE de núcleo dentro de operandos, ModRM o SIB de otras instrucciones. Son interpretaciones locales identificadas; no una prueba universal contra entradas solapadas arbitrarias.

Se contrastaron las 393 entradas CAS de las listas pendientes anteriores: 119 sin resolver y 274 con flujo por punteros tentativo. Se identificaron seis operandos PE adicionales. Se ampliaron las tablas de NE con índices limitados por máscaras pares, manteniendo esas entradas inferidas separadas del flujo confirmado desde exports. En WIN87EM, tres aparentes CMPXCHG son bytes que cruzan dos tablas de destinos. Pasaron **7.680 entradas de prueba ejecutando sus instrucciones originales de despacho de 16 bits**; se detuvo la ejecución tras el salto, sin ejecutar el manejador.

Se extrajeron recursivamente 34 CAB anidados y 1.786 miembros, incluidos nombres con subcarpetas. Para impedir que las rutas suministradas por los CAB salgan del directorio de trabajo, los miembros se guardan con nombres derivados de hash y sus nombres originales quedan en el informe. Se examinaron 52 instancias MZ, 34 ausentes del inventario exterior. No aparecieron candidatos CAS ni imports CompareExchange en ellas.

La búsqueda se amplió a CMPXCHG8B: seis coincidencias crudas, una sobre reubicación y otra dentro de CALL. OLED B32 de Me contiene dos bucles de 64 bits que comparan ambas mitades y actualizan un contador superior; TCPIP tiene un borrado de 64 bits condicionado al valor de la mitad baja. Una operación de 32 bits no preserva esos contratos. Otro caso de IMAGING sigue con límite código/datos sin resolver. No se sustituyeron.

## Pendientes y reproducción

No se cambiaron comparaciones que protegen límites de contador, publicación, estados o propiedad de objetos. Los descartes de usuario, XCHG, BTS/BTR/BTC/NOT y otras operaciones de los informes anteriores siguen vigentes. El inventario reconciliado no convierte una coincidencia desconocida en una rutina probada.

Siguen sin demostrarse todos los caminos indirectos, código generado o modificado al ejecutarse, límites en datos opacos y entradas solapadas. Tampoco se han descodificado exhaustivamente paquetes firmados ASN.1, fuentes externas de instalación o contenedores generados en el sistema instalado. La búsqueda produjo trece mejoras demostradas bajo las condiciones anteriores; no una certificación de compatibilidad completa.

Los informes detallados están en [completion-review](../completion-review/README-ES.md), además de tests.json, helper-source-proof.json, instruction-counts.json, binary-preservation.json y CAB-verification.json. source/ conserva los scripts. Para reproducir se necesitan los originales y el laboratorio existente; no se distribuye aquí una copia adicional de todos los originales extraídos. El orden principal es discovery/raw/NE/nested, build, tests, preservation, media-prepare, build_cabinets, isos y finalize. Las fuentes previas y sus hashes se conservan en el paquete R3 incluido como referencia.

iteration-log.json distingue las pasadas: primero once bucles y luego los dos indirectos; una ejecución inicial de pruebas se interrumpió por lecturas de archivos redundantes, sin fallo semántico. Se verificaron once bucles y después los trece finales. Las ISO preliminares de once bucles se reemplazaron por las finales de trece; solo se entregan las finales bajo el nombre R4.

Referencia primaria de las instrucciones: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf). Los sitios, resultados y hashes específicos proceden de los binarios locales.
'''
en='''# Windows 98 FE, 98 SE and Me: 386 ISA revision R4

December 2, 2026. R4 integrates **thirteen additional kernel CAS caller-loop alternatives across five binaries**, preserving the R3 repairs. All three ISOs were built and file-verified. **Not every possible CAS path has been exhausted or proved. There were no new 86Box boots or complete guest installations.**

## Accepted changes

'''+table.replace('Sistema','System').replace('Archivo','File').replace('Cabeza','Head').replace('Llamada CAS','CAS call').replace('Operación del fallback','Fallback operation')+'''

The alternatives contain four LOCK OR, six LOCK SUB, two LOCK ADD and one LOCK AND. Two KS subtract loops were discovered by tracking the imported function pointer through EDI; earlier direct-call lists missed them.

R4 modifies each calling retry loop, without turning the general InterlockedCompareExchange API into an unconditional exchange. On the 386, a protected native memory operation replaces the retry and reconstructs the full old/new register results, ACPI's saved local and final successful-comparison flags. No assumption that the old/new values are dead is needed.

PUSHFD/CLI protects the read/update; POPFD restores incoming IF, including IF=0. A final comparison reproduces the original flags. No unconditional STI or user-mode CLI was added. Only kernel SYS files are modified.

The CPU selector remains: the 386 takes the alternative; a 486 or newer uses original loop/helper instructions. EFLAGS.ID protects CPUID; EFLAGS.AC distinguishes a no-CPUID 486 from a 386. The native gateway relocates the displaced instructions and resumes the original body. A native retry may traverse the selector again; no timing benchmark was performed.

Protected alternatives assume one CPU, ordinary non-faulting RAM and operands disjoint from transient stack scratch. SMP, NMI, MMIO, DMA and page-fault safety within the protected region are not established. These are limits of the experimental patch, not results of instruction-emulation tests.

## Counts and provenance

There are thirteen changed caller/retry sites across ACPI in each OS, plus Me KS and NIC1394. Thirty-seven original instructions were displaced by gateways and retained on native paths. The original loop bodies contain 108 static instructions, excluding called helpers and dynamic retries. The thirteen selectors contain 611 static instructions; the alternatives contain 151, including thirteen exit jumps.

**These are not thirteen removed CMPXCHG opcode instances.** Callers share NTKERN helpers, whose original instructions remain for compatible CPUs and other callers. instruction-counts.json and build.json provide per-site bytes, RVAs, source/output hashes, relocations and destinations.

Byte comparisons against R3 baselines confirm that all other earlier bytes remain exact. Changes are restricted to the intended gateways and PE fields needed for section growth, relocations and checksum; new code is appended. binary-preservation.json records all five binaries.

## Validation and media

There were **106,496 original-loop versus final R4 PE-image comparisons**, through original continuations. Each OS's real NTKERN fastcall helper was verified byte-for-byte: ECX pointer, EDX desired value, stack comparand, EAX old-value return and RET 4. Compared state includes all GPRs, EFLAGS, target memory, live stack and ACPI's saved local.

Coverage includes 386, no-CPUID 486, CPUID 486 and Pentium profiles; IF clear/set; four alignments; boundary operands; RAM interference; and image bases 0x10000 and 0x1000000. The modeled context-preserving RAM update happens before native CAS or before CLI on the protected alternative when IF=1. This is not a complete Windows scheduler simulation.

Five cabinets were rebuilt. Microsoft FDI extracted and compared **242 members**, including unchanged files. Each ISO starts from the complete R3 image. All earlier ISO9660 and Joliet files were compared: 5,134 FE, 3,542 SE and 956 Me files per namespace. Only intended cabinets and notes differ. The interactive El Torito image is byte-exact; no user identity, organization or product key was added.

Final media in Downloads are Windows 98 FE - 386 ISA R4.iso, Windows 98 SE - 386 ISA R4.iso and Windows Me - 386 ISA R4.iso. ISO-build.json and adjacent SHA256 files identify them. No guest disk was modified.

## Expanded search

The pass examined 4,165 PE modules, including named and ordinal KERNEL32 CompareExchange imports. No additional ordinal CAS import appeared. Import-pointer propagation found ten new register-indirect calls; two became the new KS subtract alternatives. Eight others retain conditional or 64-bit comparisons.

A byte-position scan covered 3,117 kernel/segmented modules, leaving 414 nonrelocation/metadata matches. Of these, 369 were absent from the earlier linear inventory. All 24 newly suggested backedge neighborhoods failed to decode completely up to their candidate CAS and were rejected as pure retry proofs. Eighteen new kernel PE hits were identified inside another instruction's operand, ModRM or SIB. Such local interpretations do not exclude arbitrary overlapping entry paths.

The 393 previous CAS pending records were reconciled: 119 unresolved and 274 tentative pointer-flow contexts. Six additional PE enclosing-operand decodes were identified. NE table tracking now recognizes even-mask bounds, separately labeling grammar-derived seeds whose runtime entry remains unproved. Three apparent WIN87EM CAS positions cross word dispatch-table entries. Their original 16-bit dispatch instructions passed **7,680 input fixtures**, stopped immediately after dispatch without running a handler.

Recursive inspection extracted 34 nested cabinets and 1,786 members, including subdirectory names. Members were stored under hash-derived output filenames so supplied paths could not escape the work directory; original names remain metadata. There were 52 MZ instances, 34 absent from the outer inventory, with no raw CAS candidate or CompareExchange import.

The extended CMPXCHG8B scan found six raw matches: one relocation overlap and one CALL operand; two actual Me OLEDB32 retries compare both halves and change an upper counter; Me TCPIP conditionally clears a 64-bit value based on its low half. A single 32-bit primitive does not preserve those contracts. An IMAGING match remains an unresolved opaque code/data boundary. None was rewritten.

## Remaining uncertainty and reproduction

Counter limits, publication, ownership and state comparisons were retained. Earlier user-mode, fixed-exchange and bit-operation rejection decisions remain in force. A reconciled inventory does not turn unknown byte matches into proved routines.

Unknown indirect/generated or self-modified paths, opaque data/code boundaries and overlapping entry points remain. ASN.1 signed packages, external install sources and runtime-generated installed containers are not exhaustively decoded. R4 establishes thirteen improvements under the stated assumptions, not complete Windows compatibility.

Detailed search decisions are under [completion-review](../completion-review/README-EN.md), alongside R4 tests.json, helper-source-proof.json, instruction-counts.json, binary-preservation.json and CAB-verification.json. source/ contains scripts. Reproduction requires the originals and existing laboratory; another complete copy of all extracted originals is not included. Main order: discovery/raw/NE/nested, build, tests, preservation, media-prepare, build_cabinets, isos and finalize. Previous sources/hashes are retained in the referenced R3 package.

iteration-log.json distinguishes passes: eleven initial loops, then two new indirect sites. The first test process was interrupted to remove redundant file reads, without a semantic assertion failure; the eleven-site and final thirteen-site passes succeeded. Preliminary eleven-loop R4 ISOs were replaced by the final thirteen-loop images.

Primary instruction reference: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf). Specific sites, outcomes and hashes come from local binaries.
'''
for lang,body in [('ES',es),('EN',en)]: (O/('README-'+lang+'.md')).write_text(body,encoding='utf-8')
review_es='''# Revisión ampliada de CMPXCHG en FE, SE y Me

La búsqueda produjo trece alternativas de bucles de núcleo incluidas en R4. Dos se descubrieron mediante llamadas indirectas por EDI. Véase [el informe R4](../r4/README-ES.md).

discovery-summary.json y expanded-calls.json documentan el barrido de 4.165 PE, diez llamadas adicionales y los candidatos CMPXCHG8B. raw-summary.json y kernel-segmented-raw-CAS.json registran 3.117 módulos y 369 posiciones adicionales frente a la lista lineal. nested-summary.json y nested-MZ-inventory.json registran 34 contenedores, 1.786 miembros y 52 instancias MZ. NE-expanded.json distingue flujo desde entradas/exportaciones y semillas gramaticales tentativas de tablas limitadas por máscara. WIN87EM-table-tests.json contiene 7.680 escenarios de despacho con instrucciones originales.

previous-pending-CAS-decisions.json conserva las 393 entradas previas con sus estados y evidencia nueva; new-raw-decisions.json revisa las 369 posiciones adicionales y new-call-decisions.json las diez llamadas nuevas. user-CAS-reconciliation.json relaciona las 124 posiciones de usuario con sus decisiones previas, sin convertir condiciones algorítmicas en actualizaciones incondicionales. CMPXCHG8B-decisions.json preserva el ancho y las comparaciones de 64 bits.

**No es una prueba de agotamiento de todos los caminos posibles.** Las interpretaciones locales de operandos y las tablas con entrada no demostrada se etiquetan como tales. Los casos opacos, código generado, entradas superpuestas y paquetes firmados no descodificados conservan su incertidumbre. No se parchearon bytes desconocidos por suposición.

La extracción final de CAB usa nombres de salida derivados de hash. Las rutas originales de los miembros solo se guardan como metadatos; ningún '..' del CAB se usa como ruta de escritura. No quedan miembros de esos CAB sin extraer por tener subcarpetas. Los originales extraídos permanecen en el laboratorio, fuera del ZIP de informes.
'''
review_en='''# Expanded FE, SE and Me CMPXCHG review

The pass produced thirteen kernel caller-loop alternatives integrated into R4, including two discovered through EDI-indirect calls. See [the R4 report](../r4/README-EN.md).

discovery-summary.json/expanded-calls.json cover 4,165 PE modules, ten additional calls and CMPXCHG8B candidates. raw-summary.json/kernel-segmented-raw-CAS.json cover 3,117 modules and 369 positions beyond the linear inventory. nested-summary.json/nested-MZ-inventory.json cover 34 containers, 1,786 members and 52 MZ instances. NE-expanded.json separates entry/export flow from tentative bounded-table grammar seeds. WIN87EM-table-tests.json records 7,680 original-instruction dispatch fixtures.

previous-pending-CAS-decisions.json retains 393 earlier records with prior status and new evidence. new-raw-decisions.json reviews 369 new positions, and new-call-decisions.json the ten additional calls. user-CAS-reconciliation.json links 124 user positions to previous decisions without removing algorithmic conditions. CMPXCHG8B-decisions.json preserves 64-bit width and comparisons.

**This does not prove that every possible path has been exhausted.** Local operand interpretations and table readers with unproved runtime entry remain labeled. Opaque regions, generated code, overlapping entries and undecoded signed packages retain their uncertainty. Unknown bytes were not patched by assumption.

Final CAB extraction uses hash-derived output filenames. Original member paths are metadata only; no supplied '..' is used as an output path. No member of those cabinets remains unextracted for containing a subdirectory. Extracted originals stay in the laboratory and are excluded from the report ZIP.
'''
for lang,body in [('ES',review_es),('EN',review_en)]: (C/('README-'+lang+'.md')).write_text(body,encoding='utf-8')
iteration={'scope':'R4 completion/expansion only','binary_build_passes':2,'first_build_loops':11,'final_build_loops':13,'test_process_launches':3,'first_test_process_interrupted':'Redundant PE parsing per input was removed to improve throughput; no semantic failure was observed.','completed_test_passes':[{'loops':11,'comparisons':90112},{'loops':13,'comparisons':106496}],'semantic_assertion_failures':0,'NE_analysis_passes':2,'NE_extension':'Even mask stride plus separately labeled bounded-table grammar seeds.','nested_extraction_passes':2,'nested_extension':'Second pass safely flattened all path-bearing entries; final 1786 members and no path-based omissions.','CAB_build_passes':2,'second_CAB_pass':'FE/SE exact cache reuse plus fresh Me chain; all members reverified.','ISO_build_passes':2,'first_ISO_pass':'Preliminary eleven-loop images, replaced under the same R4 filenames.','final_ISO_pass':'Thirteen-loop images, complete namespace and boot-image checks.','full_guest_boots':0}
(O/'iteration-log.json').write_text(json.dumps(iteration,indent=2))
src=O/'source';src.mkdir(exist_ok=True)
for f in TMP.glob('win9x-completion-*.py'):shutil.copyfile(f,src/f.name)
for f in [TMP/'win9x-zero-cas-audit.py',TMP/'win9x-user-cas-audit.py',TMP/'win9x-indirect-ne.py',TMP/'win9x-full-instruction-audit.py',P/'build-lab.py',P/'r2/source/win9x-build-pe-r2.py',P/'r3/source/win9x-r3-isos.py',R/'386-cpuid-dispatch-v2/build_pe.py',R/'386-cpu-identification-audit/iso-update/microsoft_fdi.py']:
 shutil.copyfile(f,src/f.name)
reports=[f for f in O.glob('*')if f.is_file()]
reports += list((O/'PE').rglob('*'))
reports += list(src.glob('*'))
cfiles=[f for f in C.rglob('*')if f.is_file()and'nested-stock'not in f.parts and f.name!='SHA256SUMS.json']
manifest={str(f.relative_to(P)).replace('\\','/'):sha(f.read_bytes())for f in reports+cfiles if f.is_file()and f.name!='SHA256SUMS.json'}
(O/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2))
previous=R/'Windows-9x-386-ISA-R3-source-and-docs.zip';previous_digest=sha(previous.read_bytes())
archive=R/'Windows-9x-386-ISA-R4-source-and-docs.zip';temp=TMP/'win9x-completion-R4-final.zip'
with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as z:
 z.writestr('README.md','# Windows 9x 386 ISA R4\n\n[Español](r4/README-ES.md) · [English](r4/README-EN.md)\n\nThirteen new kernel caller-loop alternatives, 106,496 actual-loop comparisons. Full guest boots remain untested; not every possible CAS path has been proved. The previous source/documentation package is preserved unchanged under previous/.\n')
 z.writestr('SHA256SUMS.json',json.dumps(manifest,indent=2))
 for name in manifest:z.write(P/name,name)
 z.write(previous,'previous/'+previous.name)
 z.writestr('previous/SHA256.txt',previous_digest+'  '+previous.name+'\n')
with zipfile.ZipFile(temp)as z:
 assert z.testzip()is None
 for name,digest in manifest.items():assert sha(z.read(name))==digest,name
 assert sha(z.read('previous/'+previous.name))==previous_digest
shutil.copyfile(temp,archive)
with archive.open('rb')as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
archive.with_name(archive.name+'.sha256.txt').write_text(digest+'  '+archive.name+'\n')
print(json.dumps({'status':'complete','new_kernel_loops':13,'actual_loop_comparisons':106496,'ISO':[{'system':x['system'],'path':x['output'],'sha256':x['sha256']}for x in isos],'docs_ES':str(O/'README-ES.md'),'docs_EN':str(O/'README-EN.md'),'archive':str(archive),'archive_sha256':digest,'previous_R3_archive_preserved_exact':True,'all_possible_CAS_paths_exhausted':False},indent=2),flush=True)

