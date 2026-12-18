# Parches de Windows Me para un Am386DX

Windows Me 4.90.3000 llegó al escritorio normal en un Am386DX emulado a 40 MHz con 32 MB de RAM y volvió al escritorio después de un reinicio observado. Para conseguirlo se necesitaron el parche del instalador, catorce etapas de parche binario del sistema, cambios de recuperación y arranque, y reparación de registros COM y Java interrumpidos. Se conservaron el disco de instalación original y los medios.

El registro histórico comprende el trabajo hasta el 5 de octubre de 2026; la actualización del 6 de octubre añade detección real, nombre automático e ISO revisadas. La CPU sigue configurada como `am386dx`, 40.000.000 Hz, recompilación dinámica desactivada, ASUS ISA-386C, 387 configurado y VGA ISA. El trabajo inicial utilizó 86Box 5.2 build 8000; la copia final de diagnóstico utiliza 86Box 7.0 de desarrollo, build 10294. Se omiten las claves de producto.

## Recuentos históricos de instrucciones hasta el 5 de octubre de 2026

Cuatro cifras describen aspectos diferentes del parche:

- Se sustituyeron o evitaron **72 instancias estáticas de instrucciones incompatibles**: **41 CMPXCHG, 16 XADD y 15 BSWAP**. Una CMPXCHG de MSJAVA es preventiva. Las otras 71 pertenecen a componentes parcheados después de capturar fallos de CPU; no se observó fallar individualmente cada instancia adicional de esos componentes.
- Hay **73 puntos de parche del sistema**: los correspondientes a esas 72 sustituciones o desvíos y el bloque reubicado de MSOERT2. El instalador añade un punto, para **74 puntos** en conjunto.
- En las entradas del sistema cambian efectivamente los bytes de **155 instrucciones originales**; con el instalador son **156 instrucciones originales con al menos un byte de codificación diferente**. Incluye instrucciones compatibles sobrescritas al añadir desvíos, no solo los opcodes incompatibles.
- Las regiones escritas en los puntos de entrada abarcan **157 posiciones de instrucciones originales del sistema**. Con el cambio del operando TEST del instalador son **158 posiciones**. Los dos MOV iniciales de la rutina MSJAVA reescrita conservan sus bytes, explicando la diferencia con 156. Incluye prólogos, instrucciones vecinas desplazadas e instrucciones parcialmente sobrescritas. No son 158 opcodes incompatibles.

Son recuentos estáticos de los parches finales registrados, no de ejecuciones ni de todas las instrucciones de Windows. `LOCK` es un prefijo, no otra instrucción. Algunos opcodes evitados permanecen físicamente en el cuerpo anterior de la función, pero su entrada parcheada ya no conduce a ellos.

Separando los prefijos, las 72 instancias son 5 CMPXCHG sin LOCK, 36 LOCK CMPXCHG, 4 XADD sin LOCK, 12 LOCK XADD y 15 BSWAP EAX. Es el desglose de las mismas 72 instancias, no objetivos adicionales.

El recuento de 158 excluye las instrucciones nuevas de puentes y trampolines, REGFIX, MBR de recuperación, cadenas de datos, cabeceras PE/LE y entradas de reubicación. No sería útil sumar esas categorías distintas en una sola cifra sin definirlas. [instruction-inventory.json](instruction-inventory.json) define el criterio; [instruction-sites.csv](instruction-sites.csv) enumera las regiones modificadas y su ensamblador original.

## Medio de instalación y cambio exacto

El origen es `Windows Me (101 - Retail Full).iso`, SHA256 `147316e775bb7f9394f8847fced5a082920278a9244d8fa124010eff20a7783a`. No contiene catálogo de arranque El Torito. Se preparó un disquete DOS con soporte de CD-ROM; la prueba inicial identificó Windows 98 DOS 7.1, versión 4.10.2222, y CD-ROM R:.

El binario de Setup Me es `WIN9X/W9XSETUP.BIN`. El rechazo temprano por familia ocurre antes de interpretar los parámetros, aunque su mensaje diga que el procesador no alcanza 150 MHz. Esa ruta comprueba banderas de familia, no un resultado medido de 150 MHz. `/NM` solo controla la comprobación opcional posterior.

| Elemento | Valor |
| --- | --- |
| Inicio de la instrucción en W9XSETUP.BIN | `0x341F` |
| Byte del operando modificado | `0x3423` |
| Offset del byte en la ISO | `0x9882C23` |
| Cambio | `06` a `02` |
| Instrucciones modificadas | 1 TEST |
| Bytes diferentes de la ISO | 1 |
| SHA256 de la ISO parcheada | `d81be503ee4340e105498a68e8e3ab06e86c2f6ce3a7c13f87e57585b565de0e` |

```asm
; Original: F6 06 C6 5C 06 0F 85 C0 01
test byte ptr [5CC6h], 06h
jne rechazo

; Parche: F6 06 C6 5C 02 0F 85 C0 01
test byte ptr [5CC6h], 02h
jne rechazo
```

La máscara sigue rechazando CPU286, permite CPU386 y conserva el salto. Pasaron ocho pruebas con banderas originales/parcheadas. La comparación completa de ISO verificó un byte distinto y la conservación del original. Se analizaron la escritura de la bandera `/NM` en `0x3849` y su comprobación en `0x3435`, pero no se modificaron.

El comando de Setup registrado es:

```text
R:\WIN9X\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

El archivo de respuestas inicialmente no tenía clave; el segundo intento desde cero incorporó localmente la clave proporcionada por el usuario. Se seleccionó instalación compacta. El disquete es un medio DOS auxiliar; los archivos de Windows instalado proceden del CD de Me.

## Primer fallo de copia y recuperación

La primera instalación desde cero, `install-386-v1`, llegó a Copying files al 10 %. Las muestras de CPU identificaron el cálculo CRC de SETUPX.DLL, con datos de `WIN_21.CAB` alrededor del offset `0x730000`. El helper de desplazamiento ejecutaba instrucciones con índices cambiantes. La lentitud y ausencia de escrituras no demostraban bloqueo; no se parcheó el algoritmo CRC.

Un reinicio espontáneo posterior dejó Invalid system disk: Setup había escrito el sector de arranque de la partición antes de instalar IO.SYS con datos. El MBR de recuperación inicialmente utilizaba el cambio de ese sector como indicador. Se revisó para arrancar desde el disquete DOS mientras no exista IO.SYS con contenido en la raíz, y desde el HDD cuando exista. El código de recuperación ocupa 171 bytes y conserva la tabla de particiones. Dos pruebas verificaron las rutas de disquete y HDD. No se identificó la causa exacta del reinicio espontáneo anterior.

Se conservó el disco v1. `install-386-v2` utilizó un disco FAT16 nuevo, el MBR revisado, la misma CPU y la misma ISO parcheada. Superó la clave y continuó copiando. Esto descarta un rechazo incondicional de esa clave en la segunda configuración; no explica el reinicio del primer disco.

## Etapas de parche del sistema y recuentos

RVA significa dirección relativa a la base de un módulo PE. Las ubicaciones de VMM y NTKERN son offsets de objetos LE, no RVA PE. La tabla cuenta regiones de entrada, instancias incompatibles y codificaciones originales que cambian efectivamente en las entradas. La columna de pruebas suma casos registrados de las versiones finales, no intentos de arranque del emulador.

| Etapa | Puntos | CMPXCHG | XADD | BSWAP | Codificaciones cambiadas | Casos |
| --- | --- | --- | --- | --- | --- | --- |
| VMM | 1 | 1 | 0 | 0 | 2 | 832 |
| NTKERN helpers | 5 | 2 | 3 | 0 | 8 | 4160 |
| NTKERN inline | 5 | 5 | 0 | 0 | 10 | 4160 |
| KERNEL32 | 4 | 1 | 3 | 0 | 4 | — |
| SHLWAPI | 1 | 1 | 0 | 0 | 3 | 832 |
| TCPIP BSWAP | 15 | 0 | 0 | 15 | 36 | 8400 |
| TCPIP XADD | 9 | 0 | 9 | 0 | 18 | 3600 |
| MSXML | 2 | 1 | 1 | 0 | 4 | 1304 |
| MSDART32 | 2 | 2 | 0 | 0 | 4 | 6656 |
| ODBC32 | 14 | 14 | 0 | 0 | 28 | 14336 |
| SQLOLEDB | 1 | 1 | 0 | 0 | 4 | 832 |
| MTXDM | 12 | 12 | 0 | 0 | 24 | 12288 |
| MSJAVA | 1 | 1 | 0 | 0 | 4 | 8256 |
| MSOERT2 | 1 | 0 | 0 | 0 | 6 | 8624 |
| **Total runtime** | **73** | **41** | **16** | **15** | **155** | **74280** |

### VMM y NTKERN dentro de VMM32.VXD

El primer arranque instalado volvía repetidamente a la BIOS. El estado de fallo conservado situó EIP en `C022D064`, donde VMM ejecutaba `CMPXCHG [ECX],EDX`. Se analizó el contenedor combinado VMM32 como W3/W4 con controladores LE internos; interpretar todo el archivo como código DOS lineal no sería evidencia válida.

Se desvió la función del objeto 18 de VMM, offset `1D70`, a un puente en `5E30`. Compara la memoria, escribe si hay igualdad y devuelve el valor anterior si no la hay. Utiliza PUSHFD/CLI y restaura IF y las banderas aritméticas. Su atomicidad presupone la única CPU emulada; no es una implementación multiprocesador.

El siguiente fallo fue `LOCK XADD [ECX],EAX` de NTKERN en `C002DBA5`. Se desviaron cinco helpers: exchange_spin en `EE1C`, decrement `EE25`, increment `EE30`, compare_exchange `EE40` y exchange_add `EE81`. Abarcan dos CMPXCHG y tres XADD. Los puentes utilizan cargas, escrituras, ADD/CMP y control de interrupciones admitidos en 386, preservando registros, pila, memoria y banderas comprobados.

Otro fallo de NTKERN en `C002A96E` identificó `LOCK CMPXCHG [EDX],ECX` inline. Se sustituyeron cinco instancias en `BB87`, `BBB8`, `BBFE`, `BC2E` y `BD7B`. Cada región de nueve bytes contiene CMPXCHG y MOV EAX,0; las decisiones JNE/INC posteriores permanecen en su sitio y reciben las banderas correctas.

Los contenedores W3 parcheados se empaquetaron como W4 y se descomprimieron de nuevo para comprobar igualdad exacta. VMM32 pasó de 1.044.352 a 1.121.141 bytes después del primer empaquetado; después a 1.121.266 y finalmente a 1.121.357. Buena parte del primer crecimiento corresponde al empaquetado, no a la misma cantidad de código nuevo. La primera escritura FAT necesitó nueve clústeres adicionales; las posteriores reutilizaron la asignación.

### KERNEL32 y SHLWAPI

Msgsrv32 informó de un error de KERNEL32 durante la configuración de hardware. La instrucción inválida capturada fue XADD en `BFF6431F`. Se desviaron cuatro rutas atómicas a los fallbacks NTKERN/VxD que ya existían en KERNEL32, sin ejecutar CLI desde modo usuario:

| Operación | RVA del punto | Bytes nuevos | RVA del fallback |
| --- | --- | --- | --- |
| Incremento | `431F` | `EB 05` | `4326` |
| Decremento | `4346` | `EB 05` | `434D` |
| Comparación e intercambio | `4383` | `EB 04` | `4389` |
| Intercambio y suma | `43B0` | `EB 04` | `43B6` |

Cambian exactamente ocho bytes. Se evitan tres XADD y una CMPXCHG. Esta etapa tiene verificación de bytes/destinos y evidencia de arranque real; no tiene un recuento independiente de pruebas semánticas.

Después ScanDisk falló en SHLWAPI, dirección `631972B1`, con LOCK CMPXCHG. Se desvió la entrada del helper RVA `172A5` a una zona de 168 bytes en `46358`, que incluye código, relleno y nombres de API. Resuelve KERNEL32.InterlockedCompareExchange usando imports existentes. El contrato de API preserva retorno, memoria, registros no volátiles y pila stdcall; no exige conservar registros volátiles ni banderas aritméticas. Después ScanDisk terminó.

### TCPIP.SYS

Un error de protección en `C29BED2F` correspondía a TCPIP RVA `13DAF`, BSWAP EAX. Se sustituyeron las quince instancias identificadas de BSWAP EAX de ese componente por:

```asm
pushfd
xchg al,ah
rol eax,16
xchg al,ah
popfd
; Ejecutar las instrucciones originales desplazadas y regresar.
```

Se restauran las banderas porque BSWAP no las modifica. Se desplazaron instrucciones vecinas completas a cada trampolín. El archivo original de 224.912 bytes pasó a 225.216. Se amplió la sección final .reloc, se hizo ejecutable y se conservó residente; su directorio original de reubicaciones permaneció intacto en esta etapa.

El siguiente error de protección, `C29D55E0`, fue LOCK XADD en RVA `2A660`. Se sustituyeron nueve instancias por código protegido de carga/suma/devolución del valor anterior, restaurando IF y banderas aritméticas y repitiendo las instrucciones desplazadas. El archivo final ocupa 225.632 bytes. La reubicación del operando PUSH absoluto del último punto se trasladó de `2A665` a `37146`; se añadió un bloque de reubicaciones de 12 bytes dentro del relleno disponible. Se preserva la pila activa; el espacio temporal debajo de ESP se excluye de la comparación semántica. Las pruebas de TCPIP suman 8.400 y 3.600, total 12.000.

### MSXML y componentes de acceso a datos

El C000001D original de MSXML en `77BED602` correspondía a CMPXCHG. Un filtro recursivo de excepciones de MSVCRT40 produjo síntomas secundarios de desbordamiento de pila y KERNEL32. Se desviaron dos helpers, RVA `D5F6` y `D608`, a KERNEL32.InterlockedCompareExchange e InterlockedExchangeAdd. Sus zonas añadidas ocupan 168 y 164 bytes, incluyendo cadenas y relleno. Para registros volátiles y banderas se promete el contrato de API.

MSDART32 falló en `79CD18A3`. Dos regiones de seis bytes en `18A3` y `1EF2` contienen LOCK CMPXCHG seguido de TEST/CMP. Los puentes preservan registros y repiten esas operaciones finales para que las ramas siguientes reciban las banderas correctas. El archivo conserva sus 24.848 bytes.

ODBC32 falló en `1F7D385D`. Catorce LOCK CMPXCHG llaman a un puente común y reconstruyen las banderas originales de CMPXCHG. El punto `2D325` necesitó tratamiento especial: el MOV siguiente también era destino de un salto corto. Se trasladó la entrada a `2D322`, desplazando el MOV EDX,[EBP-8] anterior. El destino del salto y la reubicación del MOV absoluto permanecen en su sitio. La zona añadida de .text ocupa 346 bytes de código y datos; no requiere imports nuevos ni cambiar el directorio de reubicaciones.

SQLOLEDB falló en `75371D2B`. Se desvió su helper RVA `1D1E` a un puente en `6459A` mediante InterlockedCompareExchange, como en SHLWAPI. La zona ocupada es de 168 bytes; imports, reubicaciones y tamaño permanecen intactos.

MTXDM falló en `69A25E1D`. Doce regiones de seis bytes, cada una LOCK CMPXCHG seguido de TEST/CMP, se desviaron mediante un helper en `6D16` y trampolines desde `A64C`. Se ampliaron las extensiones virtuales de .text y .reloc dentro del relleno cero existente; .reloc quedó ejecutable y residente. El archivo sigue ocupando 33.040 bytes y su directorio de reubicaciones no cambia.

### Cambio preventivo de MSJAVA

Una rutina de intercambio de 18 bytes en RVA `1860` utilizaba un bucle CMPXCHG. Se sustituyó por XCHG de memoria, atómico en el 386, reconstruyendo las banderas finales mediante CMP EAX,EAX:

```asm
; Original
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,[ecx]
reintento: cmpxchg [ecx],edx
jne reintento
ret 8

; Sustitución
mov ecx,[esp+4]
mov edx,[esp+8]
mov eax,edx
xchg [ecx],eax
cmp eax,eax
ret 8
nop
```

Pasaron los 8.256 casos registrados. Se conservan imports, exports, reubicaciones, tamaño y puntos CPUID. Este parche es **preventivo**: el despacho observado para 386 selecciona una ruta compatible existente, por lo que no se estableció que esta rutina causara la pantalla gris anterior.

### Reubicación de MSOERT2 y escritorio conseguido

Tras reparar COM/Java, Explorer y después Rundll32 mostraron independientemente C0000005 en MSOERT2, dirección `78A24FFC`, RVA `4FFC`, durante DLL_PROCESS_DETACH. El MOV de cinco bytes cruza un límite de página de instrucciones de 4 KiB. Los registros de excepción indican lectura de FFFFFFFF aunque el operando absoluto decodificado apunta a datos del módulo.

La corrección reubica el bloque de seis instrucciones y 26 bytes de `4FEF` a `E0A0`, conservando ambos MOV, ambos CMP y los destinos JNE; después vuelve a `5009`. En el origen se escribe JMP y relleno NOP. Las dos reubicaciones HIGHLOW de `4FF0` y `4FFD` pasan a `E0A1` y `E0AE`. Se actualizan un bloque de reubicación y tamaños virtuales de secciones; el archivo conserva sus 90.112 bytes, imports y exports.

Pasaron 8.624 comparaciones de registros, banderas y flujo, incluyendo otra base de carga. Una primera versión generada necesitó corregir el tamaño virtual de .reloc; el hash de la versión final instalada figura en el apéndice. La explicación por límite de página sigue siendo una hipótesis sobre la emulación/carga, no un defecto interno de 86Box demostrado. El parche evita ese límite conservando la operación; no omite la limpieza ni inventa el valor de lectura.

El primer arranque normal parcheado mostró el escritorio completo y Propiedades del sistema, con Me 4.90.3000 y 32 MB. Después se observó la transición escritorio → pantalla de Me → Explorer → escritorio, verificando un reinicio. No se observó el aviso MSOERT2 en ninguna de las dos sesiones parcheadas.

## Cambios de arranque y reparación de registros

Estos cambios auxiliares se cuentan aparte de las 72 instancias de opcodes incompatibles.

1. Configurar MSDOS.SYS en la copia de diagnóstico para arranque normal automático: BootMenu=1, BootMenuDefault=1, BootMenuDelay=3, BootWarn=0, BootSafe=0. Conservar atributos, tamaño y archivo previo. El modo seguro llegó a gráficos, pero Setup exigía modo normal para detectar dispositivos.
2. Observar que Setup completa hardware/ajustes e importación WMI. La importación registrada duró 332,740 segundos del invitado y creó un repositorio de 2.146.275 bytes. Los avisos WMI no demuestran fallo funcional sin una consulta; WMI no está validado exhaustivamente.
3. Investigar los rechazos de confianza del catálogo SFP. Cambiar el RTC de la copia a 2000-06-15 12:00 con sincronización desactivada, conservando disco, NVR y configuración. Las marcas de archivos confirman la fecha del invitado. Es una prueba de fecha; no se demostró que causara el fallo de confianza y no se parchearon certificados.
4. Identificar por PDB/comando la instalación interrumpida de `xmldso4.cab`. Restaurar su tarea JavaPkgMgr_Install como `386XMLRetry` en RunOnceEx\910, conservando la tarea DAJAVA. La edición estructurada CREG reutilizó los 654 bytes asignados; el registro restaurado ocupa 276. Se verificaron las demás claves y valores activos, tamaño y asignación FAT sin cambios.
5. Crear REGFIX.EXE para repetir registros DLL interrumpidos y registrar etapas/resultados en REGFIX.BIN. Las versiones iniciales se ejecutaban mediante WIN.INI run, demasiado tarde para reparar clases antes de RunOnceEx.
6. Cuando DAJAVA mostró Class not registered, utilizar temporalmente `SYSTEM.INI shell=C:\REGFIX.EXE`. Registrar seis DLL: MSXML, MSADO15, MSDASQL, SQLOLEDB, MSORCL32 y MSJAVA. Solo después de que todas devuelvan S_OK, instalar XMLDSO4 y DAJAVA secuencialmente.
7. El primer reparador como shell registró cinco DLL pero MSDASQL falló al cargar con error 1157. Su dependencia vecina MSDATL2.DLL existía. Cambiar el helper a `LoadLibraryExA(ruta_absoluta, NULL, LOAD_WITH_ALTERED_SEARCH_PATH)`, bandera 8, para buscar dependencias junto a la DLL cargada. No fue necesario reemplazar una DLL ausente.
8. Verificar resultados reales: las seis llamadas DllRegisterServer devolvieron S_OK, ambas validaciones de namespaces Java devolvieron cero y COMPLETE etapa 9 devolvió cero. La devolución de JavaPkgMgr_Install no se interpreta como HRESULT; se comprueban rutas del registro y paquetes reales.
9. Verificar cuatro namespaces XML y dos DirectAnimation. `PBVNHZBZ.ZIP` contiene 48 entradas XML y 155.995 bytes; `U331VRFJ.ZIP` contiene 169 entradas DirectAnimation y 558.142 bytes. Los CRC pasaron. Se comprobaron clases de dso, om, parser, util, dxmedia y rawcom.
10. Restaurar `SYSTEM.INI shell=Explorer.exe`, vaciar WIN.INI run y lanzar Explorer. El helper final permanece en disco pero no está configurado para ejecutarse al arrancar. El PE ocupa 13.312 bytes y su código 2.467. Quince pruebas finales de flujo abarcan éxito, DLL/export ausente, HRESULT/OLE fallido, namespace ausente y errores de registro de resultados.

Verificar registros y paquetes no demuestra el funcionamiento completo de todos los applets Java o proveedores de datos. Las pantallas grises se investigaron mediante muestras de CPU/PDB; grpconv.exe, dlimport.exe, Rundll32 wmp.inf y setupx ols.inf mostraron trabajo de primera sesión en curso. La entrada sintética al invitado fue poco fiable; se utilizaron controles nativos de 86Box y entrada física del usuario cuando estuvieron disponibles. No se modificó la implementación de instrucciones de CPU del emulador.

## Número de intentos y revisiones

| Medida | Recuento registrado |
| --- | --- |
| Instalaciones de Me desde cero | 2, v1 y v2 |
| Máquinas adicionales de prueba de arranque/Setup | 3, no instalaciones completas desde cero |
| Etapas de parche binario del instalador | 1 |
| Etapas de parche binario del sistema | 14 |
| Conjuntos de trazas de arranque conservados | 15 |
| Hashes distintos de REGFIX conservados | 5 |
| Reproducciones MSOERT2 anteriores a su parche | 2, Explorer y Rundll32 |
| Observaciones del escritorio parcheado | 2, incluyendo regreso tras reinicio |

No deben sumarse estas medidas para inventar un número de intentos. Un directorio de trazas puede contener muchas muestras; se reutilizaron archivos de trazas y algunos reinicios manuales no tienen registro separado. El **total exacto de todos los intentos de arranque/reinicio es desconocido**. Sí se verifican las dos instalaciones desde cero y que la copia de diagnóstico de 7.0 continúa v2.

Los manifests del sistema registran **74.280 casos de comparación semántica/API**, más ocho casos de la rama del instalador. Son tamaños de las suites finales registradas, no ejecuciones acumuladas ni una prueba formal de todo comportamiento concurrente o de excepciones. KERNEL32 tiene verificación directa y arranque real, sin suite independiente contada. MSJAVA se comprueba contra el contrato de intercambio previsto; los puentes de modo usuario contra contratos de API; los cambios inline/núcleo comprueban preservación más estricta de registros y banderas.

## Aplicación de las etapas registradas

Los generadores son los catorce scripts `patch_*.py` enumerados en el inventario. Utilizan comprobaciones de bytes exactos, mapeo PE/LE, Capstone, Keystone y Unicorn. Las rutas locales y archivos W3 intermedios los hacen scripts experimentales, no parches universales.

La secuencia es instalador → VMM → helpers NTKERN → NTKERN inline → KERNEL32 → SHLWAPI → TCPIP BSWAP → TCPIP XADD → MSXML → MSDART32 → ODBC32 → SQLOLEDB → MTXDM → MSJAVA → MSOERT2. Los registros se repararon entre etapas de componentes y antes de MSOERT2. Es el orden de dependencias registrado, no una garantía para cualquier medio Me.

Las escrituras en discos invitados se realizaron con la máquina objetivo detenida. Los escritores FAT16 verificaron bytes originales, asignación, hashes nuevos y lectura posterior, conservando copias completas en las etapas de reparación registradas y archivos originales. Las dos salidas TCPIP son versiones sucesivas; utilizar la combinada final. VMM32 incorpora las tres etapas del núcleo.

Algunos instaladores de parche dependen de un PID anterior o rechazan sobrescribir una copia/salida existente. No ejecutarlos ciegamente contra una máquina activa. Comprobar hashes e intermedios, adaptar rutas/guardias a una copia nueva detenida, generar, verificar y leer de nuevo. [audit_counts.py](audit_counts.py) solo lee evidencias archivadas y escribe el inventario documental; no aplica parches.

## Validación final y límites

La comprobación de integridad registrada verificó once archivos de Windows modificados y REGFIX conservado. Se observaron escritorio normal y retorno después del reinicio con Am386DX aún configurado. Una observación de RAM de 120 segundos tomó 128 muestras; otra de 180 segundos tomó 210. Ninguna encontró un candidato MSOERT2. Otros patrones candidatos de memoria no se trataron como prueba de fallo no controlado; un muestreo sin coincidencias tampoco garantiza ausencia de cualquier excepción interna.

Quedan aplicaciones, red, Java/WMI completos y periféricos por verificar. Se distinguen el parche preventivo MSJAVA y la hipótesis de límite de página MSOERT2 de las instrucciones incompatibles capturadas. Se investigó aparte la etiqueta vacía de CPU: las claves CentralProcessor\0 de ambos invitados solo tenían Update Status en la lectura, y ambos SYSDM contienen el texto 80386. En aquel punto histórico no se habían parcheado SYSDM.CPL ni la etiqueta del procesador. La actualización del 6 de octubre sustituye ese estado de identificación.

## Hashes históricos de archivos instalados hasta el 5 de octubre de 2026

| Archivo | SHA256 |
| --- | --- |
| `WINDOWS\SYSTEM\VMM32.VXD` | `e50edfe9aa1a3db9fd230ebccd0883e79d0ea36817353ef71551439c50796fca` |
| `WINDOWS\SYSTEM\KERNEL32.DLL` | `ac9bf4fc4f6d03e1ccc1f0a9293b3e5d196aa9d8bad825629ab533f65e804a25` |
| `WINDOWS\SYSTEM\SHLWAPI.DLL` | `f6434825e55789373c9840bee59337ea5b9f24a7964f04d39f55f2d8dacae6f4` |
| `WINDOWS\SYSTEM32\DRIVERS\TCPIP.SYS` | `8f63dccd0a57aed5301c6b6924cdf850cc6d1c5ddfa4322c0c6510c55e9279fe` |
| `WINDOWS\SYSTEM\MSXML.DLL` | `fb499b2cd497bbdb1ccbb6a3267d11c76e4f4c27fd560657e51358862a5767ca` |
| `WINDOWS\SYSTEM\MSDART32.DLL` | `652f7832c6a54a9ab0c25cdd7bc2f67afdd9094a9140e46509c117a102c3ed63` |
| `WINDOWS\SYSTEM\ODBC32.DLL` | `fa2b176b3c438a59eed8e95c2a8cc31412c2fb47ef769969084727d5af460dfe` |
| `PROGRA~1\COMMON~1\SYSTEM\OLEDB~1\SQLOLEDB.DLL` | `b60c72fb3a58600be2f2eefbaf2a91bfebfa4a224c40414628c3e0c2824e51c8` |
| `WINDOWS\SYSTEM\MTXDM.DLL` | `6e5d9040d7a9c824bfa546064bcee291de2bf4258d3e4b9a02cc620e9fe3ac71` |
| `WINDOWS\SYSTEM\MSJAVA.DLL` | `bba37b68a307e3394b1d16c2934da75e37791daca1e0c2bbea24f102c3d7e266` |
| `WINDOWS\SYSTEM\MSOERT2.DLL` | `56f82e0b988d227887ceb45642e882cd758c1a89bb00772e0eb73c2f2ef0f979` |
| `REGFIX.EXE` | `2431e244f57f650e94b358f34697621af056c415305d60cfc80d5bfb49a3c87e` |

## Evidencias y reversión

- [Inventario de instrucciones](instruction-inventory.json), [todos los puntos](instruction-sites.csv), [registro de intentos](attempt-ledger.json) y [hashes de fuentes](source-evidence-sha256.json).
- [Manifest del instalador](../winme-386-audit/reports/installer-patch.json).
- [Manifests del sistema](../winme-386-audit/reports/install-386-v2/boot-failure/runtime-patch).
- [Resultados reales COM](../winme-386-audit/reports/install-386-v2/boot-failure/registration-repair70/registration-results.json).
- [Verificación real de paquetes Java](../winme-386-audit/reports/install-386-v2/boot-failure/java-verification70/verification.json).
- [Validación final de arranque](../winme-386-audit/reports/install-386-v2/boot-failure/last-boot-validation.json).
- [Referencia GetWinFlags](https://github.com/wine-mirror/wine/blob/master/dlls/krnl386.exe16/krnl386.exe16.spec), [contrato DllRegisterServer](https://learn.microsoft.com/en-us/windows/win32/api/olectl/nf-olectl-dllregisterserver) y [búsqueda LoadLibraryExA](https://learn.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibraryexa).

Se conserva `winme-386-audit/vm/install-386-v2/disk.img`, SHA256 registrado `8f2fd01beb21295f399e65ae48e38994f1c5affd7c24557f241caf378a8b8a27`. La copia de diagnóstico es `vm70/Me - 386 - boot diagnosis/disk.img`. Sus copias incluyen before-runtime, before-NTKERN, before-inline, before-TCPIP, before-TCPIP-atomics, before-MSDART, before-ODBC, before-SQLOLEDB, before-MTXDM, before-RTC, before-XML-task-restore, before-MSJAVA, before-registration-shell/search-path y before-MSOERT2, además de `disk-after-com-java-success.img`. Los manifests de cada etapa conservan los nombres exactos.

Para revertir, detener la máquina y restaurar la copia completa de la etapa y, en la prueba RTC, su pareja NVR/configuración. Restaurar todo el disco devuelve también el estado anterior de instalación. Restaurar solo una DLL puede dejar registros o ajustes posteriores y no equivale a volver al checkpoint completo.

## Ensamblador original de cada punto de entrada

Este apéndice se genera a partir de bytes originales archivados o conservados explícitamente en manifests. Un asterisco indica que la escritura solo cubre parte de la codificación de esa instrucción. El salto nuevo evita sus bytes anteriores restantes. Los puentes, datos y reubicaciones se describen arriba y en los generadores.

| Etapa | Ubicación | Bytes de entrada | Ensamblador original |
| --- | --- | --- | --- |
| VMM | `0x1d70` | 5 | `mov ecx, dword ptr [esp + 4]; mov edx, dword ptr [esp + 8] *` |
| NTKERN helpers | `0xee1c` | 5 | `mov eax, dword ptr [ecx]; lock cmpxchg dword ptr [ecx], edx *` |
| NTKERN helpers | `0xee25` | 5 | `mov eax, 0xffffffff` |
| NTKERN helpers | `0xee30` | 5 | `mov eax, 1` |
| NTKERN helpers | `0xee40` | 5 | `mov eax, dword ptr [esp + 4]; cmpxchg dword ptr [ecx], edx *` |
| NTKERN helpers | `0xee81` | 5 | `mov eax, edx; lock xadd dword ptr [ecx], eax *` |
| NTKERN inline | `0xbb87` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbbb8` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbbfe` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbc2e` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| NTKERN inline | `0xbd7b` | 9 | `lock cmpxchg dword ptr [edx], ecx; mov eax, 0` |
| KERNEL32 | `0x431f` | 2 | `xadd dword ptr [ecx], eax *` |
| KERNEL32 | `0x4346` | 2 | `xadd dword ptr [ecx], eax *` |
| KERNEL32 | `0x4383` | 2 | `cmpxchg dword ptr [ecx], edx *` |
| KERNEL32 | `0x43b0` | 2 | `xadd dword ptr [ecx], eax *` |
| SHLWAPI | `0x172a5` | 5 | `push ebp; mov ebp, esp; mov ecx, dword ptr [ebp + 8] *` |
| TCPIP BSWAP | `0x13023` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x13755` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x139ec` | 7 | `bswap eax; mov ebx, eax; mov eax, dword ptr [ebp + 8]` |
| TCPIP BSWAP | `0x139f3` | 7 | `bswap eax; cmp eax, edi; mov dword ptr [ebp + 8], edi` |
| TCPIP BSWAP | `0x13b36` | 6 | `bswap eax; mov edx, dword ptr [ecx]; xor edi, edi` |
| TCPIP BSWAP | `0x13bc0` | 5 | `bswap eax; mov dword ptr [ebp - 0x14], eax` |
| TCPIP BSWAP | `0x13d45` | 5 | `bswap eax; lea edx, [ebp - 4]` |
| TCPIP BSWAP | `0x13daf` | 6 | `bswap eax; and dword ptr [ebp - 0x4c], 0` |
| TCPIP BSWAP | `0x13e31` | 6 | `bswap eax; and dword ptr [ebp - 0x4c], 0` |
| TCPIP BSWAP | `0x13ea9` | 5 | `bswap eax; push 0x20; pop ecx` |
| TCPIP BSWAP | `0x13ecb` | 7 | `bswap eax; mov edx, eax; mov dword ptr [ebp - 4], esi` |
| TCPIP BSWAP | `0x13ed8` | 5 | `bswap eax; lea ecx, [ebp + 0x14]` |
| TCPIP BSWAP | `0x1b3c1` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x1b57d` | 5 | `bswap eax; mov edx, dword ptr [edx + 0x10]` |
| TCPIP BSWAP | `0x1b70d` | 6 | `bswap eax; mov edx, dword ptr [ecx]; xor edi, edi` |
| TCPIP XADD | `0x2999` | 7 | `lock xadd dword ptr [ecx], eax; cmp eax, 1` |
| TCPIP XADD | `0xf700` | 6 | `lock xadd dword ptr [ecx], eax; xor ecx, ecx` |
| TCPIP XADD | `0xf787` | 9 | `lock xadd dword ptr [ecx], eax; mov eax, 0x2bf7` |
| TCPIP XADD | `0xfb2c` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0xfc71` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0x100c0` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0x104e3` | 7 | `lock xadd dword ptr [ecx], eax; mov ecx, dword ptr [ebp - 0xc]` |
| TCPIP XADD | `0x1c047` | 7 | `lock xadd dword ptr [ecx], eax; mov dword ptr [edi + 0x28], eax` |
| TCPIP XADD | `0x2a660` | 9 | `lock xadd dword ptr [ecx], eax; push 0x3f31c` |
| MSXML | `0xd5f6` | 5 | `mov ecx, dword ptr [esp + 4]; mov edx, dword ptr [esp + 8] *` |
| MSXML | `0xd608` | 5 | `mov ecx, dword ptr [esp + 4]; mov eax, dword ptr [esp + 8] *` |
| MSDART32 | `0x18a3` | 6 | `lock cmpxchg dword ptr [esi], ecx; test eax, eax` |
| MSDART32 | `0x1ef2` | 6 | `lock cmpxchg dword ptr [esi], ecx; cmp eax, edx` |
| ODBC32 | `0x222e` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| ODBC32 | `0x2296` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, edi` |
| ODBC32 | `0x385d` | 5 | `lock cmpxchg dword ptr [esi], ecx; pop esi` |
| ODBC32 | `0x1ae26` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, ebx` |
| ODBC32 | `0x2d0b6` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| ODBC32 | `0x2d322` | 7 | `mov edx, dword ptr [ebp - 8]; lock cmpxchg dword ptr [ecx], edx` |
| ODBC32 | `0x2d3ce` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| ODBC32 | `0x2d498` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| ODBC32 | `0x2d53c` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| ODBC32 | `0x2d598` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| ODBC32 | `0x2d61b` | 7 | `lock cmpxchg dword ptr [ecx], edx; cmp dword ptr [ebp - 4], eax` |
| ODBC32 | `0x2d661` | 7 | `lock cmpxchg dword ptr [ecx], edx; cmp dword ptr [ebp - 4], eax` |
| ODBC32 | `0x2d735` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| ODBC32 | `0x2d79a` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, edi` |
| SQLOLEDB | `0x1d1e` | 5 | `push ebp; mov ebp, esp; push esi; mov esi, dword ptr [ebp + 8] *` |
| MTXDM | `0x5d5b` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5dbe` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5e1d` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| MTXDM | `0x5e61` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5eba` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, esi` |
| MTXDM | `0x5ee2` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5f01` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp esi, eax` |
| MTXDM | `0x5f4f` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp eax, edi` |
| MTXDM | `0x5f90` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| MTXDM | `0x5faf` | 6 | `lock cmpxchg dword ptr [ecx], edx; cmp edi, eax` |
| MTXDM | `0x6026` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| MTXDM | `0x6073` | 6 | `lock cmpxchg dword ptr [ecx], edx; test eax, eax` |
| MSJAVA | `0x1860` | 18 | `mov ecx, dword ptr [esp + 4] [sin cambios]; mov edx, dword ptr [esp + 8] [sin cambios]; mov eax, dword ptr [ecx]; cmpxchg dword ptr [ecx], edx; jne 0x186a; ret 8` |
| MSOERT2 | `0x4fef` | 26 | `mov eax, dword ptr [0x78a2f480]; cmp eax, edi; jne 0xb4e8; mov eax, dword ptr [0x78a2f484]; cmp eax, edi; jne 0xb4f6` |

## Actualización — 6 de octubre de 2026: detección real de familia y nombre automático

Dos cambios binarios adicionales corrigen la familia y el nombre en Propiedades del sistema. Ambos se aplicaron al invitado Me existente; se observó Propiedades mostrando **80386 y 32 MB de RAM**. La nueva ISO incluye los cambios correspondientes en sus archivos de origen. No añade una etiqueta fija al registro ni inventa CPUID o fabricante.

### Prueba real del bit AC en el cargador DOS

El cargador DOS de VMM32 ejecutaba incondicionalmente `OR word ptr [0xF6],1` en el offset de archivo `0x107C`, marcando el indicador 486 incluso en el 386. Se sustituye por `E8 51 BF 90 90`: CALL cercano y dos NOP. La llamada alcanza una rutina de **46 bytes y 17 instrucciones** en el offset `0xCFD0`. Borra el indicador de familia anterior, intenta activar EFLAGS.AC, vuelve a leerlo y solo marca 486 si el bit admite escritura. Conserva EAX, la pila y las banderas de entrada. La prueba CPUID existente no cambia. No introduce CMPXCHG, XADD ni BSWAP.

La rutina utiliza relleno cero verificado, por encima de la pila inicial DOS que crece hacia abajo. El número de páginas MZ pasa de 103 a 104 para que DOS cargue la rutina: final cargado `0xCE00` → `0xD000`. El archivo y el contenedor protegido conservan tamaño y distribución. El retorno final es RET16, correspondiente al CALL; una prueba aislada inicial detectó el RET32 emitido por Keystone antes de instalar nada.

Es **una instrucción/instancia/punto original modificado**, tres instrucciones de sustitución en la entrada y 17 nuevas en la rutina añadida. Cambian **44 bytes**, incluido el campo de cabecera. Pasan 45 casos modelados de AC/registros/banderas para 386 y 486. En el invitado existente, un arranque posterior a AC registrado alcanzó el escritorio; `GetWinFlags` residente pasó de `0x1829` a `0x1825`, con WF_CPU386 activo, WF_CPU486 desactivado y CPUID desactivado. Los indicadores internos VMM capturados también tenían el bit 486 desactivado. La evaluación del código KERNEL32 GetSystemInfo instalado, usando esas banderas capturadas, devolvió dwProcessorType 386. Fue ejecución aislada de código máquina, no una llamada nueva a la API dentro del invitado.

Para la ISO se reconstruyó el mismo cambio validado sobre el **VMM32.VXD base de Setup de 464.878 bytes**, no sobre el contenedor combinado más grande de la instalación. Volvieron a pasar los 45 casos. Los bytes desde `0xD000` permanecen idénticos al origen de Setup. Por eso el SHA256 del contenedor base difiere del contenedor instalado.

### Ruta automática de SYSDM sin CPUID

En el offset `0xF79` del segmento NE 1, offset de archivo `0x2019`, `0F 84 ED 00` (JE `0x106A`, comprobar fabricante) pasa a `0F 84 00 01` (JE `0x107D`, ruta existente de familia real). GetWinFlags ya estaba guardado en las variables locales. La ruta comprueba el indicador 486 y elige la cadena 80486 u 80386 existente. Solo evita la identificación dependiente del fabricante cuando no hay CPUID.

Es **una instrucción JE, una instancia/punto y dos bytes de operandos**, con cero instrucciones añadidas. Se conservan cabeceras NE, reubicaciones, recursos y tamaño. SYSDM genera por sí mismo el `Identifier` normal del registro; Windows sigue utilizando ese caché generado para la página General. Ningún instalador escribe un valor fijo 80386.

Pasaron catorce casos del código real de nombre/página General y dos comprobaciones de la rama con CPUID: **16 casos**. Los casos parcheados sin CPUID cubren fabricante ausente, AuthenticAMD, GenuineIntel y CyrixInstead, con banderas tanto 386 como 486. No se repitió la identificación completa de CPU modernas con CPUID. Véanse [Me-CPU-name-tests.json](Me-CPU-name-tests.json), [Me-media-AC-tests.json](Me-media-AC-tests.json) y la [boot-verification.json](../386-cpu-identification-audit/me/ac-detection-patch/boot-verification.json) anterior.

| Elemento SHA256 | Valor |
| --- | --- |
| SYSDM.CPL before / antes | `53ae48ec56ffe55a0d1af41090e64e704ed725d0d26bd9704d7360df06d2ba8f` |
| SYSDM.CPL after / después | `0d2bf71cf89e8af42e65e6217bbc76b9d0ceaccd31a638e9c1c7a55953952e02` |
| Setup VMM32.VXD before / antes | `f5720b38b4aa0eb18d107784242b8f284de00a172570927547ce145b9a4966af` |
| Setup VMM32.VXD after / después | `d1328c74ceb28f049406f01761e520d5679da70a327d8da9e6520b82aee38dba` |
| Installed / instalado VMM32.VXD after / después | `5c01623cfe198ae6ee0dbaf5335e44765d2c5a661f799348487c9453c0b0ac6a` |

### Recuentos actualizados y alcance pendiente

Ambos cambios modifican **dos instancias de instrucciones originales en dos puntos**, añaden 17 instrucciones de rutina y cambian **46 bytes en dos binarios sin comprimir**. Sumando el byte inicial del instalador de esta ISO son **47 bytes binarios y tres instancias de instrucciones originales**. Se excluyen metadatos CAB/ISO y diferencias de compresión.

En el conjunto histórico completo del sistema instalado, los puntos contando el instalador pasan de 74 a **76**, las codificaciones originales realmente modificadas de 156 a **158**, y las posiciones originales que intersectan las escrituras de entrada de 158 a **160**. Las etapas binarias de ejecución pasan de catorce a **dieciséis**. Los 72 objetivos incompatibles siguen siendo **41 CMPXCHG + 16 XADD + 15 BSWAP**; estas correcciones no añaden sustituciones de opcodes incompatibles. Las nuevas suites suman **45 + 16 = 61**; con los 74.280 casos históricos registrados son **74.341 casos**, más ocho del instalador. Son tamaños registrados de suites distintas, no suma de repeticiones ni número de arranques.

**Esta ISO contiene el control del instalador, la prueba AC del VMM32 base y el nombre SYSDM. No integra las catorce etapas anteriores de reparación de componentes de ejecución ni la recuperación COM/Java.** Esas etapas siguen siendo necesarias para el entorno instalado demostrado en 386. Una instalación nueva de Me todavía requiere las reparaciones de ejecución documentadas aparte; esta ISO sola no es una solución completa de instalación 386 verificada. Editar el medio no modifica máquinas ya instaladas.

MSINFO32 sigue sin resolverse: se iniciaron procesos MSINFO y HelpCtr y funcionó el lanzamiento mediante la asociación HCP, pero no se observó ventana informativa. La ausencia estática de opcodes incompatibles en ambos EXE no demuestra compatibilidad de todas sus dependencias. La captura de excepciones no registró un nuevo fallo de opcode inválido en ese intento; no demuestra que sea imposible. La mejora del nombre de CPU no debe describirse como arreglo de MSINFO32.

### Integración en la ISO y reproducción

La nueva ISO es una copia independiente de la ISO experimental anterior. Conserva el cambio inicial de comprobación de CPU; se sigue iniciando Setup con `/NM` desde el entorno DOS con CD-ROM descrito antes. Estos discos de origen no tenían catálogo de arranque El Torito y esta actualización no añade uno.

El parche está dentro del archivo CAB que extrae Setup. No consiste en añadir una etiqueta al registro ni un archivo suelto de demostración. Los CAB originales utilizan compresión sólida y forman una cadena. Para conservar esos datos, `build_cabinets.py` inserta una carpeta MSZIP independiente entre la primera y la última, y dirige a ella la entrada del archivo seleccionado. Los flujos comprimidos originales, el identificador/índice de la cadena y los enlaces anterior/siguiente permanecen idénticos. Las otras entradas siguen apuntando a su flujo y offset originales. Microsoft `makecab.exe` crea el nuevo flujo MSZIP.

Los CAB sustitutos se añaden al final de la ISO. Las entradas de directorio ISO 9660 y Joliet apuntan a las nuevas ubicaciones, y se actualizan ambos campos de tamaño del volumen. La comparación completa confirma que solo cambian esos campos de metadatos en el área anterior; los CAB antiguos quedan allí como datos sin referencias. Por eso el tamaño y los bytes modificados de la ISO no equivalen a los pocos bytes cambiados de los binarios extraídos.

| Elemento | Valor |
| --- | --- |
| ISO de salida | `Windows Me - 386 automatic CPU detection.iso` |
| SHA256 | `19c2b697d7685b92cae71fa0a2926a070edf1dea328db4c987252e757bc8e1d3` |
| Bytes de la ISO | 445,560,832 |
| Bytes cambiados en el área anterior de la ISO | 52 |

La reproducción utiliza [build_ac_media.py](../386-cpu-identification-audit/iso-update/build_ac_media.py), [build_cabinets.py](../386-cpu-identification-audit/iso-update/build_cabinets.py), [verify_cabinets.py](../386-cpu-identification-audit/iso-update/verify_cabinets.py) y después [build_isos.py](../386-cpu-identification-audit/iso-update/build_isos.py). El primer script solo se necesita para Me. Utilizan los archivos de auditoría y las carpetas de dependencias existentes; no son parcheadores universales. El generador de ISO exige el hash exacto de origen y rechaza sobrescribir una salida existente.

Entre ambos sistemas, el extractor nativo reprodujo exactamente los tres archivos parcheados y comparó **otros 570 archivos extraídos byte por byte**. También se compararon directamente todos los flujos CFDATA originales. Ambos árboles de directorios de las ISO resuelven las sustituciones y conservan la modificación inicial del instalador. Véanse [iso-build.json](iso-build.json), [cabinet-verification.json](cabinet-verification.json) y [detection-improvement-inventory.json](detection-improvement-inventory.json).

Hubo un fallo de preparación de ISO antes de escribir ninguna salida: los nombres de directorio Joliet utilizan otras mayúsculas/minúsculas. Se corrigió resolviendo las rutas Joliet observadas y después se generaron las dos copias. Son intentos de empaquetado, no de instalación. **No se ha realizado una instalación completa nueva ni un arranque invitado con estas ISO.**

La referencia de estructura CAB es la [especificación MS-CAB de Microsoft](https://download.microsoft.com/download/4/D/A/4DA14F27-B4EF-4170-A6E6-5B1EF85B1BAA/%5BMS-CAB%5D.pdf).

## Actualización de conservación de medios — 6 de octubre de 2026

A petición del usuario se borraron cuatro ISO anteriores y 26 imágenes antiguas de disco duro para liberar espacio. Quedan dos ISO: la nueva de detección automática de CPU de cada sistema. Quedan dos discos duros por sistema: el disco actual de la máquina y su copia de seguridad más reciente. Se conservaron disquetes de arranque, binarios parcheados, scripts, trazas y documentación.

Las afirmaciones anteriores sobre conservación de medios originales y copias de disco describen el estado al realizar aquellos experimentos. Esas imágenes completas antiguas ya no están disponibles localmente. Para reconstruir desde las ISO anteriores hay que restaurar medios con los hashes registrados. Los resultados históricos de verificación no cambian. Véase [media-cleanup.json](media-cleanup.json) para rutas y tamaños exactos conservados/borrados.

## Auditoría de compatibilidad de copia — 6 de octubre de 2026

Tras detenerse Setup de SE al 79% por faltar SYSDM.CPL, se auditaron las ISO actuales de FE y Me. Sus miembros SYSDM son archivos completos dentro de un CAB. Se redirige la entrada CFFILE existente al flujo sustituto; no se añade otra entrada ni se cambia el nombre del miembro. Esto difiere del empaquetado v1 de SE con un archivo dividido.

FDICopy de Cabinet.dll de Microsoft en el anfitrión superó **12 ejecuciones de extracción**: original/parcheado × archivo individual/carpeta completa para SYSDM de FE, SYSDM de Me y VMM32 de Me. Las carpetas parcheadas verificaron **573 instancias de archivos**, incluidos **570 miembros sin cambios**. Todos los archivos solicitados coincidieron exactamente con los hashes esperados. expand.exe del anfitrión devolvió 0x80070032 tanto con los originales como con los CAB parcheados; no se interpretó como un fallo del parche. [API FDI de Microsoft](https://learn.microsoft.com/en-us/windows/win32/api/fdi/nf-fdi-fdicopy).

Después se ejecutaron los EXTRACT.EXE originales de FE 1.00.603.0 (08/14/97) y de Me 1.00.0610.0 (03/31/99) en un invitado DOS aislado de 86Box 7.0 con AMD 80386DX de 40 MHz. **Terminaron los seis casos de extracción original/parcheada sin marcador de error**, y coincidieron los hashes completos. Incluyen ambos SYSDM de identificación automática y el VMM32 de medios de Me con comprobación AC. Se compararon por separado los CAB de ISO9660 y Joliet de las ISO actuales con los CAB probados: superadas las seis comprobaciones de espacio de nombres. No cambiaron los hashes de las ISO completas.

La auditoría no reprodujo el fallo de SYSDM ausente en FE ni en Me. Sus parches binarios actuales siguen siendo válidos en las rutas comprobadas: FE cambia dos JE/cuatro bytes; Me cambia un JE/dos bytes. Reutilizan la familia devuelta por GetWinFlags para seleccionar 80386 u 80486 y no insertan un Identifier fijo. Se conservan las 16 pruebas de nombre por sistema, incluidos casos originales y comprobaciones de saltos con CPUID. Esta auditoría no introdujo nuevas instrucciones de CPU.

Esto valida directamente la extracción antigua, **no una instalación nueva completa de Setup**. FDI del anfitrión también extrae los miembros CAB v1 de SE que fallaron en Setup: la extracción por sí sola no demuestra que todas las rutas de copia de Setup funcionen ni identifica la causa exacta de SE. La confirmación final sigue siendo una instalación completa de cada ISO.

No se modificó ninguna ISO de uso ni ningún disco instalado de FE/Me/SE durante esta auditoría. Una recompresión exploratoria generó un candidato CAB de FE sin utilizar; una comprobación de seguridad rechazó la variante simple de Me porque su carpeta continúa en el CAB siguiente. No se integró el candidato. La prueba aislada necesitó dos intentos de arranque: se corrigió el despacho inicial de arranque del disco antes de la ejecución DOS correcta. Se detuvo el proceso de diagnóstico después del marcador DONE; los invitados Windows existentes siguieron ejecutándose.

Evidencias: [resumen](copy-compatibility-audit.json), [12 ejecuciones FDI del anfitrión](Microsoft-FDI-extraction-tests.json), [seis casos DOS/386](DOS-386-extraction-tests.json), [registro DOS](DOS-386-extraction-log.txt) y [hashes fuente](copy-audit-source-sha256.json).

## Nombre y organización del usuario — 6 de octubre de 2026

Las ISO actuales de FE, SE v1/v2 y Me no contienen los valores de prueba `386 Test` ni `Org="Lab"` en ASCII o UTF-16LE. No tienen MSBATCH.INF en el directorio fuente de Setup. La muestra original TOOLS/SYSREC/MSBATCH.INF de FE/SE es un ejemplo de recuperación fuera de ese directorio. El disquete El Torito incorporado en SE no contiene MSBATCH ni lo referencia desde AUTOEXEC.

Los valores venían de los disquetes externos de las máquinas virtuales: su MSBATCH.INF indicaba Name="386 Test", Org="Lab" y Display=0. Era una decisión de automatización de las pruebas, ajena a SYSDM y al parche de la ISO.

Hay tres imágenes de inicio sustitutas con Name="", Org="", Display=1 y Express=0. No incluyen clave de producto ni nombre de equipo predefinidos. Para una instalación nueva, usa el disquete sustituto correspondiente junto a la ISO actual. Su AUTOEXEC copia el archivo de respuestas vacío a C:\MSBATCH.INF antes de ejecutar Setup con /NM /IS /IE. También se actualizaron los scripts de preparación para permitir la entrada del usuario en lugar de insertar el propietario y la organización de prueba. El [Resource Kit de Microsoft](https://www.bitsavers.org/pdf/microsoft/resource_kits/Windows_95_Resource_Kit_1995.pdf) documenta que Name/Org proporcionan esos valores y Display=0 omite la página User Information.

No se modificaron los disquetes originales montados ni los datos de identidad de invitados ya instalados. Una instalación que ya leyó el archivo anterior puede conservar aquellos valores. Se comprobaron las nuevas imágenes leyendo de nuevo sus archivos FAT; aún no se ha probado en vivo la presentación del formulario. No cambió ningún parche de CPU ni contenido de las ISO.

Evidencias: [auditoría de ISO/disquetes antiguos](setup-identity-audit.json), [tres imágenes nuevas y hashes](interactive-boot-media.json), [revisiones fuente](setup-identity-source-sha256.json). El ZIP de inicio independiente incluye los tres disquetes corregidos; el ZIP documental no incluye binarios Windows ni claves.
