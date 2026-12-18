# Windows 98 FE, 98 SE y Me: revisión ISA R5

2 de diciembre de 2026. R5 añade **63 simplificaciones en VGA.DRV por sistema (189 en total)** y **cuatro rutas CAS compatibles con 386 en RT.SYS de Me**, conservando las reparaciones R4. Se modifican cuatro binarios: tres VGA.DRV de escritorio y un RT.SYS. Las tres ISO están construidas y verificadas archivo por archivo.

## VGA.DRV

Se revisaron las variantes de escritorio y MINI de FE, SE y Me. No se encontró un CMPXCHG/XADD/BSWAP ejecutable que justificara un nuevo fallback en VGA.DRV. Las 27 coincidencias CAS del inventario NE son bytes dentro de otras instrucciones en el flujo identificado.

La mejora aplicada es **SHL registro,1 → ADD registro,registro**, exclusivamente sobre registros. Mantiene el mismo resultado y las banderas definidas CF/OF/SF/ZF/PF. AF es indefinida después de SHL, mientras ADD la define: por ello, solo se aceptaron sitios cuyo flujo demuestra que una escritura definida de AF precede a cualquier observación. Se rechazaron los que llegan a llamadas, retornos, guardados de banderas, ajustes BCD o flujo sin resolver antes de esa escritura.

Cada archivo de escritorio tiene 74 candidatos en el flujo decodificado; 63 cumplen las condiciones. Son instrucciones del mismo tamaño, sin trampolines ni cambios de offsets, exportaciones, fixups o longitud del archivo. No se sustituyen lecturas/escrituras de VRAM ni accesos a puertos VGA. Las seis variantes se analizaron, pero MINI queda intacta: no se intercambian entre sí los dos archivos que comparten nombre.

El manual del 80386 indica 3 ciclos para SHL de un registro por uno y 2 para ADD entre registros. Es una reducción nominal de un ciclo por ejecución de cada instrucción cambiada, **no un porcentaje medido de mejora gráfica**. Solo afecta cuando se usa este VGA.DRV; no es una optimización del controlador acelerado de otra tarjeta.

Pasaron **136.302 comparaciones de operandos**: todos los valores de 8 bits, todos los valores de AX y valores límite/aleatorios para otros registros de 16 bits. Se comprobaron también los bits superiores de los registros de 32 bits y todas las banderas definidas. Después de una escritura definida de AF coincidieron todas las banderas. Otras **1.024 comparaciones** ejecutan dos cadenas originales del controlador de cuatro desplazamientos y su SBB final, comprobando el acarreo. Un control negativo con LAHF demuestra por qué no se puede ignorar AF sin analizar su uso. Los detalles están en [el informe VGA](vga-review/README-ES.md).

Esta modificación aritmética usa instrucciones ya compatibles; no altera los selectores BSWAP/XADD/CMPXCHG. No se midió el rendimiento de una sesión gráfica de Windows ni se comprobó visualmente el controlador en 86Box.

## CMPXCHG y RT.SYS de Me

| RVA CAS original | Caso | Alternativa 386 |
| --- | --- | --- |
| 0x1034 | publication | conditional protected XCHG |
| 0x1232 | coalescing-increment | conditional protected LOCK INC |
| 0x1e96 | drain | conditional protected XCHG |
| 0x279e | conditional-API | protected CMP/JNE/XCHG conditional fallback |

Son los cuatro sitios CMPXCHG identificados en el RT.SYS original examinado. La ruta nativa de 486 o superior conserva el código original; el selector sigue distinguiendo un 386 de un 486 sin CPUID.

Los atajos de bucle completo se usan **solo si IF ya estaba desactivado al entrar**. Con IF activado, la alternativa mantiene las cargas, ramas y orden del algoritmo original, protegiendo únicamente cada comparación/actualización con las instrucciones compatibles. Esto evita suponer que un puntero global no puede cambiar durante una interrupción. La API condicional conserva siempre la comparación completa.

En publicación se inicializa el enlace del nodo antes de publicarlo y se conserva el caso que el original considera ya publicado. En el contador, si otro acceso ya llegó al sucesor deseado, no se incrementa otra vez. En el vaciado, si otro consumidor puso la cabeza a cero, se conserva el ESI anterior y la copia esperada que el original mantiene. RtCompareExchange conserva tanto el resultado booleano como el valor escrito en el puntero de salida.

Pasaron **70.400 comparaciones** frente a instrucciones originales: funciones completas hasta RET para contador y API; continuaciones originales o salida temprana para publicación/vaciado. Se compararon registros, EFLAGS, cabeza, enlaces de ambos nodos, salida, pila viva y variables locales. Incluyen cuatro perfiles de CPU, IF activado/desactivado, carga en dos bases, alias de salida, cambios de cabeza, 192 cambios del nodo deseado y 64 vaciados después de un CAS fallido.

Otras **480 comparaciones** suministran por separado el esperado y la cabeza actual con IF=0 para comprobar todas las ramas del atajo. Son fragmentos hasta la continuación; no se afirma que cada estado artificial de entrada sea alcanzable desde la función completa. El total de RT es **70.880 comparaciones**.

Se restaura el IF de entrada, incluido IF=0, sin STI incondicional. No se introduce CLI en modo usuario. Las regiones protegidas asumen un procesador, RAM ordinaria que no provoque fallos y destinos separados del espacio temporal de pila. No prueban SMP, NMI, DMA, MMIO ni fallos de página. RT conserva otras instrucciones y comprobaciones específicas de hardware, incluidas rutas con WRMSR; cubrir sus cuatro CAS no convierte todo el controlador en un port funcional al 386.

## Cantidades, descartes y preservación

instruction-counts.json separa las 189 instrucciones SHL sustituidas de los cuatro sitios CAS servidos por las alternativas de RT. Las instrucciones originales para las CPU compatibles permanecen; no se afirma que se hayan borrado todos los opcodes CMPXCHG.

NTKERN de Me ya tenía una alternativa CMP/JNE/MOV protegida en el caso antes sugerido para BTR. Un BTR incondicional sería incorrecto; mantener la comparación y añadir BTR exigiría el mismo control y más trabajo que la escritura MOV existente. No se modificó. Los casos CMPXCHG8B mantienen comparaciones de 64 bits y no se redujeron a operaciones de 32 bits. remaining-decisions.json conserva estos hallazgos y sus límites.

La comparación de los binarios comprueba que, fuera de las entradas y campos PE necesarios de RT, todos los bytes anteriores siguen exactos. En VGA solo cambian los sitios registrados; cabeceras, tablas y demás bytes permanecen idénticos. binary-preservation.json e instruction-counts.json detallan hashes y cantidades.

## ISO y documentación

Se reconstruyeron cinco CAB y Microsoft FDI verificó **410 miembros**, incluidos los no modificados: 112 de FE, 98 de SE y 200 de Me. El constructor selecciona el VGA de escritorio por su CAB de origen y comprueba su hash; no reemplaza por error el VGA distinto de MINI. Se verifican también los destinos nuevos al reutilizar cachés, para no omitir una incorporación al manifiesto.

Cada ISO parte de su R4 completa. Se compararon todos los archivos previos en ISO9660 y Joliet: 5.134 de FE, 3.542 de SE y 956 de Me por espacio de nombres. Solo cambian los CAB previstos y las notas. La imagen interactiva El Torito se mantiene byte por byte; no se insertan usuario, organización ni clave. Las ISO R4 se conservan intactas y no se modificó ningún disco invitado.

Las ISO finales en Descargas son Windows 98 FE - 386 ISA R5.iso, Windows 98 SE - 386 ISA R5.iso y Windows Me - 386 ISA R5.iso. ISO-build.json y los SHA256 adyacentes las identifican. El paquete de fuentes incluye los informes en ambos idiomas, los binarios modificados y el paquete R4 anterior intacto como referencia. No incluye otra copia de todos los originales extraídos.

Para reproducir se requiere el laboratorio existente, los originales e inventarios previos. Orden principal: vga-flow/build/tests; r5-build/tests/frozen-tests; media-prepare/build_cabinets/isos; finalize. source/ conserva los scripts y dependencias; iteration-log.json distingue intentos de construcción, pruebas y versiones preliminares. Los JSON por sitio conservan las decisiones, bytes y pruebas de uso de AF.

**No están agotados todos los caminos posibles.** No se ha certificado código generado, entradas solapadas, todas las llamadas indirectas ni el comportamiento completo de Windows o del hardware. No hubo arranques, instalaciones nuevas ni cargas gráficas completas de R5 en 86Box.

Referencia primaria para tiempos y semántica: [Intel 80386 Programmer's Reference Manual](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), entradas ADD y SAL/SHL. [Intel SDM](https://cdrdv2-public.intel.com/782156/325383-sdm-vol-2abcd.pdf) distingue CMPXCHG8B, que requiere soporte posterior al 486. Los sitios y resultados concretos proceden de los archivos locales identificados por hash.
