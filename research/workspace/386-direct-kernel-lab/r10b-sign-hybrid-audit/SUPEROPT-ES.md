Nota posterior de limpieza: las imágenes antiguas se eliminaron el 4 de diciembre de 2026. Las referencias estrictas siguen recuperables byte a byte desde sus archivos comprimidos. Consulte [el registro y las instrucciones](../cleanup-20261204/README-ES.md) antes de repetir preparadores que esperan discos históricos.

# Familia independiente de superoptimización: recetas del 386 de DIBENG

La comparación gráfica corregida pasó 49/49 parejas en Am386 y Cx486DLC, con 8/8 fases y cero errores de API en las cuatro ejecuciones original/reparada. Se inició esta investigación después de ese resultado. Ninguna optimización nueva está instalada en Windows ni integrada en las ISO.

## Contrato y mapa

Se catalogaron 32 recetas originales compatibles con el 386, además de sus diez parejas nativas con BSWAP. Los offsets siguientes pertenecen al segmento 5, USE32. No hay fixups NE que se solapen con los bytes de estas32 recetas; sí existen fixups en el código consumidor, incluido KERNEL.#178 `__WINFLAGS`. La tabla 35B7–365F y las palabras 365F/3663/3667/366B siguen protegidas.

Las recetas 2,5,8,11,19,22,25,28,38,40 se seleccionan frente a sus parejas nativas mediante `(__WINFLAGS &4)!=0`. Se observaron 0825h en Am386 y 0829h en Cx486DLC. Las otras recetas incluyen rutas compartidas; sustituir la receta 0 globalmente también alteraría el 486. Por ello una integración futura necesita una tabla o ruta de generación del 386 independiente, seleccionada al cargar/generar, conservando la tabla nativa. No se añade un selector por píxel.

El catálogo registra entradas y salidas completas, lecturas y escrituras parciales, flags, segmentos, accesos, fixups y solapamientos. Las combinaciones observadas se obtienen de las copias reales y de los objetos completos emitidos, no de coincidencias de desensamblado lineal. El puente 5:E5 (`66 CB`) transfiere el control al alias ejecutable del objeto 19, normalmente 0934h; el código generado retorna mediante un salto lejano a 5:E7. Los consumidores y sus bytes cargados están en el JSON.

| Recipe | Source | Bytes | Original encoding | Generations/copies | Qualified entry fetches |
|---|---|---:|---|---:|---:|
| 0 | `33DD` | 6 | `26890783c704` | 366 | 31079 |
| 1 | `33DD` | 8 | `26890783c7048bc3` | 0 | 0 |
| 2 | `34D7` | 12 | `8b0683c60486c4c1c01086c4` | 2 | 32 |
| 4 | `3577` | 5 | `8b0683c604` | 119 | 9952 |
| 5 | `3523` | 13 | `668b0683c60286c4c1c01086c4` | 0 | 0 |
| 7 | `3581` | 6 | `668b0683c602` | 19 | 304 |
| 8 | `34FD` | 12 | `8b1e83c60486dfc1c31086df` | 0 | 0 |
| 10 | `3577` | 5 | `8b0683c604` | 0 | 0 |
| 11 | `354D` | 13 | `668b1e83c60286dfc1c31086df` | 0 | 0 |
| 13 | `33E5` | 6 | `26892f83c704` | 1 | 16 |
| 14 | `33E5` | 8 | `26892f83c7048bc3` | 0 | 0 |
| 15 | `33ED` | 7 | `6626892f83c702` | 19 | 304 |
| 16 | `33ED` | 9 | `6626892f83c7028bc3` | 1 | 16 |
| 17 | `3698` | 6 | `26890783ef04` | 0 | 0 |
| 18 | `3698` | 8 | `26890783ef048bc3` | 0 | 0 |
| 19 | `34E3` | 12 | `8b0683ee0486c4c1c01086c4` | 0 | 0 |
| 21 | `357C` | 5 | `8b0683ee04` | 0 | 0 |
| 22 | `3530` | 13 | `668b0683ee0286c4c1c01086c4` | 0 | 0 |
| 24 | `3587` | 6 | `668b0683ee02` | 0 | 0 |
| 25 | `3509` | 12 | `8b1e83ee0486dfc1c31086df` | 0 | 0 |
| 27 | `357C` | 5 | `8b0683ee04` | 0 | 0 |
| 28 | `355A` | 13 | `668b1e83ee0286dfc1c31086df` | 0 | 0 |
| 30 | `36A0` | 6 | `26892f83ef04` | 0 | 0 |
| 31 | `36A0` | 8 | `26892f83ef048bc3` | 0 | 0 |
| 32 | `34C0` | 2 | `8be9` | 0 | 0 |
| 33 | `34C2` | 2 | `8be8` | 0 | 0 |
| 34 | `33D7` | 3 | `268b0f` | 22 | 608 |
| 35 | `33DA` | 3 | `268b07` | 0 | 0 |
| 36 | `3351` | 4 | `66268b0f` | 8 | 128 |
| 37 | `3363` | 4 | `66268b07` | 0 | 0 |
| 38 | `358D` | 15 | `8bc80facd8088bd986c4c1c01086c4` | 1 | 0 |
| 40 | `35A6` | 11 | `0facd80886c4c1c01086c4` | 1 | 0 |

Estas dos últimas columnas corresponden a la carga corregida original en FE/Am386. Las entradas incluyen reintentos y saltos de vuelta: no equivalen a instrucciones retiradas ni a llamadas completas. Cero sólo significa no observado en esta carga. Las mediciones dentro de Windows son de FE; SE y Me tienen mapas y comprobaciones estructurales, sin inventar pruebas de arranque.

[Catalogue, inputs/outputs, CPU predicates, fixups and combinations](recipe-superopt/family-catalog-context.json).

## SSA, Z3 y síntesis

El modelo utiliza vectores de bits y memoria por bytes, conservando los padres completos de AX/AL/AH y los demás registros parciales. Se comparan las direcciones, segmentos, anchuras y orden de accesos, y los registros/flags definidos antes de cada posible fallo de operando. DF=0 es una precondición explícita para LODS/STOS. AF tras AND/OR/XOR y los flags indefinidos de desplazamientos no se convierten en ceros garantizados. Una prueba local nunca autoriza por sí sola modificar una plantilla.

La búsqueda de permutaciones agotó 209 estados de la gramática declarada: XCHG de bytes bajos, rotaciones y desplazamientos de 8/16/24 bits. La secuencia original XCHG–ROL16–XCHG conserva el mínimo de 7 bytes y 9 ciclos documentados en esa gramática; no se afirma optimalidad frente a toda la ISA. Z3 también descarta una cadena puramente afín de LEA/ADD/SUB/SHL de 32 bits para BSWAP. Las escrituras parciales, máscaras y operaciones no afines quedan fuera de esa imposibilidad.

Para la receta 38 se sintetizó una alternativa de 15 bytes exactos, sin NOP: `MOV ECX,EAX; XCHG EAX,EBX` con ModR/M de dos bytes, `SHLD EAX,EBX,24` y la permutación de bytes. Z3 conserva los registros completos y los flags finales definidos. Se rechaza para rendimiento: cuesta aproximadamente un ciclo más en Am386 y dos en los controles486 del emulador.

LODS ahorra bytes y aproximadamente un ciclo en Am386, pero sus sustituciones aisladas fallan el contrato de flags. El contraejemplo permanente de carga seguida de escritura muestra una diferencia antes del fallo de memoria, aunque los registros finales parezcan correctos. Sólo se conservan candidatos cuyo bloque envolvente hace converger el estado antes del siguiente punto de observación relevante.

## Bloques completos y prototipos

- `retired-original-am386`: 417 snapshots, 0 dropped, 0 changed fetch windows, 0 out-of-snapshot fetches.
- `original-dlc`: 419 snapshots, 0 dropped, 0 changed fetch windows, 0 out-of-snapshot fetches.

Conteos cualificados por el callback posterior a cada opcode: {"objects": 417, "retired_instruction_total": 1798228, "aborted_instruction_total": 25806, "partial_REP_chunks": 0, "completed_generated_function_exits": 417, "retired_entry_instruction_count": 9980, "post_callback_unaccounted_fetches": 0, "projected_cycles_if_microcost_transfers": 64928, "projected_cycles_for_compact_prototypes_only": 64928, "projection_is_not_measured_Windows_speedup": true}.

El contador posterior distingue instrucciones completadas, abortos y fragmentos parciales de REP. Las terminaciones mediante el salto lejano de salida se cuentan por separado de las vueltas al inicio del bucle y de las generaciones. Las proyecciones de ciclos excluyen el coste todavía desconocido de seleccionar/compactar durante la generación; no son mejoras medidas de Windows.

Se generaron 157 prototipos privados, con 4–32 bytes menos por objeto. La suma 1024 cuenta generaciones sucesivas del mismo búfer: no representa memoria liberada simultáneamente. Se comprobaron los límites de instrucciones, los saltos y su mapa de direcciones, sin introducir NOP ejecutados. Los bytes siguen sin certificarse como espacio reutilizable.

Ejemplo medido: un kernel real de 32 píxeles se reduce de 32 a27 bytes al sustituir `MOV ES:[EDI],EAX; ADD EDI,4` por `STOSD`; el ADD posterior de ESI establece de nuevo todos los flags relevantes antes del siguiente acceso. Las pruebas SMT de salida normal y contextos de fallos dan UNSAT. El cuerpo completo se ejecutó en ROM privada con entrada USE32, segmentos separados, fuente no uniforme y canarios. Ambas variantes guardan por separado sus32 píxeles, los ocho registros y EFLAGS.

La prueba de #PF usa un paginador propio en Ring0, con tablas bajo 1 MB: CR2=82000h, CR3=68000h, error 2. Los dos fallos en 0939h conservan los mismos GPR y EFLAGS; sólo cambia el selector de la copia original/compactada. La recuperación completa se comprueba separadamente para ambas variantes. El ESP guardado por PUSHAD corresponde a la entrada del manejador; se suman 16 bytes para recuperar el ESP previo al #PF del mismo privilegio. Este ensayo no prueba COW en Ring3 ni el manejador de Windows.

El primer ensayo con estructuras por encima de 1 MB agotó el tiempo de espera y se conserva como instrumental inválido. La repetición elimina la dependencia de A20; no se atribuye ese tiempo de espera a Windows ni se modifica su PTE problemática.

## Ciclos documentados y medidas

La tabla de ejecución del 80386 presupone instrucciones ya decodificadas: MOV de memoria a registro: 4 + ADD: 2 frente a LODS: 5; MOV a memoria: 2 + ADD: 2 frente a STOS: 4. El ahorro teórico de ejecución es 1 para carga y 0 para escritura, antes de prefijos, búsqueda y sistema de memoria. Las siguientes diferencias son medidas PIT del intérprete86Box, con 16 muestras alternadas AB/BA de 1000 llamadas. Un valor positivo favorece la alternativa.

| CPU profile | LODS cycles saved | STOS cycles saved | Recipe 38 exact15 saved | Complete 32-pixel kernel saved |
|---|---:|---:|---:|---:|
| 386 | 1.01 | 5.97 | -1.01 | 191.99 |
| dx2 | -2.96 | 1.96 | -1.96 | 64.03 |
| dx4 | -3.02 | 1.93 | -2.01 | 64.03 |
| am5x86 | -3.02 | 2.01 | -1.90 | 63.92 |
| am5x86_160 | -3.08 | 2.01 | -2.01 | 63.96 |

En Am386 el kernel completo pasa de 46175 a 40448 ticks medianos por muestra: unos 192 ciclos menos por llamada, aproximadamente 6 por píxel. Es una diferencia del banco completo con el mismo coste de llamadas, comprobaciones y salida RETF adaptada en ambas copias. No es una medición de hardware físico ni una mejora de rendimiento del sistema operativo instalado. La revisión con resultados guardados por variante conserva esas medianas.

Referencias: [MOV](https://www.scs.stanford.edu/05au-cs240c/lab/i386/MOV.htm), [LODS](https://www.scs.stanford.edu/05au-cs240c/lab/i386/LODS.htm), [STOS](https://www.scs.stanford.edu/05au-cs240c/lab/i386/STOS.htm), [XCHG](https://www.scs.stanford.edu/05au-cs240c/lab/i386/XCHG.htm).

## Observadores,609 bytes e integración

El mapa ampliado incluye las copias observadas desde los segmentos2,5 y19, separando código, datos y el objeto mutable generado. Las formas de copia no trazadas obligan a proteger el segmento de origen completo. Las lecturas no REP y los caminos no ejecutados siguen necesitando análisis; no se declara un cierre global inexistente.

Se revalidaron 63 regiones/609 bytes en seis archivos 1394BUS/ACPI. Las tres coincidencias numéricas se clasificaron y no se encontró una referencia confirmada al relleno. No son bytes de DIBENG y no pueden sumarse a su presupuesto. El cierre de lecturas indirectas sigue pendiente: 0 bytes recertificados globalmente y 0 reutilizados.

Para integrar faltan: certificar todas las entradas y observadores del generador, mantener el contrato de longitudes y ajustes CPU, conservar una ruta nativa del 486 independiente, medir el coste de generación y validar fallos reales de Windows, Ring3, concurrencia y estabilidad. No se usa una prueba aislada para saltarse esos requisitos. Las ISO R6e, discos estrictos y versiones anteriores permanecen intactos.

Los 25.806 callbacks de opcode no completados no se clasifican automáticamente como fallos de Windows. El registro histórico de excepciones sólo recogía #PF en 14F9h, por lo que no permite identificar la excepción de cada intento de acceso a un píxel. El conteo posterior evita ponderar como completados esos intentos. La proyección total y la limitada a los prototipos compactados se publican por separado.

Se observaron 4.635 copias desde el objeto mutable 19, realizadas en 0327:3065 y 0327:306A. Sus direcciones se solapan con zonas que también alojan código generado, pero no basta con compartir dirección: 1.098 muestras eran ceros y 580 coincidían con la muestra de la última generación precedente. La función semántica de ambos consumidores sigue sin certificarse. No se observó solapamiento origen/destino dentro de una misma base lineal. Estos resultados no cierran alias físicos ni autorizan a modificar bytes observados. Una muestra parcial tampoco certifica toda una copia grande.

[Complete generated analysis](recipe-superopt/generated-retired-analysis.json), [instruction-level execution map](recipe-superopt/generated-instruction-map.jsonl.gz), [all-segment copy observers](all-segment-copy-observers.json), [609-byte revalidation](reserved-609-revalidation.json), [template audit and ISO recovery](TEMPLATES-ES.md), [private constructor rebuild](template-constructor-rebuild-verification.json), [preservation hashes](preservation-verification-final.json).

Reproducción: generar la familia con `source/recipe_superopt.py` y `source/enrich_recipe_family.py`; construir/perfilar con `build_generated_retired_observer.py`, `prepare_generated_retired.py` y `generated_retired_controls.py original-am386`; analizar con `analyze_generated_retired.py`. Cada perfil debe usar una carpeta nueva y un identificador único; no sobrescribir un ensayo anterior. Los scripts de ROM son `recipe_timing.py`, `recipe_whole_kernel_timing_r2.py` y `recipe_whole_kernel_fault_r3.py`. Las medidas se conservan en sus carpetas privadas y los SMT2 junto al catálogo.

## Frecuencia de generación y ejecución en una misma prueba

Estos conteos proceden de una sola ejecución firmada de FE/Am386. Se incluyen únicamente copias completas cuyos bytes coinciden con el objeto emitido. La entrada completada es el primer opcode de la receta; no significa que toda la receta ni toda la función haya terminado. Los saltos de vuelta pueden ejecutar una receta muchas veces después de generarla una sola vez.

| Recipe | Generation copies | Objects containing recipe | Completed entry opcodes |
|---|---:|---:|---:|
| 0 | 366 | 207 | 31056 |
| 2 | 2 | 2 | 32 |
| 4 | 119 | 119 | 9952 |
| 7 | 19 | 19 | 304 |
| 13 | 1 | 1 | 16 |
| 15 | 19 | 19 | 304 |
| 16 | 1 | 1 | 16 |
| 34 | 22 | 10 | 608 |
| 36 | 8 | 4 | 128 |

[JSON](recipe-superopt/retired-recipe-frequencies.json), [CSV](recipe-superopt/retired-recipe-frequencies.csv), [copy-epoch classification](generated-copy-epoch-classification.json).
