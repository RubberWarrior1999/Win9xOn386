# Windows 98 FE / 98 SE / Me — investigación de optimización 386 R6 / R6e

Revisión experimental. Se conservan R5 y los prototipos e ISO R6 anteriores. R6d añade el inicializador ACPI sin crecimiento. No se integran fusiones nuevas de pares BSWAP ni simplificaciones booleanas pendientes de demostrar sus banderas, entradas y estados ante excepciones.

Entrega más reciente: **R6e**, con tres sustituciones aritméticas GLU por sistema. La revisión final ante excepciones supera las compilaciones anteriores de cinco sitios.

## Cambios implementados

replacement-ledger.json contiene archivos, hashes, direcciones, bytes originales y sustituciones durante la carga. Los cambios nuevos se seleccionan una vez al cargar el módulo. El test de AC distingue el 386 de un 486 sin CPUID; el 486 y superiores conservan su ruta nativa anterior. Permanecen los auxiliares que pueden necesitar las rutas nativas o de fallo del inicializador.

- 1394BUS.SYS: 18 entradas BSWAP por sistema, 54 en total, pasan directamente al auxiliar 386 existente. Se evita un salto y la comprobación de CPU por ejecución. No se reintegra el cuerpo BSWAP. El inicializador y sus enlaces de una sola ejecución ocupan 420 de 612 bytes de relleno reservado por archivo; crecimiento cero. Las rutas nativas previas se mantienen.
- ACPI.SYS: un bucle de 24 bytes por sistema recibe el cuerpo OR protegido existente. MOV ECX,inmediato pasa a LEA ECX,[desplazamiento absoluto], aprovechando su único byte sobrante sin ejecutar NOP. El puntero se copia desde el auxiliar ya reubicado. Se evitan tres transferencias por ejecución. El inicializador R6d usa 88 de 99 bytes reservados, sin crecimiento: conserva ES, lo iguala temporalmente a DS para MOVSW/REP MOVSD, limpia DF durante la copia y restaura registros, segmentos y EFLAGS. El inicializador R6 anterior de 327 bytes se conserva. El contrato sigue siendo un procesador, RAM ordinaria residente sin fallos, pila residente y DS plano del controlador original. No cubre MMIO, DMA/NMI ni manejadores arbitrarios de fallos.
- WBEMCOMN.DLL: tres auxiliares vuelven al sitio original. F0 0F C1 01 33 C0, LOCK XADD [ECX],EAX; XOR EAX,EAX, devuelve un valor anterior que se descarta. F0 01 41 00 33 C0, LOCK ADD [ECX+0],EAX; XOR EAX,EAX, ocupa exactamente seis bytes. Se mantiene una sola operación atómica, la misma dirección DS y las banderas definidas. No se añade CLI al modo usuario. Si VirtualProtect falla, permanece el camino anterior. El archivo crece por importaciones e inicialización; sus 31 bytes conocidos de relleno no bastan para el conjunto.
- GLU32.DLL: tres IMUL de tres bytes por sistema se convierten en LEA de tres bytes para el 386. Se conservan las instrucciones anteriores en disco y para el 486. Los registros, reubicaciones y pruebas de banderas están documentados por sitio. Crece el código de inicialización; no hay selector por operación.

Totales: seis auxiliares reintegrados, 54 desvíos de selección evitados y 72 aristas de transferencia evitadas por los caminos correspondientes, 54 + 6x3. No son 72 cuerpos de trampolín borrados. No se elimina físicamente ningún auxiliar ni se comparte uno añadiendo llamadas. NOP ejecutados eliminados: cero. Se consumen seis bytes sobrantes mediante codificaciones reales. BSWAP y ACPI reutilizan 1.524 bytes de relleno en seis archivos sin agrandarlos; quedan 609 bytes en esas reservas concretas. CMPXCHG8B e INVLPG no reciben espacio nuevo.

## Mapa de ocupación y referencias

space-map cubre 61 módulos; se encontró metadato de procedencia coincidente para 54, con 1.557 selectores y 50.274 bytes de relleno. No todo ese espacio está aprobado para reutilizarse. Se distinguen selectores, copias nativas, auxiliares, relleno y regiones sin clasificación suficiente. Un auxiliar potencialmente obsoleto en el 386 se conserva si sigue siendo necesario para otro procesador, para un fallo de inicialización o por referencias pendientes.

Las reservas seleccionadas se comprueban contra las plantillas exactas, salidas incondicionales, destinos directos, exportaciones, reubicaciones y punteros literales RVA/VA. La prueba de propiedad corresponde al generador del parche; no equivale a resolver todas las direcciones calculadas del sistema operativo. No se reutilizan ceros, CC o NOP solo por su apariencia. Sigue pendiente parte del flujo indirecto.

## Auditoría aritmética y booleana

Se revisan 5.498 hashes únicos y bloques ejecutables declarados PE/NE/LE/W3 sin compresión. La decodificación lineal también puede incluir datos y firmware; las coincidencias no son todas instrucciones ejecutadas. MUL e IMUL de resultado doble permanecen intactos sin prueba de la mitad alta. plans-v4 genera cadenas de suma/desplazamiento y descomposiciones con signo para constantes reales; su gramática acotada no demuestra optimalidad global. Hay 145 prototipos IMUL de tamaño exacto y tres más cortos elegibles bajo sus pruebas locales; 80 casos de constantes cargadas en registros requieren demostrar dominancia en todas las entradas. Aquí solo se integran los nueve sitios GLU indicados.

La síntesis corregida pasó 336.174 comparaciones en 3.909 formas/codificaciones. Una prueba anterior detectó LEA USE16 codificada erróneamente como dirección absoluta: se corrigieron 66/67 y se interpretaron simbólicamente los bytes decodificados. Ningún candidato afectado entró en una ISO. También se corrigió la revisión IMUL+suma para USE16, ESP como índice y alias del destino como sumando. Sus 13.181 ventanas siguen siendo candidatos.

boolean-catalog contiene 89 demostraciones Z3 de datos de 8/16/32 bits: De Morgan, doble negación, idempotencia, absorción, complemento, identidad/dominación, asociación/conmutación, distribución, cancelación XOR, condicional/bicondicional y conmutación con BSWAP. boolean-v2 revisa hasta ocho operaciones consecutivas de máscaras/bits/BSWAP, normaliza constantes y registros parciales y guarda consultas SMT y diferencias de banderas. No se considera agotado el análisis de registros auxiliares y secuencias no adyacentes. Bytes recuperados físicamente por esta auditoría booleana: cero. Una bandera indefinida exige sobrescritura definida antes de cualquier observador o fallo. No se elimina TEST, AND, OR o XOR si sus banderas siguen vivas. Se excluyen de este análisis de registros los accesos a memoria, LOCK y concurrencia.

## Pares BSWAP y excepciones

La búsqueda acotada encontró 1.895 comienzos crudos en 280 módulos únicos, 887 con evidencia de límite de instrucción, y 697 ventanas de pares solapadas; 647 utilizan el mismo registro y 645 cruzan posibles puntos de excepción. Esa evidencia no resuelve todas las entradas indirectas. DIBENG y TCPIP siguen sin fusiones aprobadas; las coincidencias crudas de VGA no demuestran BSWAP ejecutable. No se importa por analogía una transformación de NT4, XP o Server 2003.

exception-checkpoints.json ejecuta dos contraejemplos: eliminar BSWAP antes de un MOV que sobrescribe EAX cambia EAX si el MOV falla, incluso conservando su EIP; compartir PUSHFD/POPFD a través de un acceso cambia ESP observable. Igualdad al terminar y mantener la dirección de una escritura no bastan. Instrucciones desconocidas, x87/MMX, privilegios y trampas de depuración o búsqueda de código requieren pruebas adicionales. No se fusiona ningún grupo pendiente.

## Pruebas y rendimiento

Las pruebas cubren 386, 486 sin CPUID, 486 con CPUID y Pentium, bases reubicadas, registros, EFLAGS/IF, pila viva y memoria. ACPI incluye 12.288 comparaciones de bloques, 24 inicializadores y 96 inicializadores con ES no plano y distinto de DS y DF activo. BSWAP: 3.456 bloques y 24 inicializadores. XADD: 2.704 bloques y 768 inicializadores. Codificaciones equivalentes: 76 pares, 608 comparaciones, seis casos de permisos y tres reintentos COW modelados con segmentos no planos. Unicorn no demuestra por sí solo todo COW ni atomicidad multiprocesador.

La primera tabla mide 500 ejecuciones de bloques reales en el Am386 DX-40 con PIT. Incluye la sobrecarga común; los enlaces del inicializador se ejecutan una sola vez fuera del intervalo. La segunda es una calibración sintética, no un sitio sustituido en Windows: AND EAX,0xffff; AND EAX,0xff pasa a AND EAX,0xff, con 1.000 llamadas y 16 muestras por variante. Las formas ADD con desplazamiento cero y SIB sin índice dieron ambas la misma mediana de 789 ticks que la forma corta en esa prueba concreta del intérprete.

Intel documenta dos ciclos nominales para operaciones lógicas, ADD/SUB y LEA de registros y tres para SHL inmediato. IMUL tiene tiempo variable: no se usa un valor fijo universal de nueve ciclos. Las tablas Intel asumen instrucciones ya buscadas/decodificadas sin esperas. Los cargos del intérprete de 86Box y las mediciones PIT son capas diferentes. El árbol local del emulador cambia en otro proyecto; sus hashes no prueban por sí solos la procedencia exacta del ejecutable. El resultado dentro de Windows mediante GetTickCount también se informa por separado.

FE y Me arrancaron copias privadas y LoadLibrary comprobó las tres sustituciones GLU cargadas. Sus instalaciones base son anteriores al medio R5 completo; los controladores opcionales ausentes o no cargados no quedan certificados por ese arranque. No se afirma una instalación nueva completa R6e ni pruebas reales de hardware ACPI/1394. No apareció el disco instalado de SE tras repetir Descargas/Drive; se regeneró su ISO, pero falta su carga instalada. En las pruebas GDI previas, FE dio los nueve tiempos idénticos y Me diferencias inconsistentes de un tick de 5 ms. No hay una aceleración global de Windows demostrada.

## CAB e ISO

Se reconstruyen carpetas lógicas CAB manteniendo nombres, continuaciones y pertenencia, ajustando tamaños y desplazamientos. FDI extrae todos los miembros de cada carpeta modificada, incluidos los no cambiados. La extracción completa del medio principal antes/después se refleja abajo; las cabeceras reservadas se verifican aparte. CATALOG.CAB de Me no es MSCF y conserva sus bytes. La comprobación R6e compone el resultado completo R6 con la extracción completa de las carpetas modificadas posteriores de ACPI, importaciones compactas y GLU estricto. FDI del host no equivale a ejecutar Setup.

Los informes ISO-build.json comprueban todos los archivos previos en ISO9660 y Joliet y el disco interactivo El Torito de 1,44 MB byte por byte. Nombre, organización y clave siguen siendo interactivos. Las ISO R5/R6 se conservan; las nuevas R6e se llaman experimental. Sus hashes están en media-e/ISO-build.json. No se modificaron los discos instalados originales.

| Bloque | Ticks PIT anteriores | Ticks PIT nuevos | Relación |
|---|---:|---:|---:|
| BSWAP | 3578 | 1192 | 3.002x |
| XADD | 3474 | 789 | 4.403x |
| CMPXCHG caller / ACPI | 3847 | 1162 | 3.311x |

| CPU | Ticks PIT anteriores | Ticks PIT nuevos | Reducción de tiempo |
|---|---:|---:|---:|
| Am386DX 40 | 1252 | 1192 | 4.79% |
| i486DX2 66 | 270 | 252 | 6.67% |
| iDX4 100 | 181 | 169 | 6.63% |
| Am5x86 133 (P75) | 136 | 127 | 6.62% |

| Sistema | CAB MSCF | Instancias de archivo | Estado |
|---|---:|---:|---|
| 98fe | 71 | 6491 | verificado |
| 98se | 77 | 6980 | verificado |
| me | 24 | 6670 | verificado |

## Evidencias y reproducción

replacement-ledger.json contiene bytes, sitios y hashes; timing-summary.json separa las tres capas de tiempo; CAB-complete-summary.json indica cobertura y sistemas pendientes. Los JSON, las consultas SMT y source conservan las pruebas. Los scripts dependen de los manifiestos R2–R5, originales y bibliotecas Python conservados; el paquete de fuentes no es una distribución autónoma de Windows. Se guardan los intentos fallidos de USE16, captura antes de producirse vídeo, CMOS/A20, adaptador inicial Z3 y revisiones de empaquetado/ES de ACPI. Se dan cantidades exactas de comparaciones; no se inventa un total histórico de todos los intentos manuales.

Referencias: [manual Intel 80386](https://pdos.csail.mit.edu/6.828/2018/readings/i386.pdf), [vectores de bits Z3](https://microsoft.github.io/z3guide/docs/theories/Bitvectors/), [formato CAB de Microsoft](https://download.microsoft.com/download/4/D/A/4DA14F27-B4EF-4170-A6E6-5B1EF85B1BAA/%5BMS-CAB%5D.pdf).

## Metadatos DLL compactos y cobertura final

R6d coloca los nuevos descriptores de importación inmediatamente después del inicializador, conserva símbolos/orden y actualiza los dos operandos de llamada a VirtualProtect. La reserva anterior de 4 KB no se ejecutaba. Cada una de seis DLL ocupa 4.096 bytes menos que en R6/R6c: 24.576 bytes recuperados, sin añadir instrucciones, selectores ni llamadas en los caminos frecuentes. Se comprobaron 1.536 inicializadores compactos y la carga real GLU en FE/Me. Los archivos aún crecen respecto al original/R2 porque requieren metadatos: GLU tiene solo 242 bytes finales en una sección de reubicaciones descartable y no ejecutable; WBEM no tiene cola cruda y solo hay 31 bytes conocidos de relleno de selector. No se reutilizan cambiando permisos nativos. El relleno de archivo nuevo se distingue del espacio antiguo recuperado.

La auditoría unaria terminó los 5.498 módulos sin errores: 145.427 ventanas solapadas, 18.976 con las banderas cambiadas sobrescritas y 6.117 con evidencia de límite NE/LE. No son sustituciones aprobadas. La pasada entre registros terminó los mismos módulos con 458 ventanas: 328 idempotencias, 53 cancelaciones XOR, 72 TEST/CMP repetidos y cinco absorciones. No encontró pares de bits adyacentes ni patrones De Morgan de cinco operaciones coincidentes; sus 18 pruebas de datos/CF y 24 de banderas forman una biblioteca comprobada de candidatos. Otras 32 identidades universales de normalización permiten certificar máscaras concretas por composición. Sigue abierto el flujo indirecto/no adyacente restante.

La reducción DLL desplazó un corte de trama comprimida. El primer CAB FE omitió un miembro al extraerlo y se rechazó antes de crear las ISO R6d. Se probaron cortes próximos contra todos los miembros: el 60 pasó GLU y el 61 WBEM. Pasaron los 137 miembros finales de carpetas modificadas. La comprobación completa previa cubre 20.141 miembros de 172 CAB MSCF, y el cambio ACPI otros 242 miembros de carpetas modificadas.

La primera ISO R6b conservaba CAB antiguos y se detectó mediante la verificación independiente. R6c corrigió la selección; R6d añade importaciones compactas. Usa R6e e iso-payload-R6e/verification.json. Se mantienen los artefactos anteriores.

La validación final cubre 29.401 formas de candidatos binarios y 108 formas sintéticas de la biblioteca de bits: 29.509 en total, con 1.062.324 comparaciones de registros completos y banderas proyectadas. Ambas búsquedas estaban terminadas. No apareció ningún acceso adicional a memoria de operandos. El índice resuelve las 171.245 referencias a 30.188 pruebas distintas, sin identificadores ausentes. En informes tempranos, el campo smt2_sha256 era un identificador derivado de la receta; boolean-v2/proof-index.json proporciona el hash real de la consulta y conserva la evidencia original. La ocupación final, incluidos los nuevos módulos GLU, está en los 64 archivos de space-map-final.

## Corrección final ante excepciones: usa R6e

El inicializador GLU de R6–R6d seleccionaba cinco sitios mediante una prueba ordinaria de banderas. La revisión final con el análisis estricto rechazó las RVA 0x16FF8 y 0x1704E (94200 y 94286): el ADD EAX,[EBP+0xC] siguiente puede fallar antes de sobrescribir EFLAGS. Las pruebas con bytes originales muestran el mismo EIP y EAX, pero CF/OF diferentes. R6e conserva esas dos IMUL por 3. Solo sustituye IMUL por 5 en 0x13646, 0x1364C y 0xF4ED: tres por sistema, nueve en total. Se comprobó la imagen final con las tres sustituciones simultáneas: las seis banderas aritméticas se sobrescriben antes de un posible fallo de operandos/privilegios y se permanece en la misma página ejecutable hasta entonces. Los dos sitios retirados permanecen intactos en los 768 escenarios del inicializador. Las cargas reales R6e en FE/Me comprueban las tres sustituciones. Las cargas antiguas de cinco sitios demostraban carga, no equivalencia ante fallos intermedios; se conservan como historial y quedan superadas. Sigue sin certificarse la reconstrucción de contexto de depuración/breakpoints asíncronos. Los cambios R5 se mantienen como base y no quedan certificados retrospectivamente para todos los estados de excepción.

La búsqueda final de SE revisó además 105 imágenes grandes y 248 referencias HDD con lectores FAT16/FAT32, sin encontrar su instalación. La reconstrucción GLU final R6e verifica otros 76 miembros de carpetas modificadas.
