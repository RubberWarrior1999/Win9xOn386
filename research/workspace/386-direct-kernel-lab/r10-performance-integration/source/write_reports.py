from vm_support import O,P
import json
rows=json.loads((O/'catalogue/priorities.json').read_text());meas=json.loads((O/'catalogue/measurements.json').read_text());summary=json.loads((O/'summary.json').read_text())
best=[r for r in rows if '98fe'in r['aliases']and r['rank_within_same_source_site_386']==1]
def table(spanish):
 text=('| Sitio NE |'if spanish else'| NE site |')+' Bytes | Am386 DX-40 | 486DX2 | DX4 | Am5x86 133 | Am5x86 160 |\n|---|---:|---:|---:|---:|---:|---:|\n'
 for r in best:text+='| '+r['aliases'].split(' | ')[0]+f" {r['segment']}:{r['segment_offset']} | {r['bytes_original']}→{r['bytes_alternative']} | "+' | '.join(f"{r['measured_delta_cycles_'+c]:.2f}"for c in ['386','dx2','dx4','am5x86','am5x86_160'])+' |\n'
 return text
common='''
```asm
; Original: 29 bytes, NE 3:2194 .. 3:21B0
668BF0                MOV ESI,EAX
6681E6000000E0        AND ESI,0E0000000h
6681FE000000C0        CMP ESI,0C0000000h
7506                  JNE store_old
660D00000040          OR EAX,040000000h
668946E2   store_old:  MOV DWORD PTR [BP-1Eh],EAX

; Alternative: 29 bytes, identical end 3:21B1
66BE000000E0          MOV ESI,0E0000000h
6621C6                AND ESI,EAX
6681FE000000C0        CMP ESI,0C0000000h
7506                  JNE store_new
660D00000040          OR EAX,040000000h
668986E2FF store_new:  MOV DWORD PTR [BP-1Eh],EAX ; explicit disp16
```
'''
en='''# R10 — prioritized USE16 performance audit

This is a completed measurement and integration-feasibility audit, **not a new Windows ISO release**. The 22 locally proved alternatives are prioritized, all nine distinct instruction sequences were measured in their actual protected USE16 context, and Windows entry frequencies were obtained on isolated Am386 DX-40 FE/Me copies. No R10 transformation has been promoted into a Windows binary or ISO. SE's installed disk is unavailable, as confirmed by the user; its CPU measurements are complete, its Windows frequencies are unknown.

## Catalogue and priority

- [candidates.csv](catalogue/candidates.csv): 22 source alternatives, original/new assembly and exact bytes, source SHA-256, NE segment:offset, original file offset, all five measured CPU deltas, rank within the same source site, and conditional trace-weighted opportunities. Shared FE/SE sources expand into 27 OS-specific alternatives.
- [measurements.csv](catalogue/measurements.csv): 56 whole-sequence PIT comparisons: 45 priority comparisons, ten full-block path comparisons, and the rejected C7 variant. Raw 16-sample AB/BA results remain in their JSON files.
- [frequencies.csv](catalogue/frequencies.csv): 170 rows across ten completed Windows profiles. Unresolved module counts remain blank, never an invented zero.
- [helper-queue.csv](catalogue/helper-queue.csv), [resources.csv](catalogue/resources.csv), [allocation.csv](catalogue/allocation.csv): exact caller budgets, module-scoped resource ownership and all exclusions.

Best alternatives per site, in approximate **86Box model cycles saved per call**:

'''+table(False)+'''
For DIBENG 1:09C3, the best body is `NEG AX; ADD AX,AX; LEA AX,[EAX+EAX*2]; ADD SI,AX`: 7→10 bytes. Its USE16 LEA requires the actual 67h encoding. The SHL variant saves about seven model cycles at the same ten-byte size; both twelve-byte two-LEA variants save about six and are lower priority.

For GDI 11:23AC, the best body is `LEA CX,[EDI+EDI*8]; ADD CX,DI; ADD AX,CX; SUB AX,30h`: 8→11 bytes. The other encodings occupy 12, 13 or 15 bytes and save about six model cycles on Am386. All alternatives preserve upper register halves. This site parses decimal registry DPI values; it is not the pixel drawing loop suggested by the module name. In the surrounding code Capstone 5 labels byte 98h as CWDE even in USE16; its architectural interpretation is CBW. That preceding instruction is not changed.

The 22 records passed nine fresh unrestricted Z3 comparisons of all eight 32-bit GPR parents and CF/PF/AF/ZF/SF/OF, plus 2,304 independent paired Unicorn USE16 executions. This proves local arithmetic state, not indirect-entry closure or whole-system safety. The original R9 CSVs and JSON remain unchanged.

## DIBENG 3:2194 integration

The 17→16-byte mask reorder saves about 1.98 model cycles. Writing only sixteen bytes into the old span is invalid: the old final C0h byte would execute. The spare byte is not certified free space until the enclosing layout and all affected references are repaired.

An exact seventeen-byte encoding using `66 C7 C6 imm32` was measured and rejected: it loses about 2.01 model cycles on Am386. Equal size and nominal MOV instruction-table costs do not establish equal total cost.

A second candidate reinvests the one-byte saving into an explicit disp16 on the existing store. It occupies exactly the original 29-byte window, has no NOP, additional operand access, trampoline or per-operation CPU selector, and preserves the window end. Its individual instruction addresses change under the Performance contract.
'''+common+'''
The complete block saves about **2.01 model cycles when JNE skips OR**. When OR executes, the 0.034-cycle difference is one PIT tick per sample and is not a reproducible advantage. Both paths show zero saving on DX2, DX4 and both Am5x86 configurations, so their native layouts remain preferred.

The reordered prefix has a full-state UNSAT proof. The unchanged OR is reached with equivalent input on the same branch condition. Its AF is architecturally undefined: an additional conservative test with independent arbitrary AF choices is SAT and remains recorded, rather than being hidden by a liveness mask. It is not a concrete difference in the unchanged OR implementation. A separate all-state machine comparison passed 507 random pairs, including concrete AF behavior, and four operand-fault/restart pairs.

The standalone Am386 fault fixture executed twelve genuine #PF/IRETD retries, pairing both layouts and both input paths at two instruction-fetch page boundaries and one operand page. Saved GPRs/EFLAGS, error codes, pre-store data and final data agree. Restart EIP moves by one byte. Fetch CR2 also moves by one byte inside the same missing code page (13002h→13001h or 13001h→13000h); operand CR2 remains 8000h. The fixture repairs the page and resumes correctly. CS selectors match in their architectural low 16 bits; the unspecified upper padding of the 32-bit CS stack slot can differ. These are **accepted code-layout/padding differences in the fixture, not a Windows exception-handler certificate**. Unicorn translation-block fetch callbacks exposed pre-block state and differing decoder request widths, so they were explicitly rejected as architectural fetch-fault evidence.

The original 17-byte window has no declared entry, relocation source/target or known direct branch target inside it. This is insufficient for promotion: segment 3 contains 21 indirect transfers, and global indirect closure is not proved. A numeric 219Eh value in segment 10 belongs to a USE32 table context and must not automatically be treated as a pointer into segment 3. The expanded window also moves the store at 21ADh to 21ACh. All references, code-fetch recovery, any EIP-keyed Windows fixup, and CPU-specific loading still need closure. See [integration audit](DIBENG-2194-integration-audit.json), [block proof](block2194-proof.json), [real #PF observations](block2194-fault-ROM-r4/386/results.json).

## Windows frequencies and accumulated opportunities

All profiles use Am386 DX-40, 32 MiB, interpreted CPU, standard VGA and hidden windows. A small Win32 graphics program replaces the shell on newly copied HDDs. This is a bounded workload, not an Explorer/application mix. The retained installed disks predate a complete fresh R6e install; only the pre-existing R3/R6e DIBENG compatibility layer is overlaid for these profiles. No new arithmetic optimization is installed.

The private host profiler adds no guest memory access or modeled cycle charge in its opcode hook. It counts retired first instructions of the watched windows, with separate aborted attempts and no guest INT3/TF instrumentation. CS descriptors and at least 32 surrounding non-fixup bytes identify the loaded NE bodies. Exact-entry smoke tests counted 16,000 executions per variant. PIT calibration differed by at most one tick across 288 slots; it did not pass an assertion of perfect tick identity. Source, private build and calibration evidence are retained under `emulator/` and `host-profiler-smoke-r2.json`.

- **FE:** the controlled two-boot trace has 16 qualified GDI entries, eight in each boot. An independently repeated trace gives the same count. Best conditional GDI opportunity: about 127.93 model cycles over the two boots, or 3.20 microseconds at 40 MHz; about 63.96 cycles per boot. The observed text/font/cursor phases do not execute this parser.
- **Me:** the initial boot does not execute the eligible GDI parser; after four private DPI settings are written as REG_SZ `96`, the next boot executes it eight times. Repeating the scenario gives eight again. Conditional opportunity: about 63.96 model cycles, or 1.60 microseconds over that controlled trace. These settings and markers exist only in disposable guest copies.
- **DIBENG, FE and Me:** each direct-DIB profile observes seven qualified entries at 2194h and zero at the following OR, so all observed entries take the skip-OR path. However, all eight 32-bpp transfer calls return failure; this phase is **excluded from valid throughput weighting**. A diagnostic-only projection is about 14.08 cycles for the 29-byte variant, not a demonstrated successful graphics improvement. The successful post-load DIB8/font/cursor phases have zero qualified entries at 09C3h and 2194h. This finding applies to standard VGA and this workload; it does not establish zero frequency with DIBENG-based display drivers.
- **SE:** identical USE16 byte sequences have complete CPU measurements, but no installed disk is available. No FE/Me count is substituted for SE.

The CreateDIBSection-based first and second attempts stall in both private guest copies. Direct SetDIBitsToDevice workloads complete, with the 32-bpp failure noted above. The cause is not assigned to the active ISO without an independent original-emulator/installation control. Neither failed nor successful baseline profiles measure a patched Windows speedup. Projected cycles are `observed entries × measured microsequence delta`, subject to completed-block and integration preconditions; exception/initialization overhead is not silently credited as saved time.

## Resource allocation and helper priority

The binary integer model maximizes frequency-weighted measured savings, then breaks ties in the requested order **XADD, CMPXCHG, BSWAP**, then minimizes occupied bytes. It enforces source-window exclusion, module/segment ownership, contiguous cave size, non-overlapping placements and proof/frequency gates. Unknown inputs are excluded. Its implementation passed eight targeted constraint tests and 48 exhaustive-subset cross-checks. The actual SMT model is saved in [resource-model.smt2](resource-model.smt2).

There are **609 previously certified unoccupied bytes in 63 small regions**: 192 in 1394BUS and 11 in ACPI per system. Certification is scoped to the generated initializer arenas and exact recorded module hashes. These bytes cannot be pooled into one cave or borrowed by DIBENG/GDI. No newly proposed arithmetic/Boolean saving is counted as certified space. The current constrained optimum therefore selects zero deployable changes; this is not a claim that all remaining optimizations are exhausted.

The existing three WBEMCOMN XADD reintegrations and three ACPI CAS reintegrations are R6 work and are not counted again. The new caller-budget review finds **six exact-fit CMPXCHG payload opportunities in Me: four KS.SYS and two NIC1394.SYS**. Each reinvests a single byte into a zero displacement on the helper's existing first MOV memory read; address, segment, width and operand-access order remain the same. Four other KS payloads exceed their 23/16-byte budgets. No driver file is written: shared initializer ownership, full dispatch cost, Ring0 frequencies, existing non-faulting-RAM/IF contract and exception recovery remain unproved. BSWAP follows this queue; retained native/failure helpers and previously rejected memory-crossing fusions remain occupied or rejected.

New certified bytes recovered/reused: **0**. New helpers reintegrated: **0**. New trampolines eliminated: **0**. Physical size reduction or Windows throughput improvement claimed: **none**. This retains the Performance functional, atomicity, COW, stack, isolation and CPU-route requirements rather than promoting local algebra alone.

## Preservation, reproduction and limits

[preservation-verification.json](preservation-verification.json) verifies the three current R6e ISOs, both retained source HDDs, original R9 catalogues and shared emulator source/executable hashes. R10 writes only private test copies and its own evidence. Native CPU routes and previous media remain untouched. No QEMU work is introduced.

The exact instruction bytes, USE16 loader, all proof queries, workload sources, profiler build and integer solver are under `source/`, `superopt/`, `catalogue/`, `USE16-timing/` and `windows-profiles/`. Commands and a fresh-output reproduction helper are in [RUNBOOK.md](RUNBOOK.md). The private guest experiment directories are separate from the retained originals. Superseded private HDD copies can be rebuilt from their preserved preparation scripts and original source HDDs; cleanup records identify any deleted copies.

For byte-exact regeneration of any previously captured ISO, use the existing [recovery guide](../recovery-20261203/README-EN.md) and `../recovery-20261203/recover_iso.py`. The deduplicated store contains the original payloads and metadata for 31 releases. R10 has no additional ISO to regenerate and no unvalidated candidate should be silently overlaid on the active media.

## Primary timing references

Intel's [80386 LEA table](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm) gives two execution clocks and explains mixed address/operand widths. The [IMUL reference](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm) describes variable early-out timing, and the [MOV table](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOV.htm) lists encoding-family execution costs. These nominal tables are separate from complete prefix/fetch/SIB/branch measurements. All numeric savings above are measured in the pinned 86Box interpreter; none is presented as a physical AMD/Intel measurement.
'''
es='''# R10 — auditoría priorizada de rendimiento USE16

Esta revisión completa las mediciones y estudia la integración; **no constituye una nueva ISO de Windows**. Se priorizaron las 22 alternativas demostradas localmente, se midieron sus nueve secuencias distintas en USE16 protegido real y se obtuvieron frecuencias dentro de copias aisladas de FE y Me en el Am386 DX-40. Ninguna transformación R10 se ha promovido a un binario de Windows o una ISO. El usuario confirmó que no conserva el disco instalado de SE: sus mediciones de CPU están completas y sus frecuencias dentro de Windows siguen desconocidas.

## Catálogo y prioridades

- [candidates.csv](catalogue/candidates.csv): las 22 alternativas, ensamblado y bytes originales/nuevos, SHA-256, segmento:offset NE, offset en el archivo original, cinco deltas medidos por CPU, orden dentro de cada sitio y oportunidades ponderadas. Las fuentes compartidas FE/SE equivalen a 27 alternativas por sistema.
- [measurements.csv](catalogue/measurements.csv): 56 comparaciones PIT de secuencias completas: 45 del catálogo, diez de ambos caminos del bloque ampliado y la variante C7 rechazada. Se conservan las 16 muestras AB/BA de cada variante en los JSON.
- [frequencies.csv](catalogue/frequencies.csv): 170 filas de diez perfiles de Windows completados. Un módulo sin identificar conserva la frecuencia vacía; no se inventa un cero.
- [helper-queue.csv](catalogue/helper-queue.csv), [resources.csv](catalogue/resources.csv) y [allocation.csv](catalogue/allocation.csv): presupuestos exactos, propiedad del espacio por módulo y exclusiones del optimizador.

Mejores alternativas por sitio, en **ciclos aproximados del modelo de 86Box ahorrados por llamada**:

'''+table(True)+'''
En DIBENG 1:09C3, la mejor secuencia es `NEG AX; ADD AX,AX; LEA AX,[EAX+EAX*2]; ADD SI,AX`: pasa de 7 a 10 bytes. La LEA en USE16 usa su codificación real con 67h. La variante SHL ahorra aproximadamente siete ciclos del modelo con diez bytes; las dos variantes de dos LEA ocupan doce bytes y ahorran unos seis, por lo que tienen menor prioridad.

En GDI 11:23AC, la mejor secuencia es `LEA CX,[EDI+EDI*8]; ADD CX,DI; ADD AX,CX; SUB AX,30h`: pasa de 8 a 11 bytes. Las demás codificaciones ocupan 12, 13 o 15 bytes y ahorran unos seis ciclos del modelo en Am386. Se conservan las mitades superiores de los registros. El sitio analiza valores DPI decimales del registro; no es un bucle que dibuje píxeles. En el código anterior Capstone 5 denomina CWDE al byte 98h incluso en USE16; su interpretación arquitectónica es CBW. Esa instrucción no se modifica.

Las 22 alternativas superaron nueve comparaciones Z3 nuevas, sin restricciones sobre los ocho registros completos de 32 bits y CF/PF/AF/ZF/SF/OF, además de 2.304 ejecuciones emparejadas independientes en Unicorn USE16. Esto demuestra el estado aritmético local; no demuestra el cierre de entradas indirectas ni la seguridad de todo el sistema. Los CSV y JSON R9 originales permanecen intactos.

## Integración de DIBENG 3:2194

La reorganización de máscaras de 17 a 16 bytes ahorra unos 1,98 ciclos del modelo. Escribir solo dieciséis bytes en el espacio anterior sería incorrecto: se ejecutaría el último byte C0h que quedó. El byte sobrante no es espacio libre certificado hasta reparar la distribución y todas las referencias afectadas.

Se midió y rechazó una codificación de exactamente diecisiete bytes mediante `66 C7 C6 imm32`: pierde unos 2,01 ciclos en Am386. El mismo tamaño y el coste nominal de MOV en una tabla no garantizan el mismo coste total.

Una segunda alternativa reinvierte el byte en un desplazamiento disp16 explícito de la escritura existente. Ocupa los mismos 29 bytes del bloque original, conserva su final y no añade NOP, accesos a operandos, trampolines ni selectores de CPU por operación. Cambian direcciones individuales bajo el criterio Performance.
'''+common+'''
El bloque completo ahorra unos **2,01 ciclos cuando JNE omite OR**. Cuando se ejecuta OR, la diferencia de 0,034 ciclos equivale a un tick PIT por muestra y no demuestra una ventaja reproducible. Ambos caminos dan ahorro cero en DX2, DX4 y las dos configuraciones Am5x86; se prefieren sus distribuciones nativas.

El prefijo reorganizado tiene una demostración UNSAT del estado completo. La instrucción OR se conserva y recibe el mismo estado por la misma condición. Su AF es arquitectónicamente indefinida: se conserva un ensayo conservador SAT que asignaba dos elecciones AF arbitrarias independientes, sin ocultarlo mediante una máscara de registros vivos. No constituye una diferencia concreta de la implementación OR que no cambia. La comparación independiente en máquina superó 507 pares aleatorios, incluyendo AF concreta, y cuatro pares de fallo de operando con recuperación.

La prueba autónoma del Am386 ejecutó doce recuperaciones reales #PF/IRETD: ambas distribuciones y ambos datos de entrada, con dos fronteras de página de instrucciones y una página de operando. Coinciden registros/banderas guardados, códigos de error, datos antes de escribir y resultado final. EIP de reinicio cambia un byte. CR2 de lectura de código también cambia un byte dentro de la misma página ausente (13002h→13001h o 13001h→13000h); CR2 del operando permanece en 8000h. El manejador de la prueba repara la página y continúa correctamente. Los selectores CS coinciden en sus 16 bits arquitectónicos; puede diferir el relleno superior no especificado de su espacio de 32 bits en la pila. Son **diferencias aceptadas en esa prueba por redistribuir código y por relleno indefinido, no una certificación del manejador de Windows**. Los callbacks de lectura de instrucciones de Unicorn anticipaban la traducción del bloque y exponían el estado anterior; se descartaron como prueba de un #PF arquitectónico.

En los 17 bytes originales no hay entrada declarada, origen/destino de reubicación ni destino directo conocido. Esto no basta para aprobarlos: hay 21 transferencias indirectas en el segmento 3 y no está demostrado su cierre global. Un valor numérico 219Eh del segmento 10 aparece en una tabla de contexto USE32; no debe tratarse automáticamente como un puntero al segmento 3. El bloque ampliado también mueve la escritura 21ADh a 21ACh. Faltan el cierre de referencias, la recuperación al leer código, posibles tablas de recuperación de Windows ligadas a EIP y la selección de carga por CPU. Véanse la [auditoría](DIBENG-2194-integration-audit.json), [prueba del bloque](block2194-proof.json) y [contextos #PF reales](block2194-fault-ROM-r4/386/results.json).

## Frecuencias dentro de Windows y beneficio acumulado

Todos los perfiles usan Am386 DX-40, 32 MiB, intérprete, VGA estándar y ventanas ocultas. Un programa Win32 de gráficos sustituye el shell en discos recién copiados. Es una carga acotada, no una mezcla representativa de Explorer y aplicaciones. Los discos conservados son anteriores a una instalación nueva completa de R6e; para estas pruebas solo se superpone la capa DIBENG de compatibilidad R3 ya incluida en R6e. No se instala ninguna optimización aritmética nueva.

El contador privado del host no accede a memoria invitada ni carga ciclos del modelo desde su hook. Cuenta primeras instrucciones retiradas en los sitios observados, separa intentos abortados y no introduce INT3/TF en Windows. La identificación utiliza descriptores CS y al menos 32 bytes próximos sin reubicaciones. La calibración contó exactamente 16.000 ejecuciones por variante; los 288 intervalos PIT difirieron como máximo en un tick. No se aprobó una afirmación de identidad perfecta de todos los ticks. Fuentes, compilación privada y calibración están en `emulator/` y `host-profiler-smoke-r2.json`.

- **FE:** la traza controlada de dos arranques tiene 16 entradas GDI identificadas, ocho por arranque; una repetición independiente da lo mismo. La mejor oportunidad condicional suma 127,93 ciclos del modelo en los dos arranques, unos 3,20 microsegundos a 40 MHz; aproximadamente 63,96 ciclos por arranque. Las fases observadas de texto, fuentes y cursor no ejecutan ese analizador.
- **Me:** el primer arranque no ejecuta el analizador elegible; tras escribir cuatro valores DPI privados como REG_SZ `96`, el siguiente lo ejecuta ocho veces. La repetición vuelve a dar ocho. Oportunidad condicional: 63,96 ciclos, aproximadamente 1,60 microsegundos en esa traza. Valores y marcadores solo existen en las copias de prueba.
- **DIBENG en FE y Me:** los perfiles DIB directos cuentan siete entradas identificadas en 2194h y ninguna en OR; las siete toman el camino que omite OR. Sin embargo, las ocho transferencias de 32 bits devuelven fallo: **esa fase se excluye de la ponderación de rendimiento válido**. Su proyección solo diagnóstica sería unos 14,08 ciclos para el bloque de 29 bytes; no acredita gráficos correctos más rápidos. En DIB8, fuentes y cursor, después de cargar el módulo y sin errores de API, los contadores de 09C3h y 2194h son cero. Esto solo describe VGA estándar y esta carga; un controlador basado en DIBENG podría tener frecuencias diferentes.
- **SE:** las secuencias USE16 idénticas tienen sus mediciones de CPU completas; falta el disco instalado. No se sustituyen sus frecuencias por las de FE o Me.

Los primeros dos intentos basados en CreateDIBSection quedan detenidos en ambas copias privadas. SetDIBitsToDevice permite completar las cargas, con el fallo de 32 bits indicado. No se atribuye su causa a la ISO activa sin una prueba independiente con el emulador/instalación original. Ningún perfil de referencia mide una aceleración de Windows parcheado. Las proyecciones multiplican entradas observadas por el delta de la microsecuencia, sujetas a que el bloque termine y se pueda integrar; no se descuentan ficticiamente costes de excepciones o inicialización.

## Asignación de recursos y prioridad de auxiliares

El modelo entero binario maximiza ciclos medidos ponderados por frecuencia; después desempata en el orden pedido **XADD, CMPXCHG, BSWAP** y minimiza espacio ocupado. Impone exclusión de ventanas, propiedad por módulo/segmento, tamaño contiguo, ubicaciones sin solapamiento y puertas de demostración/frecuencia. Excluye datos desconocidos. Superó ocho pruebas de restricciones y 48 comparaciones con enumeración exhaustiva. El modelo concreto está en [resource-model.smt2](resource-model.smt2).

Hay **609 bytes anteriormente certificados en 63 regiones pequeñas**: 192 en 1394BUS y 11 en ACPI por sistema. La certificación solo cubre las arenas generadas y los hashes exactos registrados. No constituyen una cueva única ni pueden prestarse a DIBENG/GDI. Ningún ahorro aritmético o booleano propuesto cuenta todavía como espacio certificado. El óptimo con las restricciones actuales selecciona cero cambios desplegables; esto no significa haber agotado todas las optimizaciones posibles.

Las tres reintegraciones XADD de WBEMCOMN y tres CAS de ACPI ya pertenecen a R6 y no se vuelven a contar. La revisión nueva identifica **seis posibles cargas CMPXCHG de tamaño exacto en Me: cuatro en KS.SYS y dos en NIC1394.SYS**. Cada una reinvierte un byte en el desplazamiento cero de la lectura MOV que ya existe, conservando dirección, segmento, anchura y orden de acceso. Otras cuatro cargas KS exceden presupuestos de 23/16 bytes. No se escribe ningún controlador: faltan propiedad de la inicialización, coste completo de desvío, frecuencias Ring0, contrato previo de RAM residente/IF y recuperación ante excepciones. BSWAP queda después; se conservan los auxiliares nativos/de fallo y el rechazo de fusiones que cruzan accesos a memoria sin demostrar equivalencia.

Bytes nuevos certificados recuperados/reutilizados: **0**. Auxiliares nuevos reintegrados: **0**. Trampolines nuevos eliminados: **0**. Reducción física o aumento medido del rendimiento de Windows atribuido a R10: **ninguno**. Se mantienen las exigencias funcionales, de atomicidad, COW, pila, aislamiento y selección de CPU del perfil Performance.

## Conservación y reproducción

[preservation-verification.json](preservation-verification.json) verifica las tres ISO R6e actuales, los dos HDD originales conservados, los catálogos R9 y los hashes del emulador/fuentes compartidos. R10 solo escribe copias privadas y sus evidencias. Las rutas nativas y los medios previos permanecen intactos. No se introduce trabajo con QEMU.

Bytes, cargador USE16, consultas Z3, programas, compilación privada y optimizador están en `source/`, `superopt/`, `catalogue/`, `USE16-timing/` y `windows-profiles/`. Las instrucciones de reproducción están en [RUNBOOK.md](RUNBOOK.md). Los discos privados anteriores pueden reconstruirse con las fuentes de preparación y los HDD originales; los registros de limpieza indican qué copias se eliminaron.

Para regenerar exactamente una ISO capturada anteriormente, se conserva la [guía de recuperación](../recovery-20261203/README-ES.md) y `../recovery-20261203/recover_iso.py`. Su almacén deduplicado contiene los datos y metadatos de 31 versiones. No existe una ISO R10 adicional que regenerar; los candidatos sin validar no deben superponerse silenciosamente a los medios activos.

## Referencias primarias de ciclos

La [tabla LEA del manual 80386](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm) indica dos ciclos de ejecución y explica las anchuras mixtas. La [referencia IMUL](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm) describe sus tiempos variables; la [tabla MOV](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOV.htm) distingue familias de codificación. Son costes nominales distintos de medir prefijos, lectura de instrucciones, SIB y saltos completos. Los ahorros numéricos de esta revisión provienen del intérprete de 86Box fijado por hash; no son mediciones de un AMD/Intel físico.
'''
(O/'README-EN.md').write_text(en,encoding='utf-8');(O/'README-ES.md').write_text(es,encoding='utf-8')
print('English and Spanish reports written',flush=True)
