# Windows 98 FE, 98 SE y Me — auditoría adicional de excepciones R7

Fecha del cliente: 3 de diciembre de 2026. Esta es una auditoría; no modifica las ISO ni los binarios R6e. Se conservan las revisiones anteriores. Todas las pruebas se ejecutaron sin ventanas visibles.

## Resultado de las fusiones BSWAP

Se revisaron las 697 ventanas solapadas anteriores. Para la propuesta concreta de quitar los dos BSWAP de los extremos, Z3 encontró **628 contraejemplos** en el primer punto de excepción intermedio. Los 628 se reprodujeron con los bytes originales en Unicorn, en una referencia plana de 32 bits. **295** tienen evidencia previa del límite de instrucción; las demás coincidencias también pueden ser datos. No son 628 sitios de ejecución real confirmados.

La comparación comprueba el mismo EIP de la instrucción que falla, registros completos y banderas definidas. Incluye diferencias que ya son visibles antes de completar un acceso a memoria. No demuestra que toda posible fusión sea imposible: rechaza esa cancelación particular. Quedan 11 prefijos fuera del modelo simbólico, 50 pares de registros diferentes que no representan cancelación, cinco BSWAP de 16 bits con resultado indefinido, una cancelación con resultado normal diferente y dos equivalencias de resultado definido sin fallo de operando. Estas dos últimas son coincidencias sin frontera confirmada y con reubicaciones; no están aprobadas.

El clasificador ahora incluye instrucciones desconocidas, MMX/x87 y operaciones incompatibles. La semántica BSWAP nativa es una referencia del 486; un 386 requiere el auxiliar anterior. No se certifican retrospectivamente todos los fallos internos de ese auxiliar. Las regresiones sintéticas adicionales muestran dos diferencias ante fallos de búsqueda de código y 18 al compartir PUSHFD/POPFD a través de un acceso que falla: cambia ESP y puede cambiar EFLAGS.

## Simplificaciones booleanas anteriores

Se comprobaron los bytes originales de **171.703 alternativas** en 3.428 hashes con candidatos. Se reutilizan las demostraciones anteriores de datos y se añade una pasada conservadora de banderas hasta su observación, sobrescritura definida o posible excepción. **31.225** superan esta comprobación local condicionada; **701** tienen evidencia de frontera. Los recuentos incluyen alternativas y ventanas solapadas y no son sustituciones aprobadas ni ahorros acumulables.

Hay 69.056 alternativas con un posible fallo antes de igualar las banderas, 56.323 con observación de banderas antes de igualarlas, 4.933 con flujo de control sin resolver, 9.937 con continuación acotada sin resolver y 229 con un límite de página relativo antes de poder completar la prueba. Una bandera indefinida no se considera igual porque ambos caminos la dejen indefinida; requiere una sobrescritura definida, salvo cuando se conserva exactamente el mismo productor y el valor posterior, como en MOVZX.

La muestra independiente final exige frontera fuerte, ausencia de destino directo interior conocido y ausencia de reubicaciones. Z3 y **3.060 comparaciones** de fallos inyectados validaron 170 formas positivas. De 180 formas negativas, 23 reprodujeron una diferencia en el siguiente fallo real del código, 135 siguen conservadoras o dependen de banderas indefinidas, 21 no provocaron el fallo esperado en la configuración de prueba y una queda fuera del modelo. Los informes conservan estas limitaciones, sin convertirlas en aprobaciones o fallos de Windows.

Se probaron 27.367 formas binarias anteriores con TF activo: 16.247 difieren ya en el primer contexto de paso a paso; 9.350 coinciden inicialmente pero no están demostradas en los límites posteriores; 1.770 eliminan las instrucciones del caso identidad. Todas reducen el número de instrucciones retiradas. Las seis alternativas de tamaño exacto también pasaron 108 comparaciones de un fallo posterior con el mismo EIP, pero fallan la comparación de la primera parada de depuración. VDD además tiene un salto conocido al interior. NVDISP.DRV de Me, segmento 1, 0x41BD, es el único de esos seis con frontera fuerte: `83 e0 0f 83 e0 0f` → `81 e0 0f 00 00 00`, seguido del CMP original. Conserva seis bytes, pero pasa de dos paradas a una; no se integra.

## Alternativa MOVZX con los mismos límites

La técnica sugerida desde NT 4 sí encuentra casos aquí. La búsqueda acotada recorre los 5.498 hashes originales y encuentra **1.372 coincidencias**, de las que **siete** tienen frontera fuerte. Busca XOR/SUB de un registro completo a cero seguido inmediatamente de MOV de 16 bits entre registros en código USE32. Cambia solo `66 8b/89 ...` por `0f b7 ...`, tres bytes por tres bytes. Mantiene la instrucción de puesta a cero y cualquier tercera instrucción sin cambiar sus direcciones.

Por ejemplo: `XOR EDX,EDX; MOV DX,CX; AND EDX,0xf` puede usar `XOR EDX,EDX; MOVZX EDX,CX; AND EDX,0xf`. El registro superior ya es cero. MOV y MOVZX conservan las banderas producidas por el mismo XOR, incluido su valor real de AF, y tienen los mismos límites de instrucción. Los efectos automáticos comunes de RF y de entrada a la excepción también son iguales.

Las 44 formas distintas pasaron **792 comparaciones de trazas TF completas**, **792 de fallos posteriores**, **88 de fallos de búsqueda de código** y **126 usando la siguiente instrucción real de los siete sitios con frontera fuerte**. Las 44 demostraciones por instrucción son UNSAT bajo la condición de mitad superior cero; sin esa condición, las 44 consultas son SAT. Es necesaria la condición: contar instrucciones y conservar direcciones, por sí solo, no basta.

Los siete sitios están en SIBBRI.386, DIDD.386, DIMAINT.386, ATI_DRAA.DRV, dos lugares de VREDIR.VXD y ET6000.DRV. Los casos compartidos por FE/SE/Me se detallan en movzx-boundaries. Siguen pendientes todas las entradas indirectas/compartidas y la selección al cargar el módulo para preservar el camino nativo del 486. La prueba admite lectura y reanudación transparente del depurador; no modificaciones arbitrarias del contexto guardado que invaliden la condición de registro superior cero.

## Rendimiento de la calibración MOVZX

Se midió por separado la forma de tres instrucciones y mismos tamaños: `31 db 66 89 d3 83 e3 0f` frente a `31 db 0f b7 da 83 e3 0f`. PIT a 1.193.182 Hz, 1.000 llamadas por muestra, 16 muestras de cada forma, intérprete de 86Box, RAM ordinaria, paginación desactivada e IRQ enmascaradas. La llamada, RET y bucle son comunes. No es una medición dentro de Windows ni una prueba de un controlador gráfico instalado.

| CPU | Mediana PIT original | Mediana PIT MOVZX | Reducción del tiempo del ensayo |
|---|---:|---:|---:|
| 386 | 1311.5 | 1282.0 | 2.249% |
| dx2 | 324.0 | 324.0 | 0.000% |
| dx4 | 217.0 | 217.0 | 0.000% |
| am5x86 | 163.0 | 163.0 | 0.000% |

La diferencia del Am386 equivale aproximadamente a 0,989 ciclos del intérprete por llamada, incluyendo la cuantización del PIT. Intel documenta MOV registro-registro con dos ciclos y MOVZX registro con tres bajo sus condiciones de tabla. Esa comparación de ejecución no incluye una garantía genérica de ahorro por quitar 66; el resultado del intérprete se informa por separado. No se afirma un ahorro de hardware Intel ni una aceleración global de Windows.

## Condiciones, reproducción y conservación

La comprobación de páginas usa RVA/desplazamientos del archivo. No se obtuvo la base lineal cargada de los segmentos NE/LE: debe demostrarse la alineación o comprobar las páginas lineales presentes y el límite de CS en el invitado. Una igualdad al final del bloque no resuelve un fallo de búsqueda anterior. Los ensayos de fallos de búsqueda retiran primero la instrucción anterior con una página auxiliar no ejecutada, la desmapean e inyectan el fallo en el límite siguiente para evitar anticipación del traductor de Unicorn.

Unicorn captura el estado previo al manejador mediante hooks de TF o memoria inválida. No entrega aquí una IDT completa, CR2/código de error ni todos los fallos #GP/#SS reales. Los puntos potenciales de memoria, pila, segmentos y privilegios son barreras conservadoras. El ensayo de pasos TF no certifica la llegada de NMI a una hora física determinada. No se ejecutó una nueva instalación o arranque de Windows en esta auditoría.

summary.json resume los resultados; proof-verification.json vuelve a resolver todas las consultas SMT referenciadas. source contiene los programas, machine las pruebas, boolean y bswap las decisiones por módulo y movzx-boundaries las propuestas con los mismos límites. Para reproducir se necesitan el árbol R6 y sus dependencias conservadas, Capstone/Unicorn y Z3 locales; el ZIP no es una distribución autónoma de Windows. unchanged-ISO-verification.json vuelve a comprobar los tres hashes R6e. No se modificaron los originales ni el trabajo de NT 4.

Referencias primarias: [manual Intel 80386, capítulos 9, 12 y 17 e instrucciones MOV/MOVZX](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [condiciones de depuración](https://www.scs.stanford.edu/nyu/04fa/lab/i386/s12_03.htm), [vectores de bits Z3](https://microsoft.github.io/z3guide/docs/theories/Bitvectors/). audit-notes-and-attempts.json conserva las correcciones del procedimiento y distingue pruebas preliminares de finales.
