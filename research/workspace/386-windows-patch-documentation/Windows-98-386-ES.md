# Parches de Windows 98 para un Am386DX

Windows 98 First Edition llegó al instalador gráfico y después al escritorio del sistema instalado en un Am386DX emulado a 40 MHz. El usuario confirmó posteriormente que completó su instalación. El parche del instalador FE cambia un byte de una instrucción `TEST`. En este experimento no consta ninguna sustitución de instrucciones del núcleo o los controladores de FE instalado. El parche anterior de Windows 98 Second Edition se documenta aparte como prueba preliminar.

Las secciones históricas comprenden el trabajo hasta el 5 de octubre de 2026; la actualización del 6 de octubre añade nombre automático e ISO revisadas. Se omiten las claves de producto.

## Versiones y máquina

El experimento de Windows 98 completado utiliza **First Edition RTM**, `en_windows_98_a_101_rtm.iso`, correspondiente a Windows 98 4.10.1998. Estos offsets no deben aplicarse a SE ni a otra edición.

La máquina utiliza ASUS ISA-386C, AMD Am386DX a 40 MHz, 32 MB de RAM, 387 configurado, VGA ISA, ratón Microsoft serie e IDE ISA. El disco FAT16 tiene 528.482.304 bytes, equivalentes a 504 MiB. La recompilación dinámica está desactivada. Windows ejecuta las instrucciones del 386 emulado, no las del procesador anfitrión.

La primera verificación del instalador se hizo con 86Box 5.2 build 8000. Posteriormente se copió la máquina a 86Box 7.0 de desarrollo, build 10294, con su árbol de ROM correspondiente. El commit de esa compilación es `e18708b7697f4df2c5171d66aef0339c4ef38c41`. Se verificaron el archivo descargado y los ejecutables copiados. La máquina anterior se conservó.

## Por qué el instalador rechazaba el 386

`WIN98/W98SETUP.BIN` consulta las banderas obtenidas mediante `GetWinFlags` antes de interpretar los parámetros. La máscara `06h` comprueba los bits CPU286 y CPU386; cualquiera de ellos provoca el rechazo. `/NM` controla una comprobación posterior de requisitos mínimos y, por sí solo, no evita este rechazo anterior.

La rama posterior de FE se identificó en el offset de archivo `0x4AAB`. Su llamada depende de `DS:0772`; `/NM` pone esa bandera a cero en el offset `0x32F3`. El detector de CPU comprueba el bit AC de EFLAGS. Se analizaron esas ubicaciones, pero no se modificaron en la ISO FE final.

## Modificación exacta de FE

| Elemento | Valor |
| --- | --- |
| Archivo interno | `WIN98/W98SETUP.BIN` |
| Inicio de la instrucción en el archivo | `0x2E73` |
| Byte del operando modificado | `0x2E77` |
| Byte modificado dentro de la ISO | `0x7071677` |
| Máscara original | `06` |
| Máscara nueva | `02` |
| Bytes diferentes en toda la ISO | **1** |
| Instrucciones originales modificadas | **1 TEST** |
| Puntos de parche | **1** |

Las secuencias originales y modificadas de nueve bytes son:

```asm
; Original
F6 06 E6 57 06 0F 85 14 02
test byte ptr [57E6h], 06h
jne rechazo

; Parche
F6 06 E6 57 02 0F 85 14 02
test byte ptr [57E6h], 02h
jne rechazo
```

El salto condicional conserva sus bytes. La máscara nueva sigue rechazando el 286 y permite el 386. No presenta el 386 como un 486 ni añade instrucciones que la CPU no tenga.

| Archivo | Hash registrado |
| --- | --- |
| ISO original SHA1 | `13028dca2d703066728f8a574cfdf2ca79210c58` |
| ISO parcheada SHA256 | `4193b15ddd12bea023e26b69bfa5baa35234184955d9b8968efcd3f5333dd56c` |
| W98SETUP.BIN original SHA256 | `0e20b1e10686b48638937021815efab16c774d90e56dcb262deeb5c276859066` |

La salida es `Windows 98 FE - 386 installer experimental.iso`. La comparación completa de las dos ISO encontró exactamente un byte distinto. Después de escribir la copia se volvió a verificar el hash de la ISO original.

## Preparación y secuencia de instalación

1. Extraer y analizar el ejecutable de Setup FE, sus recursos, reubicaciones y detector de CPU. Localizar el rechazo temprano por familia y la comprobación posterior opcional de requisitos mínimos.
2. Ejecutar las versiones original y parcheada de la rama en Unicorn de 16 bits. Comprobar cuatro patrones: 286 `13h`, 386 `15h`, 486 `19h` y variante de 486 `29h`.
3. Copiar la ISO, verificar los bytes originales y la ubicación del archivo interno, escribir solo el byte de la máscara y comparar las dos ISO completas.
4. Preparar un disco FAT16 independiente y un disquete DOS con soporte de CD-ROM. El disquete procede de Windows 98 SE DOS; **el sistema instalado procede del CD de FE**.
5. Ejecutar el comando registrado:

```text
R:\WIN98\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF
```

6. `/NM` desactiva las comprobaciones posteriores de hardware; `/IS` omite ScanDisk inicial; `/IE` omite la creación del disquete de emergencia. El archivo de respuestas inicialmente no contiene clave. El usuario la introdujo.
7. Verificar que aparece el asistente gráfico, termina su preparación y llega a Product Key. El registro de Setup contiene `version=262154,1998` e `Init:Setup initialization successful.`
8. Copiar la máquina detenida, el disco, la configuración y NVR a `win98fe-386-audit/vm70/Windows 98 FE - 386 - 86Box 7`. Configurar captura del teclado; el atajo observado para liberarlo es Ctrl+Mayús+G. Conservar la máquina anterior de 5.2.
9. Continuar la instalación en 7.0. Pausar o cerrar FE cuando se prioriza Me. Se observó el escritorio de FE con iconos, barra de tareas, Welcome to Windows 98 y Channel Bar. El usuario confirmó después que completó la instalación.

Los cambios de archivos del disquete, archivo de respuestas, configuración de la máquina y preferencia de captura son preparación auxiliar. No son parches binarios adicionales de CPU en Windows 98 instalado.

## Pruebas e intentos

Se conserva **una variante del parche FE** y **ocho pruebas de la rama**: cuatro patrones de CPU para cada versión, original y parcheada. Todas pasaron. El instalador se verificó en dos versiones del emulador. Son dos entornos, no un recuento exacto de intentos de instalación.

Los directorios de 5.2 y 7.0 representan una máquina original y una copia de continuación. No demuestran dos instalaciones desde cero. No se registraron individualmente todos los arranques, reinicios y acciones manuales; no se puede reconstruir su total exacto. No se ha documentado aquí un nuevo reinicio de FE después de la confirmación final del usuario.

## Experimento anterior de Windows 98 SE

El trabajo separado de `win98se-386-audit` produjo un **parche preliminar de un byte** en la comprobación posterior de requisitos mínimos de `WIN98/W98SETUP.BIN` de SE:

```asm
; Original en offset de archivo 0x4ACB
0B C0 75 1A       ; or ax,ax / jne éxito

; Experimental
0B C0 EB 1A       ; or ax,ax / jmp éxito
```

Solo cambia el offset `0x4ACD`: `75` pasa a `EB`. Se modifica **una JNE a JMP**, un punto y un byte. Pasaron cuatro pruebas con AX=0 y AX=1 para la versión original y la experimental.

El SHA256 del binario original es `b4e9c0d0cedd11ae480e83e14c45810606f4315f9bec614ff3fbdf2de3bf40f7`; el experimental es `8da44af78ea5cb19610637c14d4b3ba5f0a2055d73fcca24cfa5183e90bdd6e2`. Los registros conservados no verifican una instalación completa de SE ni su escritorio instalado. Este experimento no debe confundirse con el parche temprano de FE.

Entre los dos experimentos de Windows 98 se modificaron dos instrucciones en dos binarios distintos. La máquina FE completada utiliza su parche FE, no la suma de los dos.

## Reproducción y recuperación

El generador de FE es [patch_installer.py](../win98fe-386-audit/patch_installer.py). Sus comprobaciones exigen la ISO, los bytes originales y la ubicación del archivo registrados. Rechaza sobrescribir una ISO de salida existente. Es un script experimental con rutas locales de dependencias, no un parcheador universal. Utilizar una copia del medio correspondiente y un disco independiente.

Se conservaron el medio original y la máquina anterior. Restaurar la ISO original elimina el cambio del instalador, pero no revierte una instalación existente. Antes de modificar archivos del invitado, guardar una copia del disco detenido. No abrir dos emuladores que escriban sobre el mismo disco.

## Evidencias

- [Manifest del parche FE](../win98fe-386-audit/reports/installer-patch.json)
- [Análisis de las comprobaciones FE](../win98fe-386-audit/reports/cpu-gate.json)
- [Preparación de 7.0](../win98fe-386-audit/reports/86box70-preparation.json)
- [Generador preliminar SE](../win98se-386-audit/patch_setup.py)
- [Manifest preliminar SE](../win98se-386-audit/reports/experimental-patch.json)
- [Registro de intentos](attempt-ledger.json) y [hashes de evidencias](source-evidence-sha256.json)

Los resultados verifican estos medios y esta configuración. No establecen compatibilidad con todas las ediciones de Windows 98, variantes de CPU, aplicaciones o periféricos.

## Actualización — 6 de octubre de 2026: nombre automático del procesador

Propiedades del sistema dispone ahora de una ruta parcheada que utiliza el resultado real de `GetWinFlags` para procesadores sin CPUID. Elige el texto existente `80386` o `80486` según la familia detectada. No fija 80386 ni exige introducir `Identifier` manualmente. Windows sigue utilizando el valor normal del registro de CPU como caché generado, que después lee Propiedades.

La máquina FE ya devolvía correctamente la familia 386; la etiqueta vacía era un problema de la ruta de presentación. Su CPU se cambió posteriormente a Intel i386DX de 33 MHz. La solución anterior añadió `Identifier=80386` manualmente. Se conserva como evidencia histórica, pero no se incluye en esta actualización de ISO.

### Cambio exacto de SYSDM

La ruta GenuineIntel ya guardaba `GetWinFlags` en el offset de segmento `0x1004` y elegía la familia antigua en `0x10F1`. Las rutas sin CPUID para AuthenticAMD y fabricante ausente/no reconocido saltaban a `0x1252` sin generar el nombre. Dos saltos condicionales apuntan ahora a `0x1004`, reutilizando el guardado de variables locales y la selección de familia existentes. AX/DX proceden de la llamada real a `GetWinFlags` inmediatamente anterior. Se conserva la ruta con CPUID. También se conserva la ruta Intel original y su sufijo opcional 80387.

| Segment 1 / Segmento 1 | File offset / Offset de archivo | Before / Antes | After / Después | Destination / Destino |
| --- | --- | --- | --- | --- |
| `0x1148` | `0x2198` | `0F 84 06 01` | `0F 84 B8 FE` | `0x1252` → `0x1004` |
| `0x14A6` | `0x24F6` | `0F 84 A8 FD` | `0F 84 5A FB` | `0x1252` → `0x1004` |

Se modifican **dos instrucciones JE, dos instancias y cuatro bytes de operandos**, con **cero instrucciones añadidas**. Se conservan tamaño, tablas de segmentos NE, reubicaciones y recursos. Sumando el TEST del instalador, el medio FE contiene **tres instancias/puntos de instrucciones originales modificadas y cinco bytes cambiados en los binarios sin comprimir**. No se incluyen metadatos CAB/ISO ni diferencias de compresión.

| Elemento SHA256 | Valor |
| --- | --- |
| SYSDM.CPL before / antes | `80fe05c587784e6495b56d478619623b2891809bb6ea74e3b27a6829e130baf6` |
| SYSDM.CPL after / después | `3e3a5f67a5a2346e31acd24873efe8edba4abceae0ffe9852e8c8277d149ac5d` |

### Validación y estado de la máquina instalada

Pasaron seis casos originales, ocho parcheados y dos comprobaciones de la rama con CPUID: **16 casos**. Ejecutan el código real de generación del nombre y de lectura/presentación de la página General en Unicorn, con modelos de las API de registro/cadenas/interfaz. Los casos parcheados empiezan sin `Identifier`, cubren fabricantes ausente, AuthenticAMD, GenuineIntel y desconocido, y exigen 80386 para familia 386 y 80486 para familia 486. No se volvió a probar la identificación completa de CPU modernas con CPUID. Véase [98fe-CPU-name-tests.json](98fe-CPU-name-tests.json).

El mismo candidato de dos saltos había superado las pruebas antes de empaquetar la ISO; no necesitó otra revisión de código. Se preparó una limpieza del registro para retirar la etiqueta manual conservando las otras **10.111 claves activas**, asignación y tamaño. El usuario detuvo Computer Use con Escape antes de aplicarlo al disco invitado. **El disco virtual FE todavía no tiene este parche de nombre automático; la ISO nueva sí.** Modificar una ISO no actualiza una instalación existente. Para FE ya instalado, utilizar la sustitución y limpieza offline con copia de seguridad de [prepare.py](../386-cpu-identification-audit/98fe/automatic-family-patch/prepare.py) e [install.py](../386-cpu-identification-audit/98fe/automatic-family-patch/install.py), con la máquina detenida y verificando de nuevo el origen. Esos scripts dependen de los archivos locales conservados; no escribir sobre el disco de una máquina en ejecución.

### Integración en la ISO y reproducción

La nueva ISO es una copia independiente de la ISO experimental anterior. Conserva el cambio inicial de comprobación de CPU; se sigue iniciando Setup con `/NM` desde el entorno DOS con CD-ROM descrito antes. Estos discos de origen no tenían catálogo de arranque El Torito y esta actualización no añade uno.

El parche está dentro del archivo CAB que extrae Setup. No consiste en añadir una etiqueta al registro ni un archivo suelto de demostración. Los CAB originales utilizan compresión sólida y forman una cadena. Para conservar esos datos, `build_cabinets.py` inserta una carpeta MSZIP independiente entre la primera y la última, y dirige a ella la entrada del archivo seleccionado. Los flujos comprimidos originales, el identificador/índice de la cadena y los enlaces anterior/siguiente permanecen idénticos. Las otras entradas siguen apuntando a su flujo y offset originales. Microsoft `makecab.exe` crea el nuevo flujo MSZIP.

Los CAB sustitutos se añaden al final de la ISO. Las entradas de directorio ISO 9660 y Joliet apuntan a las nuevas ubicaciones, y se actualizan ambos campos de tamaño del volumen. La comparación completa confirma que solo cambian esos campos de metadatos en el área anterior; los CAB antiguos quedan allí como datos sin referencias. Por eso el tamaño y los bytes modificados de la ISO no equivalen a los pocos bytes cambiados de los binarios extraídos.

| Elemento | Valor |
| --- | --- |
| ISO de salida | `Windows 98 FE - 386 automatic CPU detection.iso` |
| SHA256 | `fdf73fa3caf8ecc0ff2a3884281444ed573e4cdeb5cbb2d5a659d46177cd2cfd` |
| Bytes de la ISO | 653,318,144 |
| Bytes cambiados en el área anterior de la ISO | 32 |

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
