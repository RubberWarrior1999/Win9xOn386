"""English/Spanish research reports generated from recorded evidence."""
from pathlib import Path
import json
R=Path(r'C:\Users\user\Downloads\386-direct-kernel-lab/r9-maximum-performance');C=R/'catalog'
def load(p):return json.loads(p.read_text())
def main():
 data=load(C/'candidates.json');measure=load(C/'measurements.json');automatic=[x for x in measure if x['kind']=='automatic synthesis fixture'];names=list(dict.fromkeys(x['name']for x in automatic));cpus=['386','dx2','dx4','am5x86','am5x86_160'];lookup={(x['name'],x['CPU']):x for x in automatic}
 table='| Sequence | Bytes before → after including common wrapper | Am386 40 | DX2 66 | DX4 100 | Am5x86 133 | Am5x86 160 |\n|---|---:|---:|---:|---:|---:|---:|\n'
 for name in names:
  x=lookup[name,'386'];table+='| '+name+f" | {x['original_bytes']} → {x['alternative_bytes']} | "+' | '.join(f"{lookup[name,cpu]['interpreter_cycles_saved_per_call']:.3f}"for cpu in cpus)+' |\n'
 counts=data['summary']['counts'];stagecounts=data['summary']['progressive_module_summary']['counts'];reclass=load(R/'reclassification-final.json');profiles=load(R/'policy-with-160.json')['CPU_profiles'];build=load(R/'component-build.json');measurement_count=data['summary']['measured_records']
 en=f'''# Windows 9x maximum performance research R9

This revision implements a separate experimental superoptimization toolchain for Windows 98 FE, Windows 98 SE and Windows Me. The earlier ISO images, installed disks and strict research revisions remain unchanged. **No new optimization from R9 has been integrated into a Windows binary or ISO. The experimental line is not promoted.**

## Acceptance policy

The maximum performance line may change instruction counts, sizes, internal addresses and old TF/#DB event sequences. Debuggers must still work on the modified code. The strict line remains available as a reference.

Functional behavior, live registers and flags, stack ABI, atomicity, concurrency, memory order, permissions, COW, exception recovery and ring isolation remain mandatory. A proof at the end of a register-only window is insufficient to certify every instruction-fetch fault, handler, unwind record or incoming edge. Unknown preconditions and solver timeouts never authorize integration.

The policy is recorded in `policy-with-160.json`; `acceptance-tests.json` contains 14 acceptance regressions. Profiles remain separate for Am386 DX-40, Intel 486DX2-66, Intel DX4-100 and AMD Am5x86 at 133 and independently verified 160 MHz. The original path for higher CPUs remains the reference; this research does not insert per-operation CPU selectors.

## General synthesis implemented

`source/full_ssa.py` models 8/16/32-bit partial registers in complete 32-bit parents and complete 16/32/64-bit products for one-operand MUL/IMUL. It models MOV, MOVZX, MOVSX, LEA, arithmetic, comparisons, logical operations, shifts, rotations and SHLD/SHRD, with conservative undefined data and flag variables. A low-half result is never substituted for a live double-width product. ESP remains fully observable even when other observations are masked.

Operand memory accesses, segment/control/debug-register changes and uncertified LOCK/REP/repeated-size prefixes are barriers. Removing such an operation is not modelled as a no-op. This pass searches register computations; it is not a memory or atomic-operation superoptimizer.

`source/beam_superopt.py` implements bounded instruction-grammar enumeration, beam search and dynamic state deduplication. Sample vectors prioritize candidates but never prove them. It combines SIB scales, native arithmetic and logical encodings, signed binary addition/subtraction chains, affine decomposition, propagated constants and unchanged prefixes/suffixes. Shift-derived masks are generated from the actual operand width and count. A data-only Pareto screen cannot discard candidates that retain a required flag-producing suffix.

The accumulator grammar is deliberately bounded: it does not enumerate every possible x86 program or arbitrary multi-output register allocation. Prefix/suffix preservation and continuation liveness expose some multiple-register cases; unsupported or budget-limited cases remain retained. No claim of exhaustive superoptimization is made.

Windows of 3–5 instructions are investigated first, followed conditionally by 6–8, 9–16 and manageable complete basic blocks up to 24 instructions. Per-window, proof and module budgets are in `superopt/budgets.json`. Small searches use a beam of 32 and at most 25,000 expansions; module search budgets are 45 seconds. Larger searches require an earlier local equivalence and static evidence of potential benefit. These bounds explain coverage; budget exhaustion is not a safety result.

Z3 checks satisfiable preconditions first, then searches for a counterexample to full or explicitly live-masked state equality. Only UNSAT is a local proof. The normalized SMT cache includes preconditions and observations; fresh undefined symbols and generated let names are alpha-normalized without merging independent variables. Permanent counterexamples, initial flags and undefined choices are saved and replayed. SAT/UNKNOWN remain rejections or unresolved results. A 262,144-byte SMT limit prevents pathological queries from becoming approvals.

Continuation liveness distinguishes full and partial overwrites, flag reads, preserved CF across INC/DEC and undefined AF from logical operations. Every relaxation stores the following instruction witness. Correct fetch residency or exception recovery through that witness remains an independent integration requirement.

## Real module coverage and actual findings

The representative main-media corpus contains 13 distinct module hashes across VGA.DRV, DIBENG.DLL, GDI32.DLL, GDI.EXE and MSVCRT.DLL in FE, SE and Me. Discovery examined supported register windows in those modules; the bounded search selected **{stagecounts['windows_small']} small windows, {stagecounts['windows_medium']} medium windows and {stagecounts['windows_large']} large windows**. {stagecounts.get('not_explored_without_small_window_equivalence',0)} larger stages were withheld for lack of a smaller proof; {stagecounts.get('module_budget_exhausted',0)} stage records report module budget exhaustion. This is not a scan of every driver and component under the new general grammar.

The recorded searches returned **{counts.get('solver_unsat',0)} UNSAT results, {counts.get('solver_sat',0)} SAT results and {counts.get('solver_unknown',0)} UNKNOWN**. Duplicate cost-guided searches reduce to **{counts['unique_candidates']} distinct alternatives, including {counts['unique_local_unsat_candidates']} with a local UNSAT proof**. These include redundant or larger equivalent programs, not accepted optimizations. Two alternatives, in the two DIBENG module hashes, reduce size with a tied estimated execution sum. Small differences of a few thousandths of a cycle are rejected as ranking noise. **There are zero approved Windows integrations and no measured Windows speedup.**The concrete DIBENG candidate appears at segment 3 offset 0x2194 in the FE/SE hash and in the Me hash. Original USE16 instructions: MOV ESI,EAX; AND ESI,0xE0000000; CMP ESI,0xC0000000. Alternative: MOV ESI,0xE0000000; AND ESI,EAX; the same CMP. The byte sequences are `668bf0 6681e6000000e0 6681fe000000c0` and `66be000000e0 6621c6 6681fe000000c0`, respectively: **17 → 16 bytes**. Full-state Z3 and 256 independent native-USE16 machine comparisons pass. The CMP makes the final flags equivalent; intermediate ESI and instruction boundaries change.The actual bytes were measured in a protected USE16 code segment with D=0, base 0x10000 and a common far-call/operand-size32 RETF harness. The candidate itself gains no new calls, padding or selectors. The Am386 fixture improves from median 3,937 to 3,877 PIT ticks per 1,000 calls, approximately **2.011 model cycles per call**. DX2, DX4 and both Am5x86 profiles tie, so their original paths remain preferred for performance. Documented 80386 MOV+AND+CMP execution sums tie at six clocks; this model gain arises outside that bare execution sum. Windows indirect/shared entries, relocations, instruction-fetch exception recovery and installed-system performance remain pending. **The proposed byte is not yet reclaimed from a Windows module.**

No execution-frequency trace was obtained inside Windows. The priority score is explicitly static, not a CPU profile. The per-CPU front therefore contains estimates and null measurements, not a definitive production choice. USE16 formal analysis does not become a USE16 timing measurement merely because similar bytes execute in a USE32 fixture.

`catalog/source-evidence-index.json` records actual strong per-module locations for legacy shapes in these priority modules. The first global shape example is not assumed to be confirmed code. Even a strong entry/direct-flow boundary does not prove complete indirect-entry closure. Windows NT modules such as WIN32K and NTDLL are not silently treated as Windows 9x targets.

The legacy catalogue was reconsidered without changing old evidence: 8,852 defined-flag endpoint proposals comprise 6,080 with the old debug veto removed, 1,037 awaiting undefined-flag liveness and 1,735 strict local reference candidates. They still require current full-state modelling and code/entry/fault certification. All **628 BSWAP intermediate operand-fault counterexamples** and the two withdrawn GLU flag-at-memory-fault cases remain rejected. Atomic XADD/CMPXCHG constraints are unchanged.

## Automatically synthesized controls and measured cost

Six generated fixtures exercise the search independently of literal Windows byte patterns. They are **test programs, not discovered Windows sites**. All six have at least one UNSAT alternative. The selected pairs passed 768 independent Unicorn full-GPR/arithmetic-flag comparisons on unconstrained randomized inputs. The broader SSA machine suite passed 1,792 states and 22,497 defined observations. Undefined flags are not silently asserted equal.

The table reports approximate **pinned 86Box interpreter cycles saved per complete call**, derived from PIT deltas. Positive means faster. Each variant has 16 samples of 1,000 calls in alternating AB/BA order, with identical input, call/RET and loop overhead. Interrupts are masked and paging disabled for timing. Every emulator window was hidden. The emulator executable is pinned to SHA256 `fe68700e270ef79b6618a9b74864220e03fdc38512c76dc6aa1be2f216d55516`.

{table}

The multiply-7 fixture retains the final CMP, which makes all arithmetic flags equivalent; dropping it is rejected. Its compact winning sequence is LEA EAX,[ESI+EBX*8]; SUB EAX,EBX; CMP EAX,16. The signed-binary multiple-input fixture has no measured gain and grows by one timed byte; it is not selected for an installed profile. The common EDX initialization and ECX-to-EAX result wrapper for that timing fixture are excluded from its unconstrained functional proof and included on both sides of its timing.

All exact bytes, sample arrays, CPU identity and choices are in `generated-timing-v2`. The earlier pre-noise-aware ranking measurements remain in `generated-timing`; they are not overwritten. The catalogue contains **{measurement_count} measurement rows**, including 28 empty-function instruction controls on each of five CPUs, whole-sequence encoding controls, two generations of automatic-fixture measurements, the independent 160 MHz component fixtures and five native-USE16 DIBENG comparisons.

The whole-sequence controls show why bytes alone are insufficient: replacing LEA+ADD with a shorter IMUL costs about 16 extra model cycles on the 386 and about 18 on the 486-class models. That control only compares GPR output; its flags differ and it is not an unconditional functional transformation. Five-byte and six-byte AND immediate forms tie in this fixture. ADD immediate length changes cost about two extra model cycles on the 386 in the tested layout. Individual measured costs are search guidance, not additive guarantees.

Intel documents register LEA and ADD execution entries as two clocks. IMUL uses multiplier-dependent early-out timing rather than a universal nine-clock cost. Those documented execution entries are distinct from prefix/decode/prefetch effects and from our emulator or Windows results. See the original [LEA](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm), [ADD](https://pdos.csail.mit.edu/6.828/2008/readings/i386/ADD.htm) and [IMUL](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm) manual entries. No physical Intel or AMD hardware was benchmarked.

Documented Intel 80386 execution sums below exclude prefixes, fetch/decode, common wrappers and call/RET overhead. They are a theoretical reference, not physical Am386 timings. Sources: [MOV](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOV.htm), [MOVZX](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOVZX.htm), [shifts](https://pdos.csail.mit.edu/6.828/2008/readings/i386/SAL.htm), [XOR](https://pdos.csail.mit.edu/6.828/2008/readings/i386/XOR.htm), [AND](https://pdos.csail.mit.edu/6.828/2008/readings/i386/AND.htm), [SUB](https://pdos.csail.mit.edu/6.828/2008/readings/i386/SUB.htm) and [CMP](https://pdos.csail.mit.edu/6.828/2008/readings/i386/CMP.htm).

| Fixture | Documented execution sum before | After | Theoretical saving |
|---|---:|---:|---:|
| multiply 7 plus add and final CMP | 9+2+2 = 13 | 2+2+2 = 6 | 7 |
| XOR cancellation with final CMP | 2+2+2+2 = 8 | 2+2 = 4 | 4 |
| partial register zero extension | 2+3 = 5 | 3 | 2 |
| word shifts and mask with final CMP | 2+3+3+2 = 10 | 2+2+2 = 6 | 4 |
| three LEAs to one | 2+2+2 = 6 | 2 | 4 |

## Exception experiments and space accounting

Five standalone immutable register components retain original, strict and maximum binaries with closed entry manifests. The initial four profiles passed 1,536 three-way GPR/flags/stack comparisons; the 160 MHz profile reuses identical code hashes and has independent PIT results. Maximum components occupy 19 code bytes versus 24 for strict components: **five component code bytes per profile**, zero physical RAM pages. These are not complete Windows modules.

The real-IDT hidden lab passed **60 paired cases** across the five CPUs: TF tracing, execution breakpoints, instruction-fetch page faults and a separately faulted RET stack page. It records GPRs, flags, DR6/DR7, CR2, error code and segment state. The new debug traces may contain fewer events. RET recovery and final state remain equivalent under the explicitly tested private handler contract. This does not certify Windows handlers, SEH, unwinding or all asynchronous observations.

`catalog/space-accounting.json` marks every Windows region as still reserved: **zero Windows bytes recovered/reused, zero helpers reintegrated, zero trampolines eliminated**. Savings from overlapping proposals cannot be summed or spent as free space. Future reuse remains BSWAP first, XADD second, CMPXCHG third; CMPXCHG8B and INVLPG come afterward. No pre-existing helper is consolidated without reference and frequent-path cost checks.

## Reproduction and promotion status

Use the existing local dependencies and preserved source files. Core checks are `source/test_full_ssa.py`, `source/test_liveness.py`, `source/test_proof_cache.py`, `source/test_generated_machine.py` and `source/verify_return_faults.py`. `source/module_superopt.py` is a resumable bounded scan; `source/generated_timing.py CPU` refuses to overwrite a completed measurement directory. Repetition requires a new output revision. `source/export_research.py` produces JSON and `catalog/author-csv.mjs` authors and round-trip verifies the CSV tables with Artifact Tool.

The JSON retains original and alternative bytes, source hashes, addresses, SSA, liveness witnesses, solver query hashes, preconditions, counterexamples, rejected candidates and per-CPU estimates. CSV supplies one candidate/CPU or measurement per row. `catalog/CATALOGUE.md` provides a readable candidate index. Source and evidence revisions remain available; no ISO key or unattended identity is introduced.

Installation, boot, desktop, applications, sustained stability, execution-frequency profiling, full Windows exception validation and reproducible Windows throughput comparisons remain **pending** for R9. No experimental Windows variant is promoted. The active R6e ISO hashes are verified separately in `active-ISO-unchanged.json`. Unmodified CABs are not described as newly rebuilt or revalidated by this revision.
'''
 es=f'''# Investigación de máximo rendimiento para Windows 9x R9

Esta revisión implementa una herramienta experimental de superoptimización independiente para Windows 98 FE, Windows 98 SE y Windows Me. Conserva las ISO, los discos instalados y las revisiones estrictas anteriores. **Ninguna optimización nueva de R9 se ha integrado en un binario de Windows ni en una ISO. La variante experimental no está promovida.**

## Criterio de aceptación

La línea de máximo rendimiento permite cambiar el número y tamaño de las instrucciones, las direcciones internas y la secuencia TF/#DB original. Los mecanismos de depuración deben funcionar sobre el código nuevo. Se conserva una línea estricta de referencia.

Siguen siendo obligatorios el comportamiento funcional, los registros y flags necesarios, la pila y la convención de llamada, la atomicidad, la concurrencia, el orden de memoria, los permisos, COW, la recuperación ante excepciones y el aislamiento entre anillos. La equivalencia al terminar una ventana de registros no demuestra por sí sola la recuperación de todos los fallos de lectura de instrucciones, los manejadores ni las entradas indirectas. Los timeouts y las precondiciones desconocidas no autorizan cambios.

`policy-with-160.json` registra este criterio y `acceptance-tests.json` contiene 14 regresiones de aceptación. Los perfiles son independientes: Am386 DX-40, Intel 486DX2-66, Intel DX4-100 y AMD Am5x86 a 133 y 160 MHz. Se verificó la frecuencia emulada de 160 MHz. Se conserva la referencia original para los procesadores superiores; esta investigación no añade selectores ejecutados por operación.

## Síntesis general implementada

`source/full_ssa.py` modela registros parciales de 8/16 bits dentro de sus registros completos de 32 bits y productos completos de 16/32/64 bits de MUL/IMUL con un operando. Incluye MOV, MOVZX, MOVSX, LEA, aritmética, comparaciones, lógica, desplazamientos, rotaciones y SHLD/SHRD. Representa de manera conservadora los datos y flags indefinidos. No elimina la mitad alta de un producto cuando sigue siendo observable. ESP siempre conserva una máscara completa.

Los accesos reales a memoria, los cambios de registros de segmento/control/depuración y los prefijos LOCK/REP o de tamaño repetidos sin certificar actúan como barreras. No se modelan como operaciones vacías. Esta pasada optimiza cálculos en registros; no pretende demostrar nuevas transformaciones atómicas o de memoria.

`source/beam_superopt.py` combina enumeración de una gramática de instrucciones, búsqueda en haz y deduplicación de estados. Los vectores de muestra orientan la búsqueda, pero no demuestran equivalencia. Genera escalas SIB, codificaciones aritméticas y lógicas, cadenas binarias con signo, descomposiciones afines, constantes propagadas y prefijos/sufijos de instrucciones conservados. Deriva máscaras de la anchura y del desplazamiento encontrados. Reserva verificaciones para alternativas que conservan las instrucciones necesarias para producir los flags finales.

La gramática del acumulador tiene límites explícitos: no enumera todos los programas x86 ni toda asignación posible de varios registros de salida. La conservación de prefijos/sufijos y la información de valores muertos permiten estudiar algunos casos adicionales. Los casos no soportados o fuera de presupuesto se conservan. No se declara agotada la superoptimización del sistema.

Primero se investigan ventanas de 3–5 instrucciones; después, condicionalmente, de 6–8, 9–16 y bloques completos manejables de hasta 24 instrucciones. `superopt/budgets.json` conserva los presupuestos. La búsqueda pequeña utiliza un haz de 32 y hasta 25.000 expansiones; cada módulo dispone de 45 segundos de búsqueda. Las fases mayores exigen una equivalencia local previa y potencial estático. Agotar un presupuesto no demuestra que un candidato sea seguro ni que no existan alternativas.

Z3 comprueba primero que las precondiciones sean satisfacibles y después busca una diferencia de estado completa o bajo máscaras explícitas. Solo UNSAT constituye una prueba local. La caché normalizada incluye precondiciones y observaciones; renombra variables indefinidas y nombres internos sin fusionar variables independientes. Guarda y reproduce contraejemplos, flags iniciales y elecciones indefinidas. SAT y UNKNOWN no se aprueban. Las consultas mayores de 262.144 bytes se detienen sin certificar el candidato.

El análisis de continuación distingue sobrescrituras completas y parciales, lecturas de flags, CF conservado por INC/DEC y AF indefinido de operaciones lógicas. Cada relajación guarda las instrucciones que la justifican. Todavía se necesita demostrar la residencia del código o la recuperación correcta ante excepciones hasta esas sobrescrituras.

## Cobertura y resultados en módulos reales

Se seleccionaron 13 hashes de módulos principales de VGA.DRV, DIBENG.DLL, GDI32.DLL, GDI.EXE y MSVCRT.DLL de FE, SE y Me. El descubrimiento examinó las ventanas soportadas y la búsqueda acotada seleccionó **39 ventanas pequeñas, 9 medianas y 1 grande**. {stagecounts.get('not_explored_without_small_window_equivalence',0)} fases mayores quedaron sin explorar por falta de una prueba pequeña previa; {stagecounts.get('module_budget_exhausted',0)} registros de fase agotaron el presupuesto del módulo. Esta gramática general todavía no se ha aplicado a todos los controladores y componentes.

Las búsquedas registraron **{counts.get('solver_unsat',0)} resultados UNSAT, {counts.get('solver_sat',0)} SAT y {counts.get('solver_unknown',0)} UNKNOWN**. Al quitar duplicados de las dos búsquedas orientadas por costes, quedan **{counts['unique_candidates']} alternativas distintas, {counts['unique_local_unsat_candidates']} con prueba local UNSAT**. Algunas simplemente añaden instrucciones redundantes o aumentan el tamaño: no son optimizaciones aceptadas. Dos alternativas de los dos hashes de DIBENG reducen el tamaño con empate en la suma estimada de ejecución. Se descartan como ruido diferencias de unas milésimas de ciclo. **No hay integraciones aprobadas ni una aceleración medida dentro de Windows.**El candidato concreto está en segmento 3, desplazamiento 0x2194, en el hash de FE/SE y en el de Me. Original USE16: MOV ESI,EAX; AND ESI,0xE0000000; CMP ESI,0xC0000000. Alternativa: MOV ESI,0xE0000000; AND ESI,EAX; el mismo CMP. Los bytes son `668bf0 6681e6000000e0 6681fe000000c0` y `66be000000e0 6621c6 6681fe000000c0`: **17 → 16 bytes**. Pasaron Z3 y 256 comparaciones independientes en USE16. CMP iguala los flags finales; cambian ESI intermedio y las fronteras internas.Se midieron esos bytes en un segmento protegido USE16 real, D=0 y base 0x10000, mediante un envoltorio común de llamada lejana y RETF con tamaño de operando de 32 bits. El candidato no añade llamadas, relleno ni selectores. En el Am386, la mediana pasó de 3.937 a 3.877 ticks PIT por 1.000 llamadas: aproximadamente **2,011 ciclos del modelo por llamada**. En DX2, DX4 y ambos Am5x86 hay empate, por lo que se prefiere conservar sus rutas originales para rendimiento. La suma documentada de ejecución MOV+AND+CMP empata en seis ciclos; el ahorro del modelo no procede de esa suma básica. Siguen pendientes entradas indirectas/compartidas, reubicaciones, recuperación de fallos de lectura de instrucciones y rendimiento dentro del sistema. **Ese byte propuesto aún no se ha recuperado de un módulo de Windows.**

No se obtuvo un perfil de frecuencia ejecutando Windows. La prioridad empleada es estática y se etiqueta como tal. Los frentes por CPU contienen estimaciones y mediciones pendientes, sin una elección definitiva para producción. Una prueba formal USE16 no se convierte en una medición USE16 por ejecutar bytes parecidos dentro de una prueba USE32.

`catalog/source-evidence-index.json` registra ubicaciones fuertes reales de cada módulo prioritario. No da por confirmada la primera coincidencia global de una forma. Una entrada o un recorrido directo conocido tampoco cierra todas las entradas indirectas. Los módulos de NT, como WIN32K y NTDLL, no se tratan como componentes de Windows 9x.

Se reconsideró el catálogo anterior conservando su evidencia: de 8.852 propuestas con equivalencia final de flags definidos, 6.080 pierden el veto de depuración anterior, 1.037 requieren analizar flags indefinidos y 1.735 continúan como referencia estricta local. Aún exigen el modelo completo actual y comprobaciones de código, entradas y excepciones. Se mantienen rechazados los **628 contraejemplos de BSWAP ante fallos intermedios de operandos** y los dos casos retirados de GLU cuyos flags eran observables antes de un fallo de memoria. No se relajan las exigencias atómicas de XADD/CMPXCHG.

## Controles sintetizados y rendimiento medido

Seis secuencias generadas comprueban la búsqueda sin depender de patrones literales de Windows. Son **programas de prueba, no sitios encontrados en Windows**. Las seis tienen al menos una alternativa UNSAT. Los pares seleccionados pasaron 768 comparaciones independientes con Unicorn de registros completos y flags aritméticos, utilizando entradas aleatorias sin las restricciones del microbenchmark. La batería general del modelo pasó 1.792 estados y 22.497 observaciones definidas. No se presupone igualdad entre flags indefinidos.

La tabla muestra aproximadamente los **ciclos ahorrados por llamada completa en el intérprete fijado de 86Box**, calculados a partir del PIT. Un número positivo indica una mejora. Cada variante tiene 16 muestras de 1.000 llamadas, alternando AB/BA, con los mismos datos y el mismo coste de llamada/retorno/bucle. Las interrupciones están desactivadas y la paginación deshabilitada durante estas mediciones. Todas las ventanas permanecieron ocultas. SHA256 del emulador: `fe68700e270ef79b6618a9b74864220e03fdc38512c76dc6aa1be2f216d55516`.

{table}

La prueba de multiplicación por 7 conserva el CMP final, que iguala los flags aritméticos; quitarlo se rechaza. Su alternativa compacta es LEA EAX,[ESI+EBX*8]; SUB EAX,EBX; CMP EAX,16. La prueba de cadena binaria con varios registros no obtuvo mejora y crece un byte: no se elige para un perfil instalado. Su inicialización común de EDX y la copia de ECX a EAX están incluidas en ambos tiempos y excluidas de la demostración funcional sin restricciones.

`generated-timing-v2` conserva los bytes, las muestras, la identidad de CPU y las alternativas seleccionadas. Los resultados anteriores a la corrección del ruido permanecen en `generated-timing`. El catálogo reúne **{measurement_count} filas de medición**: 28 formas de instrucciones frente a una función vacía en cada una de cinco CPU, controles de secuencias y codificaciones, dos generaciones de pruebas sintetizadas, las pruebas independientes del componente a 160 MHz y cinco comparaciones USE16 de DIBENG.

Los controles confirman que reducir bytes no basta: reemplazar LEA+ADD por una IMUL más corta añade unos 16 ciclos del modelo en el 386 y unos 18 en los modelos 486. Ese control compara solamente el resultado de registros; sus flags difieren y no constituye una transformación funcional incondicional. Las formas AND inmediato de cinco y seis bytes empatan en esa prueba. El cambio de tamaño de ADD inmediato añade unos dos ciclos en el 386 bajo la disposición probada. Los costes individuales sirven para orientar búsquedas, no como sumas garantizadas.

Intel documenta dos ciclos para las entradas de ejecución de LEA y ADD entre registros. IMUL tiene un coste dependiente del multiplicador, no nueve ciclos universales. Estas cifras documentadas se separan de los costes de prefijos/decodificación/precarga y de las mediciones del emulador o de Windows. Referencias: [LEA](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm), [ADD](https://pdos.csail.mit.edu/6.828/2008/readings/i386/ADD.htm) e [IMUL](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm). No se midió hardware físico Intel o AMD.

Las sumas de ejecución documentadas por Intel para el 80386 excluyen prefijos, precarga/decodificación, envoltorios comunes y llamada/retorno. Son una referencia teórica, no mediciones físicas del Am386. Referencias: [MOV](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOV.htm), [MOVZX](https://pdos.csail.mit.edu/6.828/2008/readings/i386/MOVZX.htm), [desplazamientos](https://pdos.csail.mit.edu/6.828/2008/readings/i386/SAL.htm), [XOR](https://pdos.csail.mit.edu/6.828/2008/readings/i386/XOR.htm), [AND](https://pdos.csail.mit.edu/6.828/2008/readings/i386/AND.htm), [SUB](https://pdos.csail.mit.edu/6.828/2008/readings/i386/SUB.htm) y [CMP](https://pdos.csail.mit.edu/6.828/2008/readings/i386/CMP.htm).

| Prueba | Suma documentada anterior | Después | Ahorro teórico |
|---|---:|---:|---:|
| multiply 7 plus add and final CMP | 9+2+2 = 13 | 2+2+2 = 6 | 7 |
| XOR cancellation with final CMP | 2+2+2+2 = 8 | 2+2 = 4 | 4 |
| partial register zero extension | 2+3 = 5 | 3 | 2 |
| word shifts and mask with final CMP | 2+3+3+2 = 10 | 2+2+2 = 6 | 4 |
| three LEAs to one | 2+2+2 = 6 | 2 | 4 |

## Excepciones y contabilidad del espacio

Cinco perfiles de componentes autónomos e inmutables conservan binarios original, estricto y máximo con manifiestos de entradas cerradas. Los primeros cuatro pasaron 1.536 comparaciones de tres variantes de registros, flags y pila; el de 160 MHz reutiliza hashes idénticos y tiene mediciones PIT propias. Cada componente máximo ocupa 19 bytes frente a los 24 de la variante estricta: **cinco bytes de código por perfil**, cero páginas físicas de RAM. No son módulos completos de Windows.

El laboratorio oculto con IDT real pasó **60 casos pareados** entre las cinco CPU: trazas TF, puntos de ruptura de ejecución, fallos de lectura de instrucciones y un fallo separado de la página de pila utilizada por RET. Registra GPR, flags, DR6/DR7, CR2, código de error y segmentos. Se permiten menos eventos de depuración en el código nuevo. La recuperación de RET y el estado final coinciden bajo el contrato del manejador privado probado. Esto no certifica los manejadores de Windows, SEH, el desenrollado de pila ni todas las observaciones asíncronas.

`catalog/space-accounting.json` mantiene reservadas las regiones de Windows: **cero bytes de Windows recuperados o reutilizados, cero auxiliares reintegrados y cero trampolines eliminados** en R9. No se suman ni se utilizan como espacio libre los ahorros de propuestas solapadas. El orden de reutilización sigue siendo BSWAP, XADD y CMPXCHG; CMPXCHG8B e INVLPG quedan después. No se consolida un auxiliar sin comprobar sus referencias y el coste del camino frecuente.

## Reproducción y estado de promoción

Las comprobaciones principales son `source/test_full_ssa.py`, `source/test_liveness.py`, `source/test_proof_cache.py`, `source/test_generated_machine.py` y `source/verify_return_faults.py`. `source/module_superopt.py` reanuda el análisis acotado; `source/generated_timing.py CPU` impide sobrescribir una medición terminada. Una repetición necesita otra revisión de salida. `source/export_research.py` genera JSON y `catalog/author-csv.mjs` crea y verifica las tablas CSV mediante Artifact Tool.

El JSON conserva bytes, hashes, direcciones, SSA, testigos de valores muertos, consultas Z3, precondiciones, contraejemplos y rechazos. El CSV utiliza una fila por candidato/CPU o por medición. `catalog/CATALOGUE.md` proporciona un índice legible. Se conservan las revisiones anteriores; no se introduce una clave ni una identidad de instalación automática.

Quedan **pendientes** la instalación, el arranque, escritorio, aplicaciones, estabilidad prolongada, perfiles de frecuencia, validación completa de excepciones y comparaciones reproducibles de rendimiento dentro de Windows para R9. No se promueve la variante. `active-ISO-unchanged.json` comprueba por separado los hashes de las ISO R6e activas. Esta revisión no presenta los CAB intactos como reconstruidos o revalidados de nuevo.
'''
 (R/'REPORT-EN.md').write_text(en,encoding='utf-8');(R/'INFORME-ES.md').write_text(es,encoding='utf-8')
 catalogue=['# Windows 9x superoptimization candidate catalogue','', 'Each entry is a research candidate, not an integration approval. Full SSA, counterexamples, exact locations, live masks and CPU estimates are in candidates.json. Same-size or shorter code is not automatically faster. No Windows byte range is freed by this catalogue.','']
 for n,x in enumerate(data['candidates'],1):
  w=x['site'];catalogue += [f"## Candidate {n}",'',f"ID: `{x['id']}`. Module: {', '.join(sorted({a['system']+'/'+a['name'] for a in x['aliases']}))}. SHA256: `{x['source_module_sha256']}`.",f"Location: {w['block']} / object {w.get('object')} / {hex(w['parts'][0]['address'])}; mode {w['mode']}; stage {w['stage']}.",'',f"Original: `{' ; '.join(x['original_instructions'])}`",f"Bytes: `{' '.join(x['original_parts'])}` ({x['bytes_original']}).",'',f"Alternative: `{' ; '.join(x['alternative_instructions'])}`",f"Bytes: `{' '.join(x['alternative_parts'])}` ({x['bytes_alternative']}).",'',f"Z3: **{x['proof'].get('equivalence')}**. Query: `{x['proof'].get('query_sha256')}`.",f"Preconditions: true inputs; continuation masks require their recorded witness and an independent fetch/handler certificate. Live flags: {', '.join(x['proof'].get('live_flags',[])) or 'none at endpoint under continuation witness'}.",'', '| CPU | Estimated original | Estimated alternative | Whole sequence measured | Windows approved |','|---|---:|---:|---|---|']
  for cpu,p in x['CPU_profiles'].items():   measured='pending'if p.get('whole_sequence_model_cycles_saved_per_call')is None else f"{p['whole_sequence_model_cycles_saved_per_call']:.3f} model cycles saved in USE16 harness"   catalogue.append(f"| {cpu} | {p['estimated_original_cycles']:.3f} | {p['estimated_alternative_cycles']:.3f} | {measured} | no |")
  catalogue += ['', 'Pending: '+ '; '.join(x['remaining_gates'])+'.','']
 (C/'CATALOGUE.md').write_text('\n'.join(catalogue),encoding='utf-8');print('Wrote English and Spanish reports plus',len(data['candidates']),'candidate entries',flush=True)
if __name__=='__main__':main()
