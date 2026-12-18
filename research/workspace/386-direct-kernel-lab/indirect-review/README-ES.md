# Seguimiento de caminos indirectos y CAS a constantes: FE, SE y Me

Fecha: 2 de diciembre de 2026. Se amplió la revisión de los tres sistemas. **No se aplicaron cambios nuevos a binarios de Windows ni a las ISO R3.** Los hallazgos descartan datos que parecían instrucciones y distinguen candidatos de sustituciones demostradas.

## Caminos indirectos y coincidencias pendientes

Se revisaron 126 módulos PE que todavía tenían coincidencias sin seguir, 105 módulos NE con candidatos y 44 controladores LE. El inventario consolidado contiene 811 posiciones: 426 PE, 246 NE y 139 LE. Los archivos, offsets/segmentos/objetos y hashes están en site-status.csv y site-status.json.

PE-indirect.json conserva entradas/exportaciones, punteros iniciales, propagación local conservadora de registros y tablas de direcciones reubicadas. Los destinos tomados de campos HIGHLOW se mantienen en un nivel separado de evidencia: un puntero a .text puede apuntar a datos. PE-literal-pointers.json incorpora direcciones de callbacks construidas con constantes, útiles también en EXE sin reubicaciones. Llegar por una hipótesis de puntero no autoriza por sí solo a parchear.

En NE se corrigió una omisión del rastreo: un fixup **solo de selector** conserva el offset contiguo, en lugar de dirigir toda llamada al offset cero. Nueve instrucciones lejanas reales, tres por sistema, validaron esa conservación en fixtures de segmentación. Se distinguieron 119 coincidencias dentro de otras instrucciones y 22 sobre campos de fixup; 93 de las primeras tienen contexto desde entradas/transferencias internas y 26 solo desde destinos de puntero. Las tablas CS acotadas se reconocen cuando hay prueba del índice. La tabla de WIN87EM con índices 0..12 se verificó con 42 casos entre los tres sistemas, incluida una salida por índice 13. Esto no resuelve todos los caminos internos del emulador de coma flotante.

En LE se siguieron entradas DDB, tablas de servicios, fixups internos y celdas de puntero indirecto. Los cuatro bytes tras INT 20h se tratan como datos de servicio. Las referencias indexadas sin límite demostrado quedan como candidatas, no como listas completas de destinos.

### 92 coincidencias con función de datos comprobada

| Grupo | Coincidencias | Evidencia |
| --- | ---: | --- |
| SMC8100, T20N3, T30N3 y CTNDW | 41 | Lectores/decodificadores/checksum originales sobre firmware, con ayudantes de hardware simulados. |
| DSOUND3D de SE y Me | 40 | Exportación CafBiquadCoeffs, resolución del símbolo por DSOUND y lectura como coeficientes de cuatro bytes. |
| DPVVOX de Me | 10 | Dos tablas de 321 cosenos; se comprobaron los 642 valores y se cargaron las diez posiciones como floats con instrucciones del codec. |
| SCSIPORT de Me | 1 | El supuesto BSWAP ESP cruza el último byte de una tabla de seis comandos y el relleno CC siguiente. El lector pasó los 256 valores de entrada. |

Los nueve lectores de T20N3/T30N3/CTNDW produjeron exactamente los 24.576 bytes de carga útil esperados por fixture; dos fixtures SMC leyeron su bloque de checksum de 8 KiB. No se realizó E/S real. En DSOUND3D, las 40 lecturas usan un fragmento original del lector de Me: 28 con su propia tabla y 12 como fixture del formato de SE. El consumidor nativo de SE también resuelve el mismo símbolo; no se presenta ese fixture cruzado como una ejecución completa del motor SE.

KERNEL32!InterlockedCompareExchange se comprobó mediante sus ranuras de puntero reales en CPL 3/IOPL 0: seis aterrizajes entre FE, SE y Me, tanto al destino inicial como al auxiliar CAS seleccionado. Solo se verificó el salto; no se ejecutó todo el despachador de servicios de Windows. Cinco operaciones condicionales adicionales de ADO/JRO se contrastaron con un candidato MOV/XCHG del mismo tamaño en diez casos: el valor devuelto puede coincidir mientras la escritura en memoria es incorrecta.

## CAS que escriben cero u otra constante fija

Esta comprobación es independiente de la anterior. Se analizaron constantes en registros y variables locales, argumentos de 50 llamadas de usuario a auxiliares/imports, y 105 llamadas CompareExchange de controladores, incluidas variantes de 64 bits que no pueden reducirse a un XCHG de 32 bits. El análisis de constantes sobre caminos acotados genera candidatos; una asignación en un camino no demuestra que domine todas las vueltas del bucle.

La búsqueda produjo 17 candidatos inline de usuario; dos eran datos de coseno de DPVVOX, quedando 15 operaciones condicionadas de ESSHARED, ODBC y MTXDM, con 0 o 0x400. Hay siete llamadas con argumento de intercambio constante, con 0 o 1; algunas no son bucles. Se distinguió el valor escrito del comparando: PUSH 0 seguido de PUSH 1 puede representar comparar con cero y escribir uno, no escribir cero.

| Caso | Resultado de la revisión |
| --- | --- |
| ESSHARED/ODBC/MTXDM, 0 y 0x400 | Conservan comprobaciones de contadores, estados, esperas o condiciones dentro de la vuelta. No se convierten en intercambio incondicional. |
| ODBC, constante 1 en slots | La ruta lenta incrementa el mismo campo; el valor 2 es posible. XCHG por 1 lo destruiría. |
| KSCLOCKF/KSPROXY/KSTVTUNE | Se encontraron llamadas condicionales con 0/1; no se demostró un dominio cerrado de estados que permita cambiarlas. |
| HIDCLASS, constante 1 | El propio código distingue 0, 1 y 2. No es válido asumir que el estado solo es booleano. |
| ACPI/KS | Los bucles tienen estados, efectos adicionales o valores dependientes del camino. La presencia de una constante en un camino no basta. |
| NTKERN Me, 0xabac929c | Marcador fijo en una operación condicional sin bucle de reintento puro. |
| RT.SYS Me, cero, RVA 0x1e96 | Candidato interesante para vaciar una lista, pendiente del contrato de sus llamadores; no adoptado. |

En RT.SYS se siguieron las seis referencias directas al campo global de cabecera y los dos llamadores directos de la rutina de vaciado. El productor publica nodos con CAS. El experimento XCHG coincide sin interferencia y con una inserción antes del primer intento. Sin embargo, si la cabecera pasa a cero en ese punto, el original conserva en ESI la lista previamente observada y el candidato selecciona cero. No se ha demostrado que un contrato de consumidor único/serialización excluya ese caso. Se conserva el algoritmo original; no se aplica una optimización basada en una suposición sin comprobar.

También se probó expresamente CompareExchange(ptr,0,0): conserva una memoria inicialmente distinta de cero, mientras XCHG por cero la borra. Es un contraejemplo a convertir cualquier escritura constante sin analizar la comparación.

### Cuándo sí funciona XCHG

Un bucle de reintento puro con dirección estable, constante estable y comparación usada solo para reintentar puede usar XCHG y devolver el valor anterior. Se ejecutaron **6.912 comparaciones sintéticas en CPL 3/IOPL 0** para 0, 1, -1, 0x400, 0x80000000 y 0xabac929c, con registros/banderas/pila/memoria, alineaciones e interferencia antes de la operación. La prueba reproduce las banderas del CAS exitoso cuando son observables. Son plantillas, no sitios nuevos de Windows.

Los intercambios fijos ya convertidos de MSJAVA y NTKERN siguen admitiendo que el llamador pase una constante. Se conservan los selectores 386/486+, el tratamiento de usuario y la restauración del IF de entrada en los auxiliares protegidos de kernel. Ninguna de las plantillas o variantes experimentales de este seguimiento se escribió a Windows.

## Pendientes y medios

El inventario consolidado conserva 11 posiciones PE, 105 NE y 58 LE con límite o camino todavía sin resolver, además de 293 contextos tentativos de flujo por punteros registrados por separado. Son coincidencias o hipótesis, no ese número de instrucciones incompatibles demostradas. Entre los casos pendientes hay tablas/plantillas gráficas ATI, caminos de callbacks y coincidencias de audio/otros programas sin un lector o entrada suficiente. No se afirma una conversión exhaustiva de todos los controladores ni de todos los contenedores opcionales anidados.

Las tres ISO R3 conservan exactamente sus hashes (ISO-unchanged.json). Se actualizan los informes, fuentes, documentación en ambos idiomas y el ZIP existente. Hubo **cero arranques o instalaciones nuevos de 86Box** en esta revisión. Las pruebas son de instrucciones y datos aislados, con ayudantes simulados; no sustituyen pruebas del dispositivo ni del planificador completo de Windows.

Para reproducir hacen falta los originales y dependencias del laboratorio existente. Fuentes en source/: rastreadores PE/NE/LE y literales, fixtures de firmware/audio/selector/despacho, comprobaciones de constantes y finalizador. El wrapper win9x-fixed-cas-audit.py deriva el escáner general del escáner base de cero, ambos incluidos en fixed-cas-review/source. Las cachés temporales de instrucciones no forman parte del paquete: el rastreador PE las regenera.

Referencias primarias de formato/semántica: [Open Watcom NE structures](https://github.com/open-watcom/open-watcom-v2/blob/master/bld/watcom/h/exeos2.h), [Wine NE loader](https://github.com/wine-mirror/wine/blob/master/dlls/krnl386.exe16/ne_segment.c), [InterlockedCompareExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedcompareexchange), [InterlockedExchange](https://learn.microsoft.com/en-us/windows/win32/api/winnt/nf-winnt-interlockedexchange). Los archivos y resultados específicos se apoyan en los hashes y evidencias locales, sin inferir la disponibilidad histórica de una API a partir de su documentación actual.
