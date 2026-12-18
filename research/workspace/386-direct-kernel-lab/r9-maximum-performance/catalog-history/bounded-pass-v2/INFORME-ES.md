# Investigación de máximo rendimiento para Windows 9x R9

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

Se seleccionaron 13 hashes de módulos principales de VGA.DRV, DIBENG.DLL, GDI32.DLL, GDI.EXE y MSVCRT.DLL de FE, SE y Me. El descubrimiento examinó las ventanas soportadas y la búsqueda acotada seleccionó **39 ventanas pequeñas, 9 medianas y 1 grande**. Ocho fases mayores quedaron sin explorar por falta de una prueba pequeña previa; dos registros de fase agotaron el presupuesto del módulo. Esta gramática general todavía no se ha aplicado a todos los controladores y componentes.

Las búsquedas registraron **213 resultados UNSAT, 197 SAT y 1 UNKNOWN**. Al quitar duplicados de las dos búsquedas orientadas por costes, quedan **233 alternativas distintas, 118 con prueba local UNSAT**. Algunas simplemente añaden instrucciones redundantes o aumentan el tamaño: no son 118 optimizaciones aceptadas. Ninguna mejora conjuntamente ciclos y bytes frente al original con la resolución estimada declarada de 0,25 ciclos del modelo. Las diferencias de unas milésimas de ciclo se descartan como ruido de clasificación. **No hay candidatos aprobados para Windows ni una aceleración medida dentro de Windows.**

No se obtuvo un perfil de frecuencia ejecutando Windows. La prioridad empleada es estática y se etiqueta como tal. Los frentes por CPU contienen estimaciones y mediciones pendientes, sin una elección definitiva para producción. Una prueba formal USE16 no se convierte en una medición USE16 por ejecutar bytes parecidos dentro de una prueba USE32.

`catalog/source-evidence-index.json` registra ubicaciones fuertes reales de cada módulo prioritario. No da por confirmada la primera coincidencia global de una forma. Una entrada o un recorrido directo conocido tampoco cierra todas las entradas indirectas. Los módulos de NT, como WIN32K y NTDLL, no se tratan como componentes de Windows 9x.

Se reconsideró el catálogo anterior conservando su evidencia: de 8.852 propuestas con equivalencia final de flags definidos, 6.080 pierden el veto de depuración anterior, 1.037 requieren analizar flags indefinidos y 1.735 continúan como referencia estricta local. Aún exigen el modelo completo actual y comprobaciones de código, entradas y excepciones. Se mantienen rechazados los **628 contraejemplos de BSWAP ante fallos intermedios de operandos** y los dos casos retirados de GLU cuyos flags eran observables antes de un fallo de memoria. No se relajan las exigencias atómicas de XADD/CMPXCHG.

## Controles sintetizados y rendimiento medido

Seis secuencias generadas comprueban la búsqueda sin depender de patrones literales de Windows. Son **programas de prueba, no sitios encontrados en Windows**. Las seis tienen al menos una alternativa UNSAT. Los pares seleccionados pasaron 768 comparaciones independientes con Unicorn de registros completos y flags aritméticos, utilizando entradas aleatorias sin las restricciones del microbenchmark. La batería general del modelo pasó 1.792 estados y 22.497 observaciones definidas. No se presupone igualdad entre flags indefinidos.

La tabla muestra aproximadamente los **ciclos ahorrados por llamada completa en el intérprete fijado de 86Box**, calculados a partir del PIT. Un número positivo indica una mejora. Cada variante tiene 16 muestras de 1.000 llamadas, alternando AB/BA, con los mismos datos y el mismo coste de llamada/retorno/bucle. Las interrupciones están desactivadas y la paginación deshabilitada durante estas mediciones. Todas las ventanas permanecieron ocultas. SHA256 del emulador: `fe68700e270ef79b6618a9b74864220e03fdc38512c76dc6aa1be2f216d55516`.

| Sequence | Bytes before → after including common wrapper | Am386 40 | DX2 66 | DX4 100 | Am5x86 133 | Am5x86 160 |
|---|---:|---:|---:|---:|---:|---:|
| multiply-7-and-add | 8 → 8 | 18.036 | 18.997 | 19.025 | 18.997 | 19.042 |
| XOR-cancellation | 15 → 5 | 3.989 | 2.011 | 1.928 | 2.011 | 2.011 |
| partial-register-zero-extension | 6 → 3 | 3.989 | 3.017 | 3.017 | 3.017 | 3.084 |
| word-shift-mask | 15 → 11 | 6.018 | 7.040 | 7.040 | 7.040 | 6.973 |
| three-LEA-affine | 10 → 4 | 3.989 | 2.011 | 1.928 | 2.011 | 1.877 |
| signed-binary-multiple-input | 18 → 19 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |


La prueba de multiplicación por 7 conserva el CMP final, que iguala los flags aritméticos; quitarlo se rechaza. Su alternativa compacta es LEA EAX,[ESI+EBX*8]; SUB EAX,EBX; CMP EAX,16. La prueba de cadena binaria con varios registros no obtuvo mejora y crece un byte: no se elige para un perfil instalado. Su inicialización común de EDX y la copia de ECX a EAX están incluidas en ambos tiempos y excluidas de la demostración funcional sin restricciones.

`generated-timing-v2` conserva los bytes, las muestras, la identidad de CPU y las alternativas seleccionadas. Los resultados anteriores a la corrección del ruido permanecen en `generated-timing`. El catálogo reúne **224 filas de medición**: 28 formas de instrucciones frente a una función vacía en cada una de cinco CPU, controles de secuencias y codificaciones, dos generaciones de pruebas sintetizadas y las pruebas independientes del componente a 160 MHz.

Los controles confirman que reducir bytes no basta: reemplazar LEA+ADD por una IMUL más corta añade unos 16 ciclos del modelo en el 386 y unos 18 en los modelos 486. Ese control compara solamente el resultado de registros; sus flags difieren y no constituye una transformación funcional incondicional. Las formas AND inmediato de cinco y seis bytes empatan en esa prueba. El cambio de tamaño de ADD inmediato añade unos dos ciclos en el 386 bajo la disposición probada. Los costes individuales sirven para orientar búsquedas, no como sumas garantizadas.

Intel documenta dos ciclos para las entradas de ejecución de LEA y ADD entre registros. IMUL tiene un coste dependiente del multiplicador, no nueve ciclos universales. Estas cifras documentadas se separan de los costes de prefijos/decodificación/precarga y de las mediciones del emulador o de Windows. Referencias: [LEA](https://pdos.csail.mit.edu/6.828/2008/readings/i386/LEA.htm), [ADD](https://pdos.csail.mit.edu/6.828/2008/readings/i386/ADD.htm) e [IMUL](https://pdos.csail.mit.edu/6.828/2008/readings/i386/IMUL.htm). No se midió hardware físico Intel o AMD.

## Excepciones y contabilidad del espacio

Cinco perfiles de componentes autónomos e inmutables conservan binarios original, estricto y máximo con manifiestos de entradas cerradas. Los primeros cuatro pasaron 1.536 comparaciones de tres variantes de registros, flags y pila; el de 160 MHz reutiliza hashes idénticos y tiene mediciones PIT propias. Cada componente máximo ocupa 19 bytes frente a los 24 de la variante estricta: **cinco bytes de código por perfil**, cero páginas físicas de RAM. No son módulos completos de Windows.

El laboratorio oculto con IDT real pasó **60 casos pareados** entre las cinco CPU: trazas TF, puntos de ruptura de ejecución, fallos de lectura de instrucciones y un fallo separado de la página de pila utilizada por RET. Registra GPR, flags, DR6/DR7, CR2, código de error y segmentos. Se permiten menos eventos de depuración en el código nuevo. La recuperación de RET y el estado final coinciden bajo el contrato del manejador privado probado. Esto no certifica los manejadores de Windows, SEH, el desenrollado de pila ni todas las observaciones asíncronas.

`catalog/space-accounting.json` mantiene reservadas las regiones de Windows: **cero bytes de Windows recuperados o reutilizados, cero auxiliares reintegrados y cero trampolines eliminados** en R9. No se suman ni se utilizan como espacio libre los ahorros de propuestas solapadas. El orden de reutilización sigue siendo BSWAP, XADD y CMPXCHG; CMPXCHG8B e INVLPG quedan después. No se consolida un auxiliar sin comprobar sus referencias y el coste del camino frecuente.

## Reproducción y estado de promoción

Las comprobaciones principales son `source/test_full_ssa.py`, `source/test_liveness.py`, `source/test_proof_cache.py`, `source/test_generated_machine.py` y `source/verify_return_faults.py`. `source/module_superopt.py` reanuda el análisis acotado; `source/generated_timing.py CPU` impide sobrescribir una medición terminada. Una repetición necesita otra revisión de salida. `source/export_research.py` genera JSON y `catalog/author-csv.mjs` crea y verifica las tablas CSV mediante Artifact Tool.

El JSON conserva bytes, hashes, direcciones, SSA, testigos de valores muertos, consultas Z3, precondiciones, contraejemplos y rechazos. El CSV utiliza una fila por candidato/CPU o por medición. `catalog/CATALOGUE.md` proporciona un índice legible. Se conservan las revisiones anteriores; no se introduce una clave ni una identidad de instalación automática.

Quedan **pendientes** la instalación, el arranque, escritorio, aplicaciones, estabilidad prolongada, perfiles de frecuencia, validación completa de excepciones y comparaciones reproducibles de rendimiento dentro de Windows para R9. No se promueve la variante. `active-ISO-unchanged.json` comprueba por separado los hashes de las ISO R6e activas. Esta revisión no presenta los CAB intactos como reconstruidos o revalidados de nuevo.
