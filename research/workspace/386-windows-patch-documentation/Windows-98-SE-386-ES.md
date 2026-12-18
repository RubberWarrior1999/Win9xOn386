# Windows 98 Second Edition en un 386 — informe del parche

## Estado y alcance

La primera instalación nueva llegó al 79% y Setup no encontró sysdm.cpl en el CD v1. Se montó el medio v2 sin reiniciar; desapareció el error y la copia llegó al 80%. Una lectura con FAT coherente confirma que este reintento copió el SYSDM.CPL original, por lo que falta aplicar la modificación del nombre de CPU al archivo instalado después de apagar la máquina. Siguen sin verificarse la instalación completa, el arranque desde disco duro y el nombre de CPU en pantalla. El usuario introducirá la clave de SE cuando se solicite.

Este informe corresponde a la ISO original en inglés de Windows 98 SE facilitada por el usuario, independiente de FE y de la instalación de Me. El experimento SE anterior cambiaba un JNE tardío por JMP en el desplazamiento de archivo 0x4ACD de W98SETUP.BIN; tenía cuatro casos aislados del control y ninguna instalación completa verificada. El parche actual parte de los archivos originales de SE y no conserva aquel salto experimental.

## Error de copia al 79% y recuperación con el medio v2

La primera ISO se detuvo al 79% con "The file 'sysdm.cpl' on Windows 98 Second Edition CD-ROM cannot be found", origen R:\WIN98. Las pruebas anteriores de libmspack solo demuestran integridad de extracción: no demostraban compatibilidad con Setup de Windows 98. No se ha probado la causa exacta en el lector CAB antiguo. El método CAB v1 descrito más abajo es histórico y queda sustituido para esta instalación en curso.

La versión 2 conserva cada CAB original byte por byte y añade el SYSDM.CPL parcheado como archivo suelto en WIN98. Mantiene el mismo cambio de máscara en W98SETUP. ISO9660 y Joliet conservan 366 directorios y los 3.533 archivos originales, más un archivo nuevo. Entre los contenidos originales solo cambia W98SETUP.BIN. Se verificaron idénticos el disquete completo de arranque El Torito de 1,44 MiB y los parámetros de su catálogo. Se conservan la fuente y la ISO v1.

Se montó el CD nuevo sin reiniciar. Desapareció el error y la copia pasó al 80%. Una lectura con FAT coherente encontró WINDOWS\SYSTEM\SYSDM.CPL con el hash original, no el parcheado: este reintento copió el miembro original del CAB pese al archivo suelto parcheado. Por tanto, v2 resuelve este fallo de copia, pero todavía no demuestra la instalación automática de la modificación del nombre de CPU. No se ha probado una instalación nueva completa de v2.

El script preparado `apply_se_installed_sysdm.py` comprueba el archivo instalado en modo de lectura, o aplica los dos JE auditados con `--apply` después de apagar la máquina virtual. La aplicación exige acceso exclusivo de Windows a disk.img, valida el archivo original completo, guarda una copia del archivo, cambia solo cuatro bytes de operandos sin modificar metadatos FAT y comprueba después el archivo parcheado completo. Solo se ha ejecutado en modo de comprobación; quedan pendientes la aplicación y el nombre de CPU en pantalla. No se escribe un nombre fijo de procesador en el registro. No cambian los recuentos de instrucciones.

Se necesitaron tres ejecuciones del constructor ISO v2: la primera rechazó un cambio de mayúsculas en el nombre Joliet; la segunda rechazó la longitud inferida del disquete oculto de arranque. El resultado conserva el nombre original y los 2.880 sectores del disquete completo, incluido el parámetro original de carga inicial El Torito de un sector. Fueron comprobaciones del constructor, no fallos del invitado ni intentos nuevos de instalación.

Medio actual de recuperación: `Windows 98 SE - 386 automatic CPU detection v2.iso`. [Verificación ISO v2](SE-iso-build-v2.json), [comprobación del archivo instalado](SE-installed-sysdm-check.json).

## Cambios binarios exactos

| Archivo | Desplazamiento de archivo | Antes | Después | Instrucción |
| --- | --- | --- | --- | --- |
| W98SETUP.BIN | 0x2e6a | f606e65706 | f606e65702 | test byte ptr [0x57e6],6 -> test byte ptr [0x57e6],2 |
| SYSDM.CPL | 0x21f3 | 0f845d01 | 0f843dfe | JE rel16 |
| SYSDM.CPL | 0x25be | 0f8492fd | 0f8472fa | JE rel16 |

Totales: **3 instrucciones originales modificadas en 3 puntos**, **1 instancia de TEST y 2 de JE**, **5 bytes binarios cambiados**, **0 instrucciones añadidas** y **2 binarios modificados**. Se conservan las longitudes, tablas de segmentos NE, reubicaciones y recursos. Los cambios del directorio CAB y los metadatos ISO son empaquetado, no más instrucciones x86 parcheadas. El MBR de diagnóstico pertenece a la preparación del arranque y queda fuera de estos recuentos.

La máscara del TEST inicial pasa de 6 a 2: permite las banderas de un 386 y sigue rechazando el 286. Hay que ejecutar Setup con `/NM /IS`; `/NM` pone a cero la protección separada de hardware mínimo en DS:0772. `/IS` omite ScanDisk; el disquete de prueba también usa `/IE` para omitir la creación del disco de inicio.

## Identificación automática del procesador

El cargador DOS original de VMM32 en SE ya comprueba realmente el bit AC de EFLAGS, en los desplazamientos de archivo 0x1310–0x132F. La llamada en 0x18CB usa carry para distinguir el 386 y activa el bit de características 486 en DS:00D6 solo por la ruta del 486. El cargador y la prueba CPUID se conservan idénticos. Trasplantar el parche del cargador de Me modificaría código diferente en SE.

La rutina de nombre sin CPUID de SYSDM podía llegar a la escritura del registro con un nombre vacío cuando el fabricante era AMD, faltaba o era desconocido. Los dos JE ahora vuelven al desplazamiento 0x0FB4 del segmento 1, justo después de la llamada existente a GetWinFlags: guarda AX y DX y reutiliza la ruta Intel sin CPUID en 0x111F para elegir `80386` o `80486`. Windows escribe el Identifier calculado y la página General existente lo lee y muestra. No se introduce un `Identifier=80386` fijo en el registro ni en el lote de instalación. La ruta Intel original sigue disponible. Las pruebas cubren fabricante ausente, AuthenticAMD, GenuineIntel y UnknownCPU, no todas las sondas específicas de fabricantes históricos.

Las rutas con CPUID continúan por sus instrucciones originales. Los dos casos de salto no prueban todos los modelos con CPUID ni todos los componentes de Windows. Si aparecen instrucciones incompatibles durante instalación o uso, habrá que auditarlas por separado; no se copiaron sustituciones de DLL de Me a SE.

## Integración histórica v1 en CAB e ISO — fallo de copia en Setup

SE reparte `sysdm.cpl` entre WIN98_25.CAB y WIN98_26.CAB. El miembro original dividido se conserva como `sysdm.old` en ambos CAB, con sus desplazamientos de continuación. Se añade un `sysdm.cpl` completo y parcheado a una carpeta MSZIP independiente en cada CAB. La carpeta nueva se coloca entre la primera y la última originales para conservar la continuación y los diccionarios LZX. Los bloques comprimidos CFDATA originales, identificador de conjunto, índice CAB y enlaces anterior/siguiente permanecen idénticos.

La extracción nativa con libmspack verificó **319 instancias de miembros entre ambos CAB**: **315 instancias de otros miembros originales idénticas**, dos copias exactas del SYSDM parcheado y dos reconstrucciones exactas del original `sysdm.old`. Setup no referencia el nombre de respaldo en su lista de archivos. Esto valida la extracción nativa; el uso real por Setup pertenece al intento de máquina virtual separado.

Los CAB nuevos se añaden al final de la ISO. Se actualizan ubicaciones/tamaños en ISO9660 y Joliet y longitudes del volumen; se cambia el byte de máscara del instalador en su ubicación original. Cada espacio de nombres mantiene **366 directorios y 3.533 archivos**. Todos los contenidos salvo W98SETUP.BIN y esos dos CAB son idénticos; se conserva el catálogo y la imagen de arranque. Cambian 57 bytes en la zona original de la ISO, incluidos metadatos. La ISO fuente se conserva.

## Hashes de medios y binarios

| Artefacto | SHA256 |
| --- | --- |
| Original SE ISO | 2adfb46df8a9c7bbd2f67bff07461cc2f9d9ec8e01f0e112cb044c9e3e62f607 |
| Windows 98 SE - 386 automatic CPU detection.iso | 5e8770123b87058141f8a0129a64ee1bc6a7af39cbf48c6104efb4c14e08b880 |
| Windows 98 SE - 386 automatic CPU detection v2.iso | 92732b8f342b51d4ce858e67d9df213d66293e167eae79fb7f2a10955a18082e |
| W98SETUP.BIN original | b4e9c0d0cedd11ae480e83e14c45810606f4315f9bec614ff3fbdf2de3bf40f7 |
| W98SETUP.BIN patched | fde946ee90d49d15e630caf7eb063b2452d5d324d27ac2937d9a47c06bd6c4d0 |
| SYSDM.CPL original | 644a554ca105959c1f92facbd0cfdcc7f7d7b5e2e75781aff6bf2f17e52fb140 |
| SYSDM.CPL patched | 29c2510c3df49ecaf4cd3933ac213b108accb3621a4e00d8276c6b86c42eed30 |


## Pruebas e intentos

- 8 casos del control inicial: original/parcheado × 286/386/486/586.
- 2 casos de la protección `/NM`, activada/desactivada.
- 6 casos originales y 8 parcheados de nombre de CPU/página General.
- 2 casos que conservan la continuación del salto cuando hay CPUID.
- 24 casos del código AC original de SE y su llamada: 386/486 × cuatro alineaciones de pila × tres máscaras iniciales de características. Se modela explícitamente que POPFD no puede activar AC en un 386; es una prueba aislada en Unicorn, no un arranque completo de 86Box.
- **50 casos aislados de rutas binarias superados**, además de **2 casos separados del MBR de diagnóstico**. Las API de registro, cadenas e interfaz están modeladas; el código real de SE decide el flujo y escribe el valor calculado en ese modelo.

Dos ejecuciones de desarrollo del banco de pruebas se detuvieron antes de validar AC por comprobaciones del propio banco (longitud esperada de bytes incorrecta y escritura mayor que la memoria reservada). Se corrigieron; no fueron fallos de la máquina virtual ni nuevos intentos de instalación. Los cuatro casos del antiguo experimento son históricos y no se suman a los 50 nuevos.

La primera instalación nueva llegó al 79% y Setup no encontró sysdm.cpl en el CD v1. Se montó el medio v2 sin reiniciar; desapareció el error y la copia llegó al 80%. Una lectura con FAT coherente confirma que este reintento copió el SYSDM.CPL original, por lo que falta aplicar la modificación del nombre de CPU al archivo instalado después de apagar la máquina. Siguen sin verificarse la instalación completa, el arranque desde disco duro y el nombre de CPU en pantalla. El usuario introducirá la clave de SE cuando se solicite. Intentos de instalación nueva de esta revisión: 1; instalaciones completas: 0. Los recuentos no pretenden cubrir todos los reinicios manuales históricos.

## Prueba y uso en 86Box

La máquina independiente es `Windows 98 SE - 386 - automatic detection`, en `win98se-386-audit/vm70`. Usa 86Box 7.0 alpha compilación 10294 del archivo existente con hash verificado, ASUS ISA-386C, Intel i386DX de 33 MHz, coprocesador 387, 32 MiB de RAM, VGA ISA, sin red, disco FAT16 nuevo de 504 MiB e ISO parcheada. Se conservan los discos de FE, Me y del SE anterior. El lote usa valores corrientes de nombre/organización y no incluye clave de producto.

El disquete ejecuta `R:\WIN98\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF`. El MBR de prueba inicia el disquete hasta que existe IO.SYS y después arranca el disco duro, evitando repetir Setup en cada reinicio. En otra máquina, monta la ISO, inicia DOS o un disquete de 98 con controlador CD y ejecuta `X:\WIN98\SETUP.EXE /NM /IS`, sustituyendo X por la letra del CD. Tras instalar, abre Panel de control → Sistema y comprueba que figure 80386. Mientras el estado anterior esté pendiente, falta la verificación separada de instalación completa y captura del escritorio.

## Reproducción y evidencias

La auditoría SE contiene `inspect_cpu_media.py`, `inspect_sysdm.py`, `dump_se_cpu.py`, `build_se_patch.py`, `test_se_patch.py`, `build_se_cabinets.py`, `verify_se_cabinets.py`, `build_se_iso.py`, `prepare_se_vm70.py` y `configure_se_batch.py`. Los constructores comprueban bytes/hashes originales; las preparaciones de ISO y máquina se niegan a sobrescribir resultados existentes. Hay que detener la máquina antes de modificar su disco o disquete. La reconstrucción requiere la ISO SE original.

Registros independientes: [cambios binarios](SE-patch-build.json), [pruebas](SE-tests.json), [CAB](SE-cabinet-build.json), [extracción CAB nativa](SE-cabinet-verification.json), [verificación ISO](SE-iso-build.json), [progreso de la máquina](SE-progress.json) y [hashes de scripts fuente](SE-source-evidence-sha256.json). El paquete documental no incluye claves de producto ni binarios de Windows.

## Nombre y organización del usuario — 6 de octubre de 2026

Las ISO actuales de FE, SE v1/v2 y Me no contienen los valores de prueba `386 Test` ni `Org="Lab"` en ASCII o UTF-16LE. No tienen MSBATCH.INF en el directorio fuente de Setup. La muestra original TOOLS/SYSREC/MSBATCH.INF de FE/SE es un ejemplo de recuperación fuera de ese directorio. El disquete El Torito incorporado en SE no contiene MSBATCH ni lo referencia desde AUTOEXEC.

Los valores venían de los disquetes externos de las máquinas virtuales: su MSBATCH.INF indicaba Name="386 Test", Org="Lab" y Display=0. Era una decisión de automatización de las pruebas, ajena a SYSDM y al parche de la ISO.

Hay tres imágenes de inicio sustitutas con Name="", Org="", Display=1 y Express=0. No incluyen clave de producto ni nombre de equipo predefinidos. Para una instalación nueva, usa el disquete sustituto correspondiente junto a la ISO actual. Su AUTOEXEC copia el archivo de respuestas vacío a C:\MSBATCH.INF antes de ejecutar Setup con /NM /IS /IE. También se actualizaron los scripts de preparación para permitir la entrada del usuario en lugar de insertar el propietario y la organización de prueba. El [Resource Kit de Microsoft](https://www.bitsavers.org/pdf/microsoft/resource_kits/Windows_95_Resource_Kit_1995.pdf) documenta que Name/Org proporcionan esos valores y Display=0 omite la página User Information.

No se modificaron los disquetes originales montados ni los datos de identidad de invitados ya instalados. Una instalación que ya leyó el archivo anterior puede conservar aquellos valores. Se comprobaron las nuevas imágenes leyendo de nuevo sus archivos FAT; aún no se ha probado en vivo la presentación del formulario. No cambió ningún parche de CPU ni contenido de las ISO.

Evidencias: [auditoría de ISO/disquetes antiguos](setup-identity-audit.json), [tres imágenes nuevas y hashes](interactive-boot-media.json), [revisiones fuente](setup-identity-source-sha256.json). El ZIP de inicio independiente incluye los tres disquetes corregidos; el ZIP documental no incluye binarios Windows ni claves.

<!-- SE_RUNTIME_UPDATE -->

# Windows 98 SE: reparación de MSXML y Java para el 80386

## Verificación actual

La instalación original pasó la copia de archivos y llegó a la configuración final. Setup mostró un error de carga de MSXML y después avisos de Java Package Manager para `xmldso4.cab`, `dajava.cab` e `iejava.cab` (“Class not registered”). Aceptarlos omite el trabajo que falló; no repara los componentes. Después del fallo de instrucción ilegal en OLEDB32 se pausó y cerró el emulador original. Se guardó una copia completa verificada del disco. Se aplicaron las correcciones de nueve DLL y el parche independiente de nombre de CPU en SYSDM, con acceso exclusivo y lectura exacta posterior. Se reinició el invitado y llegó al escritorio; las doce DLL devolvieron S_OK al registrarse. Quedan pendientes la recuperación Java completa y el nombre de CPU en pantalla. La revisión 3 ya contiene estas reparaciones en los miembros reales de los CAB; véase la sección de medios.

Un registro conservado del invitado comprueba que MSXML parcheado cargó en `0x79350000` y que `DllRegisterServer` devolvió `S_OK` en una copia de diagnóstico sobre el 386. Se realizaron siete arranques de diagnóstico y se cerraron todos. Las pruebas posteriores de control original y confirmación no llegaron al programa de registro; el control capturó `C0000005` en una rutina de carga de KERNEL32 después de interrumpir ScanDisk. Son controles inconclusos y no prueban que MSXML provocara esa infracción de acceso. No se capturó una excepción del error original que demuestre un fallo en las instrucciones incompatibles de MSXML/MSJAVA. El recuento corresponde a arranques de diagnóstico, no a siete instalaciones nuevas ni a todos los reinicios manuales.

## Correcciones adicionales de datos y fallo capturado

Details de Regsvr32 identificó una instrucción ilegal en OLEDB32.DLL en `0x1F660202`. El registro `C000001D` capturado y el binario instalado exacto sitúan el fallo en RVA `0x40202`, bytes `F0 0F B1 0E`: `LOCK CMPXCHG [ESI], ECX`. Es evidencia directa del fallo de OLEDB32; no demuestra la causa de los avisos anteriores de MSXML o Java.

Siete DLL de SE auditadas independientemente reciben 22 redirecciones de CMPXCHG. Las importaciones existentes GetModuleHandleA/GetProcAddress resuelven InterlockedCompareExchange de KERNEL32, cuyo servicio compatible con 386 fue verificado. Las rutinas conservan registros, pila, efectos sobre memoria y banderas aritméticas. Los trampolines conservan instrucciones desplazadas; se comprobaron entradas de saltos y reubicaciones superpuestas. No cambian tamaños ni entradas de importación/reubicación; el relleno cero utilizado se marca ejecutable y se conserva. Las 22.528 comparaciones semánticas incluyen dos direcciones de carga y dos estados de banderas.

| DLL | Instancias CMPXCHG | Casos semánticos |
| --- | ---: | ---: |
| ODBC32.DLL | 14 | 14336 |
| SHLWAPI.DLL | 1 | 1024 |
| MSADO15.DLL | 1 | 1024 |
| MSADCE.DLL | 1 | 1024 |
| MSDATL2.DLL | 2 | 2048 |
| OLEDB32.DLL | 2 | 2048 |
| SQLOLEDB.DLL | 1 | 1024 |

Con MSXML y MSJAVA, nueve DLL evitan o sustituyen 25 instancias de opcodes incompatibles: 24 CMPXCHG y un XADD. Este recuento no incluye todas las instrucciones circundantes reescritas, los bytes cambiados ni las instrucciones auxiliares nuevas. Tampoco incluye los cambios independientes del instalador y del nombre en SYSDM. Se aplicaron los nueve candidatos y SYSDM al disco original, con copia completa y lectura posterior exacta; todavía no se ha verificado la finalización en el invitado.

La auditoría del código original no encontró candidatos CMPXCHG/XADD/BSWAP/CPUID en las secciones ejecutables de VDHCP, VIP, VTCP o MSOERT2 de SE. NTKERN contiene instrucciones de procesadores posteriores y alternativas contiguas para 386; falta terminar la auditoría de su selección, por lo que aún no se declara completa la cobertura nativa. Dos patrones BSWAP-ESP de SQLOLEDB aparecen en una región probablemente de datos y no se sustituyeron a ciegas. No se ha completado una instalación limpia desde medios que incluyan todo este conjunto. La revisión 3 ya contiene estas correcciones; falta probar Setup completo desde cero.

## Recuperación en el escritorio: fuentes Java ausentes

El usuario confirmó que SE llegó al escritorio. El primer registro de recuperación conjunta contiene S_OK de las doce DLL, incluidas MSXML, MSJAVA y OLEDB32. Después se detuvo dentro de la función de XMLDSO4 mientras un aviso decía “The system cannot find the file specified”. La lectura dirigida de FAT confirmó que faltaban los tres CAB en sus rutas esperadas. IEJAVA se había podido leer antes de esta recuperación, por lo que hay que comprobar otra vez la disponibilidad de las fuentes después de Setup.

Se extrajeron los tres miembros originales exactos mediante Microsoft FDI de WIN98_22.CAB (XMLDSO4 e IEJAVA) y WIN98_60.CAB (DAJAVA). Se restauraron en los destinos originales del INF, con el disco cerrado, y se verificaron mediante lectura exacta. Otra copia completa conserva el estado del escritorio. Se conservaron las DLL corregidas y la configuración de inicio. El programa de recuperación completa ahora comprueba estas fuentes y restaura las ausentes antes del arranque. Este error de archivo ausente no requirió nuevas sustituciones de instrucciones de CPU. Falta confirmar los namespaces Java y la limpieza del inicio después del reinicio.

## Reparación binaria de MSXML

MSXML instalado es idéntico al miembro original de `WIN98_38.CAB`: 512.000 bytes, SHA-256 `8514562b5d3ee6ed1f4aea3f0711e310b02329c5c73107dd3691e49f08658e07`. Las 121 funciones u ordinales importados directamente encuentran exportaciones en las dependencias instaladas. Esto verifica la identidad de la copia y las exportaciones directas, no todas las dependencias durante la ejecución.

La rutina con entrada RVA `0x13D5` contiene XADD en `0x13DD`; la de `0x194B` contiene CMPXCHG en `0x1957`. Cada entrada recibe un JMP de cinco bytes a una rutina independiente de la dirección de carga. Se usan importaciones existentes para resolver `InterlockedExchangeAdd` e `InterlockedCompareExchange` de KERNEL32. Se conservan el resultado, los efectos sobre memoria, los registros preservados por la convención y la limpieza de pila stdcall. Los registros volátiles y las banderas siguen el contrato de la API. Los bytes incompatibles originales permanecen detrás de las entradas redirigidas. Las rutinas nuevas están en RVA `0x5E120` (164 bytes) y `0x5E070` (168 bytes). Se amplía VirtualSize de la sección de código; no cambian el tamaño del archivo, las importaciones ni las reubicaciones.

El mapeo independiente de tablas de páginas y bytes de código del invitado verificó que KERNEL32 original de SE selecciona sus servicios atómicos VxD compatibles con el 386. No se modifica KERNEL32. Pasaron 1.304 comparaciones del ABI en dos direcciones de carga y 28.087 comprobaciones de saltos directos. SHA-256 parcheado: `9e39d045fc35ba68d7225386f828fb5baaa3ced8d4da59bac7161b9dbc780c8e`.

## Reparación binaria de MSJAVA

MSJAVA instalado es idéntico al miembro original de `WIN98_34.CAB`: 942.080 bytes, SHA-256 `cff68b34e89449ab527ba8267c854dd255d29fc1bec2d791aac987a1bd6b2045`. El bucle real de intercambio empieza en RVA `0x1448` y usa CMPXCHG en `0x1452`. Se sustituye el cuerpo de 18 bytes `8b4c24048b5424088b010fb11175fbc20800` por `8b4c24048b5424088bc287013bc0c2080090`, con XCHG de memoria atómico admitido por el 386. Difieren nueve bytes. Es una instancia de opcode incompatible en una rutina; la reescritura circundante no equivale a nueve instrucciones parcheadas.

Se conservan EAX con el valor anterior de memoria, ECX, EDX, los demás registros, la limpieza de pila y las banderas aritméticas del bucle original cuando tiene éxito. Pasaron 8.256 casos semánticos, con bordes y valores aleatorios, y 58.255 comprobaciones de flujo directo. Ningún salto directo externo entra al interior del cuerpo reemplazado; no hay reubicaciones superpuestas. Se conservan tamaño, importaciones, exportaciones y reubicaciones. Permanecen los dos CPUID de `0x29CB0` y `0x29CC4`: su presencia no demuestra que se ejecuten sin protección en el 386. SHA-256 parcheado: `775bdec30f7468b72f0a4e05ec062f82b46412a6f51509a2ba6f9ef01c8d7b0d`. Se auditó este binario exacto de SE de forma independiente; no se trasplantan binarios ni desplazamientos de Me.

## Recuperación del registro y los paquetes

`REGFIX.EXE`, compatible con 386 y de 13.312 bytes, registra doce componentes COM instalados, incluidos MSXML y MSJAVA, y después repite mediante `JavaPkgMgr_Install` las órdenes exactas de la distribución SE:

- MSJAVA16.INF: `C:\WINDOWS\Java\classes\xmldso4.cab,0,0,0,0,4,26`
- AXA.INF: `C:\WINDOWS\SYSTEM\dajava.cab,0,4,10,0610,0,14`
- IEFILES.INF: `C:\WINDOWS\SYSTEM\iejava.cab,0,0,0,0,0,10`

La función de paquetes no devuelve HRESULT; no se interpreta su registro de retorno como tal. El programa comprueba valores Path REG_SZ no vacíos en cuatro namespaces `com\ms\xml` (`dso`, `om`, `parser`, `util`) dos `com\ms\dxmedia` (raíz y `rawcom`) y `com\ms\ie`. Registra carga, exportación, HRESULT y etapas de paquetes en `C:\REGFIX.BIN`. Solo vacía su entrada de inicio en WIN.INI si todos los registros y comprobaciones de namespaces tienen éxito. Explorer sigue siendo el shell. Pasaron cuarenta y seis casos modelados de éxito y fallo. El programa conjunto se ejecutó en el invitado original: los doce registros devolvieron S_OK; falta confirmar la recuperación Java después de restaurar las fuentes ausentes. SHA-256: `ccc37acb4b525e3619cf00bdafcd658ffff4aaf3ad0a1b194ca30983c9452bd5`.

## Aplicación y alcance

Hay que cerrar el emulador antes de escribir el disco. Se aplicó el conjunto desde una copia de la configuración final interrumpida por el fallo de OLEDB32. El instalador del inicio exige que run de WIN.INI esté vacío, hash exacto del programa, acceso exclusivo y copia completa verificada del disco. Los instaladores de las DLL exigen hashes originales/candidatos exactos, acceso exclusivo, copias completas de archivos y verificación posterior de lectura. Después corresponde aplicar la corrección independiente de nombre de CPU en SYSDM, arrancar y leer los resultados reales. Esta reparación no impone nombre de procesador, clave de producto, propietario ni organización. Los cambios de ejecución son adicionales al parche anterior del instalador/nombre de CPU de SE; no cambian los recuentos de FE/Me.

## ISO completa de SE, revisión 3

`Windows 98 SE - 386 complete patch v3.iso` incluye las nueve DLL, SYSDM en su cadena original de CAB divididos, la comprobación de CPU en W98SETUP y un disquete interactivo con nombre/organización vacíos y sin clave. Se reemplazan nueve CAB; se conservan tablas CFFILE, desplazamientos y tamaños de miembros, índices de carpetas, marcas de división, enlaces entre CAB y flujos comprimidos no modificados. Se recomprimen siete cadenas completas como MSZIP. Microsoft FDI verificó todos los miembros de los nueve CAB modificados, incluidas 523 instancias de archivos intactos. La comparación ISO9660/Joliet verificó los 3.533 archivos originales de cada espacio de nombres contra el original o su reemplazo exacto.

FIX386 también contiene tres CAB Java originales, el programa de registro probado y REPAIR.INF opcional. El INF copia las fuentes y programa el registro al reiniciar, para instalaciones interrumpidas en C:\WINDOWS con run vacío en WIN.INI. Es una herramienta de recuperación incluida, no se instala automáticamente con Setup nuevo; falta probar su despliegue INF. Setup usa por defecto los CAB corregidos directamente.

SHA-256: `94648023328a565ccf221191313740d13a5dc803225ad3fa41273a026cf8a459`. La extracción con EXTRACT.EXE original de SE en el 386 verificó exactamente los trece archivos objetivo/paquetes. No se ha probado Setup nuevo completo desde esta ISO. Falta confirmar la selección de NTKERN y la recuperación Java completa. Se conservan los medios anteriores y la fuente original.

El inventario de entradas desensambla los originales exactos de forma independiente. Los cambios de ejecución tienen 25 sitios de entrada que afectan 54 posiciones originales; difieren 52 codificaciones en esas posiciones. Con los dos JE de SYSDM y el TEST de W98SETUP suman 28 sitios, 57 posiciones y 55 codificaciones originales cambiadas. Se incluyen instrucciones parcialmente sobrescritas; las desplazadas se cuentan como cambiadas en su dirección anterior aunque el trampolín conserve su comportamiento. No se cuentan instrucciones auxiliares nuevas ni cambios de metadatos PE. Son recuentos distintos de las 25 instancias de opcodes incompatibles.

Después de las pruebas DOS, el INF opcional recibió la bandera CopyFiles 32 para las fuentes CAB, como el INF original del paquete XML de SE. Cambian ese INF y metadatos de directorios/volumen; se verificaron independientemente iguales las posiciones y hashes de todos los CAB probados en ISO9660/Joliet y el arranque. El informe DOS conserva el hash anterior probado y el hash final con correspondencias explícitas de CAB. No es otro parche de CPU ni otra instalación completa.
