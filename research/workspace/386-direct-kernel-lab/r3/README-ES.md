# Windows 98 FE, 98 SE y Me: revision ISA R3 para 386

2026-12-02. Las tres ISO R3 estan construidas y sus archivos verificados. Son experimentales: falta probar instalaciones nuevas completas y cargas reales en 86Box. Las ISO v2 de entrada se conservaron y sus hashes siguen coincidiendo.

## Contenido integrado

| Sistema | Binarios actualizados frente a v2 | BSWAP con fallback | CAB reconstruidos | Archivos de CAB comprobados |
| --- | ---: | ---: | ---: | ---: |
| 98fe | 16 | 541 | 16 | 1192 |
| 98se | 18 | 637 | 14 | 510 |
| me | 21 | 392 | 12 | 1103 |

Se integran 55 binarios y 1570 instancias originales de BSWAP disponen de alternativa de 386, contando las conversiones anteriores conservadas. Es un recuento de instrucciones originales atendidas, no de opcodes eliminados: las instrucciones nativas siguen en la ruta del 486 o superior. Los JSON contienen offsets, bytes originales, trampolines, hashes y pruebas.

Cada ISO parte de su ISO v2 completa. Se sustituyen los CAB necesarios y se conservan los demas archivos, incluidos los arreglos de instalacion/runtime, la deteccion real del procesador, SYSDM, el material de recuperacion y los campos de identidad interactivos. No se reconstruye a partir de un conjunto incompleto de archivos originales que pudiera perder reparaciones previas.

## Selector y operaciones atomicas

El 386 usa los fallbacks. El 486 y posteriores conservan BSWAP, XADD y CMPXCHG originales. La prueba ID protege CPUID; sin una firma util, AC distingue 386 de 486, incluido el 486 sin CPUID. Se preservan registros y banderas.

Se conservan los XCHG de intercambio fijo de NTKERN y los LOCK ADD cuyo valor anterior se descarta. Los incrementos/decrementos y sumas que deben devolver un resultado conservan sus resultados y banderas. El codigo de usuario no recibe CLI. En los auxiliares de nucleo protegidos se restaura el IF de entrada, incluso IF=0; no se ejecuta STI de forma incondicional.

Los bucles de ACPI que limpian dos bits usan la alternativa protegida con LOCK AND. R3 agrega otro caso de ACPI en cada sistema: conserva MOV/AND/BTS/ADC para calcular el nuevo valor, hace el intercambio con XCHG dentro de la seccion protegida y conserva tanto el valor anterior como el nuevo y las banderas del CMPXCHG exitoso. No se reduce ese calculo compuesto a una simple suma o a una mascara incompleta. Estos auxiliares suponen una sola CPU, RAM ordinaria e interrupciones enmascarables; no son una demostracion de seguridad ante SMP, NMI, DMA o fallos de pagina.

## KERNEL32 e InterlockedExchange

Se revisaron los tres KERNEL32 originales. InterlockedExchange ya usa MOV / MOV / XCHG [ECX],EAX / RET 8. Se conserva y paso 216 pruebas de actualizacion de memoria, valor anterior, pila y banderas. El CMPXCHG de InterlockedCompareExchange es condicional y va seguido de RET; no es un bucle de intercambio fijo y no se cambia por un XCHG incondicional. Tambien se inventariaron los imports Interlocked de 1454 modulos; importar ExchangeAdd o CompareExchange no permite tratarlos como Exchange.

## Casos pendientes resueltos en R3

- Los 113 sitios PE antes aplazados por saltos o entradas interiores tienen ahora ventanas anteriores, puentes en relleno INT3 o pasarelas de dos entradas. La entrada normal de una pasarela ejecuta un bloque completo reubicado; la entrada de BSWAP llega a su selector separado. No se usa un registro ni una bandera como marcador.
- NEOM.DRV incorpora las 258 alternativas BSWAP en cada edicion de 98. DIBENG.DLL incorpora diez por sistema y NVDisp de Me incorpora las 24 identificadas. Se conservan indices de segmento y tablas de fixups; los nuevos tramos no roban operandos con fixups. Los segmentos USE32 se tratan como codigo de 32 bits y permanecen dentro de su limite de 64 KiB.
- DISKVSD.VXD de Me incorpora cuatro alternativas. Se agrega una pagina logica/fisica, se ajustan tablas e indices, se conserva el flujo de fixups y se reubican las referencias de archivo a nombres y recursos de version. Antes de aplicar instrucciones se compararon las imagenes cargadas de los objetos, incluido BSS y la ultima pagina parcial rellenada con ceros.

Los NOT, NEG, BTS/BTR/BTC, SUB y demas operadores de la revision anterior siguen respaldados por las pruebas de plantillas; no se inventaron sitios nuevos para rellenar una lista. Un indice variable de bits requiere analizar el rango de registro frente al de memoria. Una comparacion que represente una condicion del algoritmo se conserva.

## Construccion y comprobacion de los medios

Se reconstruyeron cadenas de carpetas CAB manteniendo nombres, indices y relaciones de continuacion, y actualizando longitudes y offsets. FDI de Microsoft extrajo y comparo los 2805 miembros afectados, incluidos los no modificados. Se corrigio una division DRIVER20/DRIVER21 de FE: el crecimiento habia adelantado el corte hasta despues del final de un archivo que debia continuar; el corte verificado conserva esa continuacion.

En las ISO se compararon todos los archivos anteriores de ISO9660 y Joliet. Solo difieren los CAB combinados y la nota actualizada, ademas de la nota R3 nueva. El catalogo El Torito solo ajusta la direccion del disco de inicio; el disco de inicio interactivo conserva exactamente sus bytes. No se anaden nombre, organizacion ni clave al disco de inicio. Los hashes SHA-256 estan junto a las ISO y en ISO-build.json.

Las comparaciones de bloques R2 y R3 suman 108576; las 216 pruebas de InterlockedExchange se registran aparte. Las 6720 comparaciones de plantillas son sinteticas y no cuentan como sitios adicionales de Windows. Se probaron rutas 386, 486 sin CPUID, 486 con CPUID y Pentium, y dos bases de carga. Se comparan registros, EFLAGS y memoria viva; la pila temporal bajo el ESP de entrada se excluye. Unicorn y la RAM simulada no sustituyen un dispositivo real ni efectos MMIO.

## Limites y seguimiento

El inventario amplio abarca 6890 archivos MZ distintos. No todas las coincidencias de bytes son instrucciones: se conservan los datos/firmware y las coincidencias ambiguas. Para VxD se examinaron descriptores DDB, servicios, fixups, llamadas y saltos directos, reconociendo los cuatro bytes de servicio tras INT 20h. Los callbacks indirectos siguen siendo un limite del seguimiento; no alcanzar un sitio no demuestra por si solo que sea un dato. Los auxiliares NTKERN conocidos tienen comprobaciones especificas aparte. Los CAB opcionales anidados no se presentan como una conversion exhaustiva.

Falta instalar desde cero y arrancar estas revisiones en 86Box, y probar red, graficos, sonido y hardware concreto. No se afirma que todos los caminos de todos los controladores esten libres de instrucciones posteriores al 386. Las coincidencias no confirmadas quedan documentadas sin una sustitucion ciega.

`iteration-log.json` separa los intentos de esta ampliacion de los intentos historicos de instalacion. Hubo una pasada final de pruebas binarias R3, una construccion de las tres ISO y cero arranques nuevos de invitado. Los errores de preparacion, la correccion del relleno de la ultima pagina y la reparacion CAB se registran.

El paquete contiene los 55 binarios combinados, fuentes e informes. Para reproducir se necesitan las ISO v2 y las dependencias del espacio de trabajo. Orden: constructores PE/NE/DISKVSD, prueba R3, preparacion de medios, reconstruccion con win9x-r3-resume-cabs.py, constructor ISO y finalizador. La correccion CAB queda reflejada en los manifiestos. La compresion y los metadatos pueden producir otra distribucion de bloques; la comprobacion exige los mismos bytes de miembros, no una promesa de SHA identico en otra maquina.

Referencias de formato: [estructuras LE/VxD de Open Watcom](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeflat.h) y [estructuras NE](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeos2.h). Los offsets, modificaciones y resultados especificos proceden de los archivos locales identificados por hash.

## Revisión adicional de modo usuario

Se amplió la búsqueda de CMPXCHG, auxiliares y llamadas en FE/SE/Me. No se justificaron nuevos cambios binarios: las ISO R3 conservan sus hashes. La clasificación de MTXDM.DLL como usuario corrige la inferencia basada en Subsystem=NATIVE; no se añadió CLI a esa DLL. Pasaron 20.480 comparaciones de binarios en CPL 3/IOPL 0, 4.320 comparaciones sintéticas y cinco grupos de contraejemplos que descartan cambios incorrectos. Véase [el informe completo en español](../user-cas-review/README-ES.md), o user-cas-review/README-ES.md dentro del ZIP actualizado. Los límites de instrucciones y caminos indirectos no resueltos siguen documentados; no hubo nuevos arranques en 86Box.

## Seguimiento de caminos indirectos y constantes

Se documentaron 92 coincidencias como datos y se amplió el rastreo PE/NE/LE, incluidos fixups solo de selector, punteros de KERNEL32 y tablas acotadas. Se buscaron CAS con cero y otras constantes: no se justificaron cambios nuevos a las ISO. Las 6.912 comparaciones de plantillas no se cuentan como sitios parcheados. Véase [el informe en español](../indirect-review/README-ES.md) y la carpeta indirect-review dentro del ZIP. Los casos pendientes y sus niveles de evidencia están en remaining.json.

## CAS y el bit anterior

Se contrastaron las referencias BTR/BTS de Server 2003 y se buscó el patrón en FE/SE/Me. Pasaron 24.576 comparaciones de plantillas, 128 de la función FLTMGR de referencia y 256 hasta las continuaciones de los dos kernels. ACPI cambia dos bits aunque solo consulte uno; el auxiliar de NTKERN devuelve éxito de comparación completa. No hubo nuevas sustituciones en 9x ni cambios de ISO. Véase [el informe en español](../bit-cas-review/README-ES.md), también en bit-cas-review dentro del ZIP.

## CAS con BTC y NOT

La búsqueda ampliada en FE/SE/Me no estableció nuevas sustituciones por LOCK BTC o LOCK NOT. Se descartaron cuatro contextos donde NOT opera sobre máscaras. Pasaron 5.024 comparaciones nuevas de plantillas, 17 controles de reconocimiento y siete controles negativos. Las ISO y selectores permanecen iguales. Véase [el informe en español](../toggle-cas-review/README-ES.md), también en toggle-cas-review dentro del ZIP.
