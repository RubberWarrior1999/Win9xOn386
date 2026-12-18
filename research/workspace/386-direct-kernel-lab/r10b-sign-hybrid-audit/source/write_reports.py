from lab import *
import collections
pareto=json.loads((O/'Pareto-DIBENG-09C3.json').read_text())
rows=pareto['alternatives'];compact,fast=rows
cpus={'386':'AMD Am386 DX-40','dx2':'Intel 486DX2-66','dx4':'Intel DX4-100','am5x86':'AMD Am5x86-133','am5x86_160':'AMD Am5x86-160'}
table='| CPU | IMUL -6 | ADD+LEA |\n|---|---:|---:|\n'+''.join(f"| {label} | {compact['measurements'][cpu]['approx_86Box_interpreter_cycles_saved']:.3f} | {fast['measurements'][cpu]['approx_86Box_interpreter_cycles_saved']:.3f} |\n" for cpu,label in cpus.items())
hy=[]
for cpu in cpus:
    j=json.loads((O/'hybrid-timing-r2'/cpu/'results.json').read_text())
    for t in j['tests']:hy.append({'cpu':cpu,'name':t['name'],'old':t['old_bytes'],'new':t['new_bytes'],'cycles_saved':t['approx_interpreter_cycles_saved_per_call']})
assert len(hy)==30 and all(r['cycles_saved']<0 for r in hy)
save('hybrid-measurement-summary.json',{'valid_comparisons':hy,'all_thirty_alternatives_slower':True,'scope':'Four actual USE16 arithmetic windows and two synthesis fixtures. No Windows throughput claim. Other unmeasured locally equivalent proposals remain unranked.'})
save('allocation-status.json',{'new_gross_bytes_recovered':2,'new_certified_reusable_bytes':0,'helpers_reintegrated':0,'trampolines_removed':0,'priority':['XADD','CMPXCHG','BSWAP'],'Pareto_retained':[r['id'] for r in rows],'frequency_of_09C3_under_confirmed_successful_Cirrus_workload':None,'weighted_Windows_benefit':None,'native_profiles_or_reference_ISOs_changed':False,'reason':'Unqualified or failed graphical workloads cannot supply a frequency. NE bytes in DIBENG cannot be spent in PE modules KS/NIC1394. No non-overlapping certified layout for the recovered two bytes is established.'})
common='''
Original USE16: `F7 D8 6B C0 06 03 F0` (7 bytes).
Compact: `6B C0 FA 03 F0` (5 bytes).
Fast: `F7 D8 01 C0 67 8D 04 40 03 F0` (10 bytes).

```
NEG AX                  IMUL AX,AX,-6        NEG AX
IMUL AX,AX,6            ADD SI,AX            ADD AX,AX
ADD SI,AX                                   LEA AX,[EAX+EAX*2]
                                            ADD SI,AX
```
'''
es='''# R10b — signos, híbridos, NMI y Cirrus

Esta revisión es investigación privada para 98 FE, 98 SE y Me. No se ha creado ni promovido una ISO nueva. Se conservan la línea estricta, las ISO R6e y los binarios de referencia. Las pruebas se ejecutan sin ventanas visibles. No existe un disco instalado de SE: no se inventan frecuencias de Windows para ese sistema.

## Frente de Pareto: DIBENG.DLL, segmento 1:09C3
'''+common+'''
Se conservan las dos alternativas no dominadas: menor tamaño con IMUL -6 y menor coste medido con ADD+LEA. Z3 demuestra equivalencia de los ocho registros completos y CF/PF/AF/ZF/SF/OF finales para la compacta, sin restricciones sobre los operandos ni los bits superiores. ADD SI,AX produce las banderas finales y elimina la dependencia de las banderas intermedias de NEG/IMUL. Se verificaron 1024 pares independientes con Unicorn USE16, incluyendo AX=8000h. No se exige equivalencia TF/#DB intermedia en Performance.

Ahorro aproximado por ejecución, en ciclos del intérprete de 86Box, con PIT y CS.D=0 real:

'''+table+'''
Son 16 muestras alternadas AB/BA de 1000 llamadas por alternativa. No son mediciones de hardware físico ni porcentajes de aceleración de Windows. Las cifras de Am5x86-160 muestran cuantización del PIT. Los ciclos de Intel se mantienen separados: el manual documenta NEG registro=2, ADD registro=2 e IMUL con inmediato8=9–14 con terminación anticipada. No se usa esa tabla como sustituto de medir la secuencia completa ni se omite el coste de 67h/SIB.

**Integración pendiente:** los 2 bytes ahorrados son brutos, no espacio reutilizable certificado. La compacta mueve ADD de09C8 a09C6 y termina en09C8; escribir sólo cinco bytes dejaría el ADD original en09C8 y lo ejecutaría de nuevo. Faltan el cierre de entradas indirectas, la disposición del bloque completo y la recuperación de excepciones de lectura del código. El multiplicador6 no solapa campos de fixup NE en las dos versiones fuente; se comprobaron las anchuras completas de los campos. Los perfiles nativos siguen intactos.

## Generalización y costes USE16

El inventario preservado comprende 5498 módulos por hash, 465852 coincidencias de multiplicación desensambladas y 73840 IMUL de registro con inmediato. No todas son instrucciones alcanzables demostradas. Se localizaron 96 ventanas de signo (36 NEG antes,22 después,38 productos consecutivos). El pase acotado obtuvo 42 alternativas locales UNSAT en NE (5 de fusión de signo y37 híbridas) y36 en el pase incremental PE32. Son alternativas, no78 parches integrados ni78 funciones únicas. El pase PE agotó350 consultas; no es una auditoría terminada de todos los binarios.

El generador busca IMUL+LEA, dos LEA, desplazamientos y descomposiciones k=a*b+c usando los multiplicadores encontrados, con codificación real según USE16/USE32. Incluye costes de tamaño de66h/67h y no supone registros auxiliares libres. Las pruebas completas rechazan registros o flags distintos, aunque el producto final aislado coincida. No se sustituyen productos de doble anchura sin equivalencia completa.

Se midieron cuatro ventanas USE16 y dos ejemplos metodológicos híbridos en los cinco perfiles: **las30 comparaciones corregidas resultaron más lentas**. No se integran. El primer intento de medición se conserva pero se excluye: utilizaba EDI como contador aunque algunas secuencias modificaban DI, y no reinicializaba ECX/EDX. La repetición usa contador en RAM privada y reinicia los siete registros no ESP y las banderas en cada iteración. Las mediciones obligatorias de la compacta y ADD+LEA no dependían de ese error.

## Los seis CMPXCHG de Windows Me

KS.SYS: RVA35F6/361A (LOCK SUB),4377/4397 (LOCK ADD). NIC1394.SYS:657A (LOCK OR),65A1 (LOCK AND). `kernel-contracts.json` conserva bytes completos, entradas/salidas, relocalizaciones y720 casos normales comparados entre el bucle original, el auxiliar R4 y el candidato, con todos los GPR, flags,IF,pila viva y destino. No constituye una demostración completa de concurrencia, COW o recuperación de fallos.

Los16 contraejemplos obtenidos al inyectar un escritor externo son **un modelo adversarial genérico**. No ejecutan un manejador NMI real de Me. Cuatro cambian también el operando de KS y producen diferencias en memoria final; otros sólo muestran registros distintos que requieren análisis de vivacidad posterior. No se afirma que esas escrituras sean alcanzables en Windows Me. CLI no bloquea NMI; reintentar por sí solo tampoco prueba atomicidad.

La investigación de las rutas reales no encontró importación de registro NMI en los dos PE ni llamada INT20 en los límites alcanzables del análisis directo. Se inventariaron52 llamadas de registro/inicialización/sincronización en KS y6 en NIC, principalmente interfaces WDM/NDIS, DPC, temporizadores y trabajo diferido. NTKERN de Me no contiene los nombres KeRegisterNmiCallback/KeDeregisterNmiCallback; esto es evidencia de nombres, no prueba de ausencia de interfaces privadas u ordinales. El cierre de las entradas indirectas de los seis bucles sigue abierto; no se atribuye una función por proximidad a un export.

El contrato histórico del DDK VMM distingue el manejador NMI crudo del evento diferido y restringe el primero a datos locales bloqueados, sin llamadas a servicios. No autoriza inferir un escritor sobre estructuras WDM ajenas. **No se ha identificado un escritor NMI real sobre las seis ubicaciones.** Tampoco se ha probado exhaustivamente su ausencia en todas las cadenas VxD, depuradores, controladores ajenos o DMA. Los candidatos continúan pendientes por contratos de objetos/memoria, inicialización, IF y excepciones; no se rechazan por un escritor NMI de Me supuestamente demostrado.

## Cirrus y validez de las frecuencias

`cirrus-pair/preparation.json` y `mode8-pair/preparation.json` certifican discos inicialmente idénticos entre Am386 DX-40 y Cx486DLC a40MHz en la misma placa ISA, RAM, ROM y CL-GD5422. El segundo par solicita640x480x8 mediante EnumDisplaySettingsA/ChangeDisplaySettingsA tras la instalación compatible mediante SetupAPI. Los primeros ensayos no idénticos se conservan como exploración, no como comparación causal de CPU. El ensayo forzado con dos procesos sobre el mismo disco fue invalidado explícitamente y no se usa.

La instalación SetupAPI previa devolvió éxito, pero GetDeviceCaps dio BITSPIXEL=1 y PLANES=4: **640x480x4**, no8bpp. La configuración y la presencia de Cirrus no prueban que sea el controlador activo. `display-watchpoints.json` define entradas de Cirrus, VGA y los tres sitios DIBENG, con máscaras de fixups y validación posterior de al menos32 bytes no reubicados. Cero coincidencias calificadas no demuestra que el módulo esté ausente.

`cirrus-pair/*/trace-results.json`, `mode8-pair/*/trace-results.json` y las capturas contienen la evidencia de excepciones. El registrador conserva las primeras128 ubicaciones distintas de #UD/#GP/#DF y el #PF dirigido a14F9, con ocho estados de instrucciones previas; los desbordamientos se declaran. No es una traza completa de todas las instrucciones ni de todos los #PF. Las diferencias de arranque deben distinguirse de una primera divergencia causal dentro del controlador. Véase `Cirrus-findings.json` para el estado final de controles y conclusiones, sin convertir un log truncado en una demostración exhaustiva.

Hasta acreditar controlador activo, profundidad, llamadas exitosas y ejecución DIBENG real, la frecuencia ponderable de09C3 es **desconocida**. Las ocho transferencias16bpp que fallaron en los ensayos VGA, los contadores sin correspondencia y los controles Cx486DLC no se convierten en beneficio del Am386. No se publica mejora global de Windows.

## Vetos y espacio

Se incorporó el veto de finalidad diagnóstica: una sustitución nominalmente UNSAT puede borrar la detección de un MUL defectuoso. La prueba de inyección se conserva en `veto-regressions.json`; es una reproducción metodológica de v56, no una rutina atribuida falsamente a Win9x. El análisis NE trata constantes reubicadas como desconocidas salvo vínculo/proveedor certificado. KRNL386 ordinal114=8 se verificó en los tres sistemas; no se asume AH=0 por los bytes sin cargar. No aparecieron casos del ejemplo concreto MOV AH,0 reubicado en las946 cachés revisadas. Los29871 contextos próximos a fixups y213 próximos a diagnóstico del inventario son vetos conservadores para revisión, no incidencias confirmadas.

No hay bytes nuevos reutilizables certificados, auxiliares reintegrados ni trampolines eliminados en R10b. Se mantiene XADD→CMPXCHG→BSWAP para la asignación posterior. El espacio de DIBENG NE no puede asignarse a KS/NIC PE. No se emplean frecuencias desconocidas como ceros ni como aprobaciones.

## Evidencia y reproducción

- `compact-proof.json`, `Pareto-DIBENG-09C3.json`: bytes, límites, demostración y cinco perfiles.
- `discovery.json`, `arithmetic-search.json`, `PE-hybrid-search.json`: inventario, propuestas, SMT, rechazos y alcance.
- `USE16-timing/*/results.json`, `hybrid-timing-r2/*/results.json`: PIT válido; `hybrid-timing/INVALID-MEASUREMENTS.json` excluye el intento defectuoso.
- `NMI-reachability.json`, `driver-writer-paths.json`, `kernel-contracts.json`: separación de evidencia real y modelo adversarial.
- `Cirrus-findings.json`, subcarpetas de pruebas y controles: discos iniciales, excepciones, capturas y aptitud de las frecuencias.
- `FINAL-VERIFICATION.json`: hashes de las tres ISO R6e, los dos HDD fuente y referencias R10.

Los scripts están en `source/`; requieren los paquetes preservados y rutas locales indicadas en `lab.py`. `compact_proof.py`, `veto_regressions.py`, `nmi_reachability.py` y `driver_writer_paths.py` regeneran pruebas locales. Los medidores rechazan sobrescribir resultados existentes; utilice una carpeta de revisión nueva y adapte O en una copia del código. Los lanzadores usan QT_QPA_PLATFORM=offscreen y CREATE_NO_WINDOW. Nunca ejecute dos instancias contra el mismo disco.

R10b no contiene una ISO modificada que regenerar. Para recuperar una R6e exactamente, use el almacén preservado sin reconstruir los CAB: `python recovery-20261203/recover_iso.py list --system 98fe` (o98se/me), después `restore --release <id exacto de la lista> --output <ruta nueva.iso>` y `verify --release <id>`. El restaurador conserva extents y metadata de arranque y comprueba el SHA256; no escriba sobre las ISO de referencia. Mantenga el almacén de blobs y layouts junto al script.

Fuentes primarias: [Intel IMUL](https://www.scs.stanford.edu/05au-cs240c/lab/i386/IMUL.htm), [NEG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/NEG.htm), [ADD](https://www.scs.stanford.edu/05au-cs240c/lab/i386/ADD.htm), [DDK VMM: NMI](https://www.pcjs.org/documents/books/mspl13/win/w3ddkvxd/), INF y binarios originales identificados por hash en los informes. El DDK histórico establece el contrato; no reemplaza la validación de la implementación Me.
'''
(O/'REPORT-ES.md').write_text(es,encoding='utf-8')
en='''# R10b — sign fusion, hybrids, NMI reachability and Cirrus

Research-only revision for Windows98FE,98SE and Me. No new OS binary or ISO has been promoted. Strict references, R6e ISOs and original CPU routes remain intact. All emulator tests are hidden. There is no installed SE HDD; no SE Windows frequency is fabricated.

## Retained Pareto frontier — DIBENG.DLL segment1:09C3
'''+common+'''
Both nondominated Performance alternatives are retained: compact IMUL -6 and faster ADD+LEA. Z3 proves all eight complete GPR parents and final CF/PF/AF/ZF/SF/OF for the compact sequence without operand assumptions. The final ADD determines the observable arithmetic flags. 1024 independent Unicorn USE16 pairs, including AX=8000h, passed. Performance permits different intermediate stepping events.

Measured approximate 86Box-interpreter cycles saved per invocation:

'''+table+'''
Native protected USE16, CS.D=0, exact encodings,16 alternating AB/BA samples of1000 calls. PIT quantization explains the small Am5x86-160 discrepancy. These are model measurements, not physical-hardware or Windows throughput improvements. Intel separately documents register NEG=2, register ADD=2, immediate8 IMUL=9–14 with early-out. Prefix/SIB and whole-sequence costs must still be measured.

The two saved bytes are gross savings, not certified usable space. Compact code moves ADD from09C8 to09C6 and ends at09C8: merely writing five bytes leaves the original ADD at09C8 and executes it twice. Whole-block layout, indirect entries, fixups and instruction-fetch/fault recovery must be closed before integration. Full NE fixup field spans do not overlap the source window in either DIBENG version. Native routes remain unchanged.

## Bounded arithmetic discovery

The preserved decoded inventory contains5498 hash-distinct modules,465852 multiplication matches and73840 register/immediate IMUL matches; matches are not all proven reachable instructions. There are96 sign windows:36 NEG-before,22 NEG-after and38 consecutive constant products. The bounded NE pass proved42 local alternatives (5 sign,37 hybrid); the incremental PE32 pass proved36 alternatives before its350-query budget. These are proposals, not78 integrated sites or distinct functions. Indirect-entry closure remains open.

The generator covers actual coefficients, IMUL+LEA, two LEAs, shifts and k=a*b+c decompositions with actual USE16/USE32 encodings, including66h/67h bytes, full-register preservation and no assumed scratch registers. Full proofs reject flag or preserved-register differences. Double-width multiplication is not silently narrowed.

Four real USE16 windows and two methodological synthesis fixtures were measured across five CPU profiles. **All30 corrected comparisons were slower.** No hybrid is integrated. The first timing attempt is retained but excluded: some bodies modified the EDI loop counter and observed uninitialized ECX/EDX. The replacement uses a private RAM counter and resets all seven non-stack GPRs and input flags each iteration. The compact/ADD+LEA priority timings were not affected.

## Six Me CMPXCHG contracts

KS.SYS RVAs35F6/361A→LOCK SUB,4377/4397→LOCK ADD; NIC1394.SYS657A→LOCK OR,65A1→LOCK AND. `kernel-contracts.json` records all bytes, continuations, relocations and720 normal cases comparing original loop, existing R4 helper and proposed inline code, including GPRs, flags,IF,live stack and target. This is not a complete concurrency,COW or fault-recovery proof.

The16 injected external-writer counterexamples are **generic adversarial models, not executed Windows Me NMI paths**. Four also mutate a KS operand and change final target memory; other cases change registers whose continuation liveness needs separate checking. CLI does not mask NMI, and retry alone does not prove atomicity.

The actual PE investigation found no named NMI-registration import and no rooted INT20 service call in either module. It catalogued52 relevant registration/initialization/synchronization import calls in KS and6 in NIC, using ordinary WDM/NDIS,DPC,timer and deferred-work interfaces. Me NTKERN has no byte occurrence of the modern KeRegisterNmiCallback/KeDeregisterNmiCallback names. This is name evidence only; ordinal/private/dynamic interfaces are not ruled out. Direct entry/export predecessor analysis did not close the six loops' indirect callback entries. A nearby export is not assigned as a function owner.

The historical Microsoft VMM DDK separates raw NMI handlers from deferred NMI events and restricts raw handlers to local locked VxD data without VMM-service calls. It does not establish a supported raw-NMI writer into unrelated WDM objects. **No actual raw-NMI writer to the six locations was identified.** Exhaustive absence across every installed VxD chain, debugger, third-party driver, alias and DMA path is not proved. The candidates remain pending memory/object, initialization,IF and exception contracts; they are not rejected on the false claim that a stock Me NMI writer has been demonstrated.

## Cirrus and admissible frequencies

`cirrus-pair/preparation.json` and `mode8-pair/preparation.json` certify initially identical disks for Am386DX40 and Cx486DLC40 on the same ISA386 motherboard, memory, ROM and GD5422 ISA. The API pair explicitly requests640x480x8 after SetupAPI installation. Earlier unequal-state exploratory trials are not causal CPU comparisons; the accidental two-process/same-disk forced trial is explicitly invalidated.

The previous successful SetupAPI call still produced BITSPIXEL=1 and PLANES=4:640x480x4. Installation/configuration is not proof of an active Cirrus path. Watchpoints cover actual Cirrus,VGA and DIBENG entries, mask NE fixups and require at least32 matching live non-fixup bytes. No qualified bucket does not prove module absence.

Ordered exception files retain the first128 distinct #UD/#GP/#DF locations and targeted14F9 #PF with eight preceding instruction/GPR snapshots; overflow is reported. They are not complete instruction or page-fault traces. Early CPU-probe differences must not be called the first causal driver divergence. `Cirrus-findings.json` records final controls and limitations; no truncated trace is treated as exhaustive proof.

Until active driver, depth, successful operations and effective DIBENG execution are established,09C3's weighting frequency remains **unknown**. Failed16bpp VGA transfers, unqualified buckets and Cx486DLC controls do not become Am386 benefit estimates. No measured Windows speedup is claimed.

## Vetoes and byte allocation

A diagnostic-purpose regression shows that a nominally UNSAT constant fold can erase detection of a faulty MUL. The injected-failure fixture is ported from v56 methodology, not falsely attributed to Win9x. Relocated NE constants stay unknown unless provider/binding/addend are certified; KRNL386 ordinal114=8 was checked for all three systems. No raw MOV AH,0 byte-fixup example was found in946 caches. The29871 nearby-fixup contexts and213 nearby-diagnostic contexts are conservative review vetoes, not confirmed faults.

R10b adds zero certified reusable bytes, zero helper reintegrations and zero removed trampolines. Allocation priority remains XADD,CMPXCHG,BSWAP. DIBENG NE space cannot fund KS/NIC PE changes. Unknown frequencies are neither zero measurements nor approvals.

## Reproduction and recovery

The Spanish report supplies the complete evidence index. Scripts are under `source/`; `lab.py` identifies preserved tools and paths. `compact_proof.py`, `veto_regressions.py`, `nmi_reachability.py` and `driver_writer_paths.py` regenerate local evidence. Timing scripts refuse to overwrite completed results: use a new revision directory and adjust O in a copied script set. Launchers use QT_QPA_PLATFORM=offscreen and CREATE_NO_WINDOW. Never share an HDD between concurrent emulator instances.

R10b has no modified ISO to regenerate. Recover an exact R6e through the preserved store: `python recovery-20261203/recover_iso.py list --system 98fe` (or98se/me), then `restore --release <exact listed id> --output <new.iso>` and `verify --release <id>`. Keep blobs/layouts with the script and do not overwrite reference media. Recovery restores original extents and boot metadata and verifies SHA256 without rebuilding CAB chains. `FINAL-VERIFICATION.json` records unchanged media and reference hashes.

Primary references: [Intel IMUL](https://www.scs.stanford.edu/05au-cs240c/lab/i386/IMUL.htm), [NEG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/NEG.htm), [ADD](https://www.scs.stanford.edu/05au-cs240c/lab/i386/ADD.htm), [Microsoft VMM NMI DDK](https://www.pcjs.org/documents/books/mspl13/win/w3ddkvxd/), hash-identified stock INF and binaries. The historical DDK contract is not a substitute for proving Me implementation reachability.
'''
(O/'REPORT-EN.md').write_text(en,encoding='utf-8')
print('Wrote bilingual R10b research reports; no production binaries or ISO changed.',flush=True)
