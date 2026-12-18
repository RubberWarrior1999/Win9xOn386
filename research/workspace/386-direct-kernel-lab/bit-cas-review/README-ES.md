# CAS cuyo único resultado necesario es el bit anterior

Revisión del 2 de diciembre de 2026 para Windows 98 FE, 98 SE y Me. **No se aceptaron sustituciones nuevas en Windows 9x y las ISO R3 conservan sus hashes.** Los tres ejemplos aportados de Server 2003 sí coinciden con el patrón en las copias locales identificadas por SHA-256.

## Referencias de Server 2003

| Binario | RVA de CMPXCHG | Transformación reconocida | Resultado observado |
| --- | --- | --- | --- |
| NTOSKRNL | 0x1177e3 | AND con máscara -9: borrar bit 3 | TEST AL,8 después del reintento |
| NTKRNLMP | 0x12636b | AND con máscara -9: borrar bit 3 | TEST AL,8 después del reintento |
| FLTMGR | 0x1a033 | OR con máscara 1: activar bit 0 | TEST DL,AL; se devuelve un estado según ese bit |

Las máscaras de los ejemplos están en registros, no necesariamente como inmediatos junto al AND/OR. Se incluyó PUSH -9/POP EDX, XOR/INC para construir 1 y operaciones sobre AL/AH/AX, conservando los bits superiores. reference-pattern-tests.json contiene las tres coincidencias y cinco controles de reconocimiento. Los RVA son específicos de esos archivos; no se trasladan a Windows 9x.

Se contrastó FLTMGR con LOCK BTS bit 0 y la materialización de CF para que el TEST original reciba el mismo bit. Pasaron 128 comparaciones de la función completa hasta su retorno, incluyendo registros generales, EFLAGS, memoria y pila viva. Para los dos kernels pasaron otras 256 comparaciones hasta la continuación común donde OR EAX,-1 sustituye por completo el valor anterior. En la ruta que usa el bit, EAX se carga antes con otro dato; en la otra ruta se sobrescribe en esa continuación. No se presenta esa comprobación de continuación como una ejecución completa de la función del kernel.

Estas variantes se escribieron únicamente en memoria del emulador de instrucciones. **No se modificó ningún archivo ni ISO de Server 2003.** Los fragmentos relativos de los kernels se cargaron en la base de fixture 0x01000000 para evitar el área de GDT; los datos del escenario se prepararon aparte. No es una prueba del planificador ni de dispositivos de Windows.

## Búsqueda en FE, SE y Me

Se partió de las 426 posiciones PE de usuario del inventario ampliado, excluyendo 302 coincidencias ya clasificadas como datos u operandos y manteniendo 124 para esta búsqueda. También se revisaron las 50 llamadas de usuario a auxiliares/imports, las 105 llamadas CompareExchange de controladores y los candidatos de kernel/segmentos de la auditoría existente. Las coincidencias NE de 16 bits sin límites de instrucción confirmados siguen pendientes; no se promovieron a código por suposición.

El analizador conserva la relación de máscaras entre valor esperado y valor deseado: AND, OR, XOR, BTS, BTR y BTC; admite máscaras inmediatas o preparadas en registros y proyecciones sobre subregistros. Una relación de bits no prueba por sí sola que la comparación pueda desaparecer. Hay que conservar la dirección, el bucle, las condiciones y todo resultado o bandera que siga vivo.

Quedaron 28 contextos inline de usuario, 22 contextos de llamadas y 12 de kernel/segmentos con operaciones de bits o reintentos que merecían revisión. Son contextos candidatos, no 62 oportunidades aceptadas. Solo apareció una relación de actualización de un bit en los archivos 9x analizados: NTKERN de Me, descrita a continuación.

## Casos reales descartados

| Sistema y archivo | RVA de CMPXCHG | Motivo |
| --- | --- | --- |
| 98 FE ACPI.SYS | 0x2477 | AND 0xfffffffc borra dos bits; después solo se consulta el bit anterior 0. |
| 98 SE ACPI.SYS | 0x25c5 | Misma operación de dos bits. |
| Me ACPI.SYS | 0x25b2 | Misma operación de dos bits. |
| Me NTKERN.VXD, objeto 1 | 0xbbb8 | Limpia el bit 0 del valor esperado, pero devuelve éxito de la comparación de palabra completa, no el bit anterior. No es un reintento puro. |

En ACPI, con memoria inicial 2, el original escribe 0; un único BTR del bit 0 dejaría 2. El bit devuelto puede coincidir mientras la actualización está mal. Se conservaron las alternativas LOCK AND protegidas ya presentes en R3.

En NTKERN, con esperado=1 y memoria=5, el CAS falla, conserva 5 y devuelve falso. Un BTR escribiría 4 y devolvería el bit anterior 1. Además, con esperado=4 y memoria=4, el CAS tiene éxito aunque el bit anterior sea 0: éxito de comparación y valor anterior del bit son resultados distintos. actual-case-tests.json registra 19 entradas entre los cuatro sitios reales; los candidatos rechazados nunca se aplicaron a Windows.

Los demás contextos conservan condiciones de estado/contadores, cálculos compuestos, efectos de publicación o evidencia insuficiente para convertirlos en una primitiva de un solo bit. No se cambiaron los selectores de CPU ni el manejo de usuario/kernel existente.

## Pruebas de la sustitución válida

Se ejecutaron **24.576 comparaciones sintéticas en CPL 3, IOPL 0**, para BTS/BTR/BTC en los bits 0..31. Incluyen valores límite y aleatorios, cuatro alineaciones, IF activado/desactivado y una actualización concurrente de RAM antes de la operación atómica. Se comparan registros, banderas finales, memoria y pila viva.

En esas plantillas, solo se devuelve el bit anterior mediante CF y se descartan los resultados completos. No se presupone que BTS/BTR/BTC reproduzcan todas las banderas de CMPXCHG: el consumidor debe materializar el bit y conservar o reconstruir las banderas que necesite. Cambiar dos bits mediante dos operaciones separadas tampoco conserva automáticamente la atomicidad de una única actualización.

Las pruebas de plantillas no se cuentan como nuevos sitios parcheados. Hubo cero arranques nuevos de 86Box. Las llamadas indirectas, código generado, alias y límites todavía sin demostrar siguen siendo límites de la revisión. El resultado es que estos patrones de Server 2003 son útiles para buscar, pero no se encontró una nueva sustitución equivalente demostrada en FE/SE/Me durante esta pasada.

Fuentes en source/. Para reproducir hacen falta los originales, inventarios, cachés o su regeneración y dependencias del laboratorio existente. El orden es: rastreo bit-cas-audit, controles reference-tests, plantillas bit-cas-tests, casos reales actual-tests y finalizador. summary.json y site-decisions.json separan evidencias y decisiones.

Referencias primarias: [manual Intel 80386](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [BTR](https://intel.github.io/SDM/instruction/BTR.html), [BTS](https://intel.github.io/SDM/instruction/BTS.html) y [BTC](https://intel.github.io/SDM/instruction/BTC.html). Los offsets y resultados específicos se apoyan en los binarios locales identificados por hash.
