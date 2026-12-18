# Bucles CAS candidatos a LOCK BTC y LOCK NOT

Revisión del 2 de diciembre de 2026 para Windows 98 FE, 98 SE y Me. **No se encontró una sustitución adicional demostrada por LOCK BTC o LOCK NOT. No se modificaron binarios de Windows ni ISO.** Esto no demuestra que no existan otros casos en caminos aún sin resolver.

## Búsqueda

Se revisaron las 124 posiciones PE de usuario que quedaban tras excluir 302 coincidencias ya identificadas como datos u operandos del inventario de 426. La búsqueda incluyó las 50 llamadas a auxiliares/imports de usuario, las 105 llamadas CompareExchange de controladores y los candidatos de kernel/segmentos del inventario existente. Se conservaron 28 contextos inline de usuario, 22 de llamadas y 12 de kernel/segmentos con operaciones de bits o bucles para su revisión; estos 62 contextos no son sustituciones aceptadas.

El reconocimiento conserva la relación entre valor esperado y deseado. Incluye NOT, XOR con todos los bits a 1, máscaras inmediatas o en registros y BTC con índice constante. Se agregaron las identidades de valor de 32 bits NEG/DEC, NEG/SUB 1, INC/NEG, ADD 1/NEG y -1 menos el valor anterior. ADD o SUB 0x80000000 se reconoce como inversión del bit 31; sumar otra potencia de dos no se confunde con invertir ese bit. La normalización sirve para generar candidatos y no supone equivalencia de banderas. Pasaron 17 controles positivos y negativos del analizador.

No apareció ninguna relación nueva de inversión de un bit o del operando completo en los contextos analizados. Las relaciones conocidas de ACPI (AND para borrar dos bits) y NTKERN (borrar un bit del comparando con resultado de éxito de palabra completa) siguen teniendo los descartes del informe bit-cas-review. Una condición de comparación no se elimina por encontrar una operación de bits cerca.

En los 18 contextos CAS crudos de NE USE16 se revisaron además las vecindades cortas ya guardadas; no hubo pistas NOT/BTC/XOR -1. No se confirmó por ello ningún límite de instrucción pendiente ni se presenta esa comprobación como análisis completo de flujo de 16 bits.

## NOT próximos que no son inversiones del estado

| Sistema | Archivo | RVA de llamada CAS | Operación del estado |
| --- | --- | --- | --- |
| 98 FE | ACPI.SYS | 0x59f | old OR mask; la máscara incluye el bit 31 |
| 98 SE | ACPI.SYS | 0x619 | misma actualización OR |
| Me | ACPI.SYS | 0x5f7 | misma actualización OR |
| Me | NIC1394.SYS | 0x65aa | old AND NOT caller_mask; devuelve el valor anterior completo |

En ACPI los NOT construyen máscaras o examinan qué bits estaban desactivados. Con old=0 y máscara efectiva 0x80000001, la actualización escribe 0x80000001: NOT escribiría 0xffffffff y BTC del bit 31 escribiría 0x80000000. En NIC1394 se invierte la máscara que recibe la función; con máscara 0 el estado permanece igual, mientras NOT lo invertiría. nearby-NOT-decisions.json conserva instrucciones originales, hashes y estos contraejemplos estáticos; no son ejecuciones completas de los controladores.

## Pruebas nuevas

Se ejecutaron 5.024 comparaciones sintéticas en CPL 3 e IOPL 0, comparando registros, EFLAGS, memoria y pila viva:

- 3.456 para NOT de 8, 16 y 32 bits, con valores límite/aleatorios, cuatro alineaciones, dos estados de banderas y cambio de RAM antes de la primera operación atómica cuando IF=1.
- 1.568 para BTC con índices en registro 0, 3, 31, 32, 63, 64 y 0xffffffff, incluyendo alineaciones e interferencia de RAM. La variante candidata enmascara una copia del índice a 0..31 y conserva el registro original.
- Siete controles negativos: tres tamaños de NOT con banderas incorrectas y cuatro índices BTC que tocarían otra palabra sin enmascarar.

LOCK NOT conserva las banderas, pero el CAS que finalmente tiene éxito deja las de una comparación igual. En la plantilla probada, los valores completos anterior/nuevo ya no se usan; CMP reg,reg reconstruye esas banderas. Sin esa reconstrucción el control negativo falla aunque memoria y registros coincidan. No se presupone que esta plantilla sirva si sigue vivo el valor completo anterior o nuevo.

BTC sobre un registro reduce el índice al ancho del operando. Con destino en memoria y un índice en registro, bits fuera de rango pueden seleccionar otra palabra. Por ello, trasladar sin más BTC reg,index a LOCK BTC [ptr],index no conserva necesariamente la dirección. Las pruebas comparan también la memoria vecina para detectar ese error. El contrato probado devuelve solo el bit anterior; las demás banderas se normalizan en la continuación.

Las 8.192 comparaciones anteriores de BTC con índices constantes 0..31 siguen en bit-cas-review/single-bit-tests.json. No se repitieron ni se incluyeron en las 5.024 nuevas. Ninguna plantilla se cuenta como sitio real de Windows. No hubo arranques nuevos de 86Box ni pruebas completas del planificador, NMI o MMIO.

## Entrega y límites

Se conservan el selector de CPU y los fallbacks anteriores: 386 usa la alternativa y 486 o superior la ruta nativa correspondiente. No se añadió CLI/STI ni se cambió el tratamiento de interrupciones. Los hashes de las tres ISO R3 se comprobaron contra ISO-build.json y siguen iguales; ISO-unchanged.json registra el resultado.

El ZIP R3 de fuentes y documentación se actualiza con este informe y los scripts, preservando los demás contenidos salvo los README y resumen raíz que incorporan el enlace. Fuentes en source/: auditoría, casos próximos, pruebas y finalizador. La reproducción requiere el inventario, originales, cachés y dependencias del laboratorio existente. Se mantienen pendientes los caminos indirectos/generados, alias y límites todavía sin demostrar. El informe anterior sigue vigente para sus propios casos.

Referencia primaria de disponibilidad y semántica: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), entradas LOCK, NOT y BTC. Los sitios y decisiones específicos se basan en los originales locales identificados por SHA-256.
