# Revisión de CMPXCHG en modo usuario: 98 FE, 98 SE y Me

Fecha: 2 de diciembre de 2026. Resultado: **cero sitios adicionales modificados**. Se conservan las ISO **386 ISA R3**, con sus hashes verificados. Esta revisión amplía y corrige el análisis; no crea una revisión de medios sin cambios binarios.

## Cobertura y correcciones del análisis

Se buscaron los bytes 0F B0/B1 en todas las secciones ejecutables PE de los archivos inventariados, además de llamadas directas a auxiliares CAS reconocidos y a imports/thunks de InterlockedCompareExchange. Se encontraron 20300 coincidencias en 197 módulos PE tratados con restricciones de usuario. De ellas, 19.868 pisan campos HIGHLOW de reubicación y seis pertenecen a directorios PE declarados; no son sitios aceptados para reescritura. Los 426 casos restantes se documentan por dirección y SHA-256 en site-decisions.json.

La pasada desde entradas/exportaciones y flujo directo encontró 55 coincidencias CMPXCHG y 53 coincidencias dentro de operandos de otras instrucciones. Quedaron 318 sin demostrar mediante ese flujo. Esto es evidencia estática acotada: no alcanzar un sitio no prueba que sea un dato, y llegar desde una exportación no demuestra todos sus usos. Los auxiliares con patrón exacto y las funciones conocidas tienen evidencia adicional separada. Ningún módulo agotó el presupuesto de esta pasada.

Se reconocieron 17 auxiliares/thunks y se revisaron 50 llamadas. De las 14 regiones con un salto hacia atrás, nueve inicializan un enlace antes de publicar un nodo, dos recorren slots con un contador y tres cruzaban un límite de función; no eran bucles locales válidos. La variante de SHLWAPI con marco EBP se añadió a los patrones reconocidos. Se conservan por separado las convenciones cdecl y stdcall y la limpieza real de pila.

También se revisaron los segmentos de código de 1645 archivos NE, respetando USE16/USE32: 6388 segmentos, 45595623 bytes y 246 coincidencias crudas. No se convierten esas coincidencias en instrucciones por suposición. NE-review.json conserva segmento, modo y contexto. La revisión no demuestra todas las entradas segmentadas ni todo el código generado por controladores.

La cabecera PE Subsystem=NATIVE **no basta para decidir el privilegio de ejecución**. MTXDM.DLL de Me se trata como DLL de usuario y no puede recibir CLI. Esta corrección del análisis no exige retirar un CLI de MTXDM: las alternativas nuevas con CLI de R2/R3 corresponden a ACPI/NTKERN, no a esa DLL. SYS/VXD/PDR/MPD se excluyen de la clasificación de usuario; las demás extensiones conservan la restricción de no añadir instrucciones privilegiadas.

## Sustituciones existentes que se conservan

- MSJAVA.DLL de SE y Me: el bucle de intercambio fijo ya usa XCHG en la ruta 386. No calcula una suma ni depende de otra condición del algoritmo.
- WBEMCOMN.DLL de FE, SE y Me: XADD cuyo valor anterior se descarta ya usa LOCK ADD. Es una conversión de XADD; no se cuenta como una nueva conversión de CMPXCHG.
- KERNEL32!InterlockedExchange ya usa XCHG en los tres originales. InterlockedCompareExchange conserva su comparación; un auxiliar reutilizable no puede convertirse globalmente en intercambio incondicional.
- Se mantiene el selector: 386 toma la alternativa; 486 sin CPUID se reconoce mediante AC y conserva las instrucciones nativas; 486 con CPUID y Pentium también toman la ruta nativa. No se añaden CLI/STI en usuario.

## Casos descartados con contraejemplos

| Archivo y dirección RVA | Sustitución descartada | Diferencia comprobada |
| --- | --- | --- |
| ODBC32 SE, 0x8494 | LOCK INC | Con 0x3fe→0x3ff antes de la operación, el original vuelve a comprobar el límite y conserva 0x3ff; INC escribe 0x400. |
| ODBC32 SE, 0x84fc | XCHG por cero | Con 1→2 antes de actualizar, el original conserva 2; XCHG lo borra. |
| MSDART32 Me, 0x1ef2 | XCHG y después inicializar el enlace | Un lector puede observar el nodo publicado con un enlace sin inicializar, aunque el estado final coincida. |
| ODBC32 SE 0x22459 / Me 0x2ca29 | XCHG por uno | La ruta lenta usa InterlockedIncrement sobre el mismo campo: 2 es un valor posible. CAS 0→1 conserva 2; XCHG lo convierte en 1. |
| SHLWAPI Me, 0x2af72 | XCHG del búfer global | El perdedor llama LocalFree sobre su búfer candidato. Publicarlo incondicionalmente dejaría un puntero global colgante. |

rejected-replacements-tests.json contiene los cinco grupos de contraejemplos. Se ejecutan fragmentos binarios originales y candidatos deliberadamente ingenuos en memoria del emulador; **ninguno de esos candidatos se aplicó a archivos de Windows o a las ISO**. En SHLWAPI se comprueba el puntero y se lee la rama original hacia LocalFree; no se emula el heap completo de Windows.

Los restantes casos de ESSHARED, ODBC y MTXDM incluyen comprobaciones de estado, campos de bits, esperas y rutas lentas. Los enlaces de MSADCE/MSADO15/MSADOMD/MSADRH15/MSJRO/SQLOLEDB y otros conservan la inicialización previa a publicación. Ignorar el valor devuelto no convierte por sí solo una escritura condicional en una incondicional.

## Pruebas nuevas

La entrada a usuario se realiza con IRETD y descriptores GDT de DPL 3; no es una etiqueta CS modificada sin transición de privilegio. CPL=3 e IOPL=0. Como controles, CLI, STI y HLT generan #GP(13), y POPFD no puede borrar IF.

| Sistema | Binario real | Comparaciones |
| --- | --- | --- |
| 98se | MSJAVA.DLL | 4096 |
| me | MSJAVA.DLL | 4096 |
| 98fe | WBEMCOMN.DLL | 4096 |
| 98se | WBEMCOMN.DLL | 4096 |
| me | WBEMCOMN.DLL | 4096 |

Total: **20.480 comparaciones de binarios reales**. Incluyen cuatro perfiles de CPU, dos estados de banderas con IF=0/1, cuatro alineaciones, valores límite e interferencia de memoria antes de la operación atómica. En el intercambio fijo se fuerza el fallo del primer CMPXCHG y su reintento. Se comparan registros generales, EFLAGS, memoria destino y pila viva. Los binarios probados siguen siendo los que usa R3; sus hashes constan en CPL3-tests.json.

Se probaron además 3.456 comparaciones sintéticas de INC/DEC/ADD/SUB/AND/OR/XOR/NOT/NEG/BTS/BTR/BTC, con resultados completos muertos, y 864 de BTS/BTR/BTC que devuelven expresamente el bit anterior mediante CF. Total sintético: **4.320**. Estas plantillas no representan sitios nuevos de Windows. Registros, banderas o variables locales vivos, índices de bit variables, direcciones MMIO o condiciones del algoritmo requieren su propia demostración.

El desensamblado de 358 bloques PE generados de usuario, 10.721 instrucciones, no encontró CLI/STI/HLT. Incluye guardas y bytes explícitos de alternativas R2/R3. Los campos v2 fallback-copy vacíos remiten a auxiliares antiguos y no se cuentan como cuerpos completos auditados; NE/LE quedan fuera de esta comprobación concreta de manifiestos.

## Archivos, reproducción y límites

Las tres ISO R3 conservan exactamente sus hashes. No se reconstruyen CAB ni medios porque no hay nuevos cambios de instrucciones. Se actualizan estos informes, los README de R3 y su paquete de fuentes/documentación. ISO-unchanged.json y summary.json identifican los medios. No se agrega información personal ni una clave al medio.

Fuentes en source/: ejecutar win9x-user-cas-audit.py, win9x-user-boundaries.py, win9x-user-cpl3-tests.py, win9x-user-bit-results.py, win9x-user-counterexamples.py, win9x-user-privilege-audit.py y el finalizador. Los scripts auxiliares conservan correcciones parciales reproducibles. Se necesitan los binarios originales, manifiestos y dependencias Python del laboratorio existente.

No hubo arranques ni instalaciones nuevos en 86Box durante esta revisión. Unicorn no emula aquí el planificador, el despachador de excepciones ni todos los dispositivos de Windows. Los imports/callbacks indirectos, código generado, contenedores opcionales anidados y límites de instrucciones no resueltos impiden afirmar que todos los caminos de todos los componentes estén demostrados. Las condiciones y el manejo de ejecución existentes se conservan; no se hace una sustitución ciega.

Referencias de semántica de las API: [InterlockedCompareExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedcompareexchange), [InterlockedExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedexchange). Los sitios y resultados específicos proceden de los archivos locales identificados por hash; las páginas actuales no se usan para inferir la disponibilidad histórica de una API.
