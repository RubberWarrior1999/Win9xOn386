# Windows Me en Am386DX: diagnóstico y parches de arranque

Estado al 5 de octubre de 2026: Windows Me llegó al escritorio normal y volvió a él después de un reinicio observado. Se verificaron visualmente iconos, barra de tareas y Propiedades del sistema (Me 4.90.3000, 32 MB). La configuración sigue siendo Am386DX de 40 MHz. Seis registros COM y los dos paquetes Java están reparados y verificados. No reapareció el aviso MSOERT2 en las dos sesiones con el parche. Me queda ejecutándose; Windows 98 FE, cuyo escritorio se verificó antes, está cerrado para priorizar Me. PID 16272. Compatibilidad de todas las aplicaciones y periféricos todavía sin probar.

## Máquina de prueba

- 86Box 7.0, compilación de desarrollo 10294.
- ASUS ISA-386C, Am386DX a 40 MHz, 32 MB, 387 configurado, VGA ISA.
- Copia de diagnóstico: `vm70/Me - 386 - boot diagnosis/disk.img`.
- Instalación original preservada: `vm/install-386-v2/disk.img`.
- El procesador emulado sigue siendo un 386.

## Fallos observados

1. Sin el parche del núcleo, el arranque vuelve a la BIOS y después al menú de recuperación. También ocurre con 86Box 7.0.
2. La pila de excepción conservada después del reinicio contiene EIP `C022D064`, CS `28`, EFLAGS `3002`. En esa dirección está `CMPXCHG [ECX],EDX`, en el objeto 18 de VMM. El 386 carece de esta instrucción.
3. Después de sustituir esa rutina, el arranque supera ese punto y se detiene al inicializar NTKERN. Dos marcos de excepción conservan EIP `C002DBA5`, CS `28`, EFLAGS `246`; allí se encuentra `LOCK XADD [ECX],EAX` en la rutina de incremento de NTKERN.
4. Después de corregir las cinco rutinas interlocked de NTKERN, aparece un error de protección durante su inicialización. Dos marcos de excepción conservan EIP `C002A96E`, CS `28`, EFLAGS `286`, con `LOCK CMPXCHG [EDX],ECX`. Se localizaron cinco fragmentos equivalentes y se sustituyeron conservando las banderas para los saltos condicionales siguientes.
5. Después de esas sustituciones, Windows Me entra en modo gráfico y Setup llega a «Setting up hardware and finalizing settings». Msgsrv32 muestra un error en KERNEL32.DLL. Dos registros EXCEPTION_RECORD en la memoria contienen `STATUS_ILLEGAL_INSTRUCTION`, `C000001D`, dirección `BFF6431F`: `XADD [ECX],EAX` en InterlockedIncrement. KERNEL32 contiene rutas alternativas que llaman a los servicios de NTKERN; se redirigieron cuatro operaciones hacia esas rutas existentes mediante ocho bytes.
6. Con KERNEL32 corregido, ScanDisk muestra un error en SHLWAPI.DLL. Un registro de excepción contiene `C000001D`, dirección `631972B1`, `LOCK CMPXCHG [ECX],EDX`. La función exportada por ordinal, RVA `172A5`, se redirige a un pequeño puente que resuelve y llama a `KERNEL32.InterlockedCompareExchange` mediante los imports ya existentes. Se aplicó `SHLWAPI-386.DLL` al disco y se verificó su lectura posterior. En el nuevo arranque ScanDisk abre su interfaz y avanza en la comprobación de C:, con el mensaje de cierre anterior incorrecto.
7. Durante la configuración posterior de hardware aparece «Windows protection error / System halted». La memoria detenida conserva dos marcos de excepción con EIP `C29BED2F`, CS `28`, EFLAGS `292`: `BSWAP EAX`. La secuencia coincide exactamente con `TCPIP.SYS`, RVA `13DAF`, cargado en base `C29AAF80`. Se sustituyeron las 15 instrucciones BSWAP de sus secciones ejecutables por trampolines compatibles con 386.
8. Con BSWAP corregido, el arranque normal encuentra otra excepción 06: `C29D55E0`, «VxD tcpip(01) + 0002A320», llamada desde NDIS. Dos marcos de excepción conservan esa dirección, CS `28`, EFLAGS `246`, con `LOCK XADD [ECX],EAX`. Es el mismo TCPIP.SYS, RVA `2A660`: el mensaje usa su registro como VxD. Se sustituyen sus nueve instrucciones LOCK XADD por suma e intercambio protegidos con CLI, restaurando IF y las banderas del resultado.

## Cambios aplicados a la copia

- SQLOLEDB.DLL: el helper RVA 1D1E que falla en 75371D2B se redirige a KERNEL32.InterlockedCompareExchange, usando imports existentes y 168 bytes en relleno de .text. Conserva el tamaño del archivo, la pila stdcall y los registros no volátiles. Sin imports ni reubicaciones nuevas. Es la undécima etapa de parche de CPU.
- Registro de componentes interrumpidos: se instala REGFIX.EXE, un PE32 para 386 de 13.312 bytes, en la raíz de la copia. WIN.INI ejecuta ese archivo al cargar el entorno de Windows. Inicializa OLE y llama a DllRegisterServer de MSXML, MSADO15, MSDASQL y SQLOLEDB; registra checkpoints y HRESULT en REGFIX.BIN. Si los cuatro devuelven S_OK, restaura la entrada run vacía. Ocho pruebas verifican éxito y fallos de carga/export/registro/inicialización. No sustituye ni omite registros: los repite para comprobar el resultado. Copia previa completa `disk-before-registration-repair.img` y archivos WIN.INI anterior/posterior conservados.

- ODBC32.DLL: se sustituyen catorce LOCK CMPXCHG por trampolines hacia un puente común que llama a KERNEL32.InterlockedCompareExchange y reconstruye las banderas de CMPXCHG comparando el acumulador original con el valor devuelto. Todos los registros se preservan. En RVA 2D325 se desplaza el MOV EDX,[EBP-8] anterior para conservar el destino de otro salto corto en 2D329; el MOV absoluto siguiente y su reubicación permanecen en su sitio. Código añadido: 346 bytes en relleno de .text, sin imports ni reubicaciones nuevos y sin cambiar el tamaño del archivo.

- MSDART32.DLL: dos LOCK CMPXCHG inline, RVA 18A3 y 1EF2, se sustituyen por llamadas a InterlockedCompareExchange de KERNEL32. Cada puente preserva ECX, EDX y EBX y repite el TEST/CMP desplazado; las decisiones de las ramas posteriores conservan sus banderas. Se usan imports existentes, relleno de .text y cálculo de base por call/pop; no se añaden reubicaciones ni imports. El archivo conserva sus 24.848 bytes.

- MSXML.DLL: los helpers RVA D5F6 y D608, que ejecutaban CMPXCHG y XADD, se redirigen a InterlockedCompareExchange e InterlockedExchangeAdd mediante GetModuleHandleA/GetProcAddress existentes. Los puentes calculan la base real por call/pop, preservan EBX y la pila stdcall, y ocupan relleno de .text. Se amplía solo el tamaño virtual dentro de la sección ya asignada. No se añaden imports ni reubicaciones; el archivo conserva sus 528.384 bytes.

- VMM: sustitución de la rutina de comparación e intercambio por instrucciones disponibles en 386.
- NTKERN: sustitución de cinco rutinas relacionadas de intercambio, decremento, incremento, comparación e intercambio, y suma con intercambio.
- NTKERN: sustitución de cinco fragmentos de comparación e intercambio dentro de otras funciones.
- KERNEL32.DLL: cuatro saltos cortos dirigen los caminos rápidos de incremento, decremento, comparación e intercambio, y suma con intercambio a sus caminos VxD existentes. No se introducen instrucciones privilegiadas en código de usuario.
- SHLWAPI.DLL: puente sin nuevas reubicaciones, construido dentro del relleno de la sección ejecutable existente. El archivo conserva su tamaño. El puente restaura los registros no volátiles y la pila según la convención de la API de Windows.
- Los caminos alternativos de KERNEL32 llaman a los servicios NTKERN `2A0059`, `2A005A` y `2A005B` mediante el puente VxD existente. El tamaño de la DLL, las secciones y las reubicaciones no cambian; los cuatro destinos de los saltos se comprobaron mediante desensamblado.
- Las rutinas protegen la operación frente a interrupciones en esta máquina con una CPU y restauran IF. Las pruebas comparan registros generales, memoria y EFLAGS con la rutina original.
- Los saltos y rutinas nuevas quedan dentro de los mismos objetos ejecutables. Se amplía el tamaño virtual dentro de las páginas ya existentes; no se añaden referencias absolutas ni entradas de reubicación.
- VMM32.VXD se descomprime a W3 y se vuelve a comprimir a W4 mediante las funciones de conversión de patcher9x 0.9.91. No se aplican los parches de CPU modernas incluidos en esa herramienta.
- El archivo W4 final tiene 1.121.357 bytes; SHA-256 `e50edfe9aa1a3db9fd230ebccd0883e79d0ea36817353ef71551439c50796fca`.

## Validación

- SQLOLEDB: FAULTLOG registra C000001D, 75371D2B, LOCK CMPXCHG [ESI],ECX, durante su autorregistro. El DLL solo contiene ese uso en sus secciones ejecutables. Se pasan 832 pruebas de contrato de API en dos bases con límites/aleatorios y se verifican 26.356 destinos de salto/llamada sin entradas en los bytes sustituidos. SHA-256 `b60c72fb3a58600be2f2eefbaf2a91bfebfa4a224c40414628c3e0c2824e51c8`, lectura del disco verificada. Copia completa previa `disk-before-sqloledb-patch.img`.
- La segunda versión de REGFIX incluye SQLOLEDB y un encabezado DOS convencional. SHA-256 `84fe68226d3aedbb1d41795352a82d2888bdca5cea008bdb60746566565d3e15`, lectura posterior verificada. El éxito se verifica con el HRESULT documentado por [Microsoft DllRegisterServer](https://learn.microsoft.com/en-us/windows/win32/api/olectl/nf-olectl-dllregisterserver). El uso de WIN.INI run corresponde al arranque de Windows 9x, documentado en [Microsoft KB 156126, copia archivada](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/156/126.HTM).

- ODBC32: la memoria contiene C000001D en 1F7D385D y FAULTLOG confirma LOCK CMPXCHG [ESI],ECX. Setup estaba registrando `C:\PROGRA~1\COMMON~1\System\oledb~1\msdasql.dll`. Se comparan 14.336 casos en 14 sitios, dos bases y dos estados de IF/DF: todos los registros, las banderas, la memoria y la pila activa coinciden con las instrucciones originales. Se revisan 13.536 destinos de saltos/llamadas; ninguno apunta al interior de los fragmentos reemplazados. SHA-256 nuevo `fa2b176b3c438a59eed8e95c2a8cc31412c2fb47ef769969084727d5af460dfe`. Copia completa previa `disk-before-odbc-patch.img`, escritura y lectura posterior verificadas.
- Tras MSDART32, Setup completó registros de ADO, MSADC y OLE DB posteriores, hasta encontrar ODBC32. La entrada interrumpida de MSADO15.DLL no se repitió en ese arranque; su inscripción concreta debe comprobarse/repetirse antes de considerar la instalación completamente reparada. También queda pendiente comprobar MSDASQL.DLL tras el parche de ODBC32. No se declara terminado Setup ni verificado el escritorio.

- MSDART32: Regsvr32 muestra «MSDART32.DLL» al registrar `C:\PROGRA~1\COMMON~1\System\ado\msado15.dll`. La memoria conserva C000001D en 79CD18A3 y FAULTLOG confirma los bytes F0 0F B1 0E. Se verifican 6.656 casos, dos sitios, dos bases, cuatro estados de banderas, igualdad/desigualdad/límites/aleatorios: todos los registros, memoria, pila activa y EFLAGS después de TEST/CMP. Se revisan 365 destinos de saltos/llamadas y todas las reubicaciones, sin referencias a instrucciones desplazadas. SHA-256 nuevo `652f7832c6a54a9ab0c25cdd7bc2f67afdd9094a9140e46509c117a102c3ed63`. Escritura FAT16 y lectura posterior verificadas; copia completa previa `disk-before-msdart-patch.img`.
- La nueva ejecución avanzó más allá de RunOnceEx y volvió a configurar Panel de control, programas, ayuda y ADO. Esto demuestra progreso posterior al fallo de MSXML, aunque la instalación y el escritorio siguen sin verificarse. La prueba después de MSDART32 se reinició en modo normal, PID 22820, con la novena etapa aplicada.

- MSXML: el registro C000001D en RAM física 1C91E20 señala 77BED602. Coincide con CMPXCHG [ECX],EDX de MSXML.DLL, base preferida 77BE0000. La captura contiene unas 876 excepciones secundarias C0000005 en el filtro MSVCRT40 77F192E0 y una excepción final C00000FD. SETUPLOG queda esperando `rundll32.exe C:\WINDOWS\SYSTEM\iernonce.dll,RunOnceExProcess`. El error visible de KERNEL32 se trata como consecuencia del fallo inicial.
- MSXML: 1.304 pruebas de contrato de API en dos bases de carga, con límites y valores aleatorios para ambas operaciones. Se comparan retorno, memoria, EBX/ESI/EDI/EBP y pila; se verifica que el resolvedor recibe los nombres y el módulo esperados. Se revisaron 27.970 destinos de saltos/llamadas directos y las reubicaciones, sin referencias internas a los cinco bytes reemplazados. SHA-256 parcheado `fb499b2cd497bbdb1ccbb6a3267d11c76e4f4c27fd560657e51358862a5767ca`. Copia completa previa: `disk-before-msxml-patch.img`. El primer reinicio entra en modo gráfico, completa ScanDisk y presenta «Enter Windows Password». La lectura del disco confirma MSXML parcheado. No hay nuevas entradas en FAULTLOG; SETUPLOG aún termina con RunOnceEx, por lo que no se declara verificada esa operación ni terminada la instalación.

- TCPIP: 8.400 comparaciones de la secuencia original y la sustituta, 15 ubicaciones, 70 valores límite/aleatorios, cuatro estados de banderas y dos bases de carga. Se compara el resultado en registros generales, EFLAGS y memoria, excluyendo cuatro bytes de espacio temporal debajo de ESP. Los trampolines preservan las banderas de BSWAP y ejecutan las instrucciones completas desplazadas. Ninguna instrucción desplazada contiene referencias absolutas reubicables ni saltos relativos. La sección final `.reloc` se amplía y se hace ejecutable y residente; su directorio de reubicaciones conserva exactamente sus bytes y tamaño. El archivo crece de 224.912 a 225.216 bytes, dentro de los clústeres ya asignados. Se verifica el checksum PE y la lectura posterior del disco. Copia previa completa: `disk-before-tcpip-patch.img`.
- TCPIP XADD: 3.600 comparaciones adicionales, nueve ubicaciones, límites/aleatorios, dos estados de IF y dos bases de carga. Se comparan registros, banderas y memoria; se excluye el espacio temporal de hasta 12 bytes debajo de la pila, conservando la comparación de cualquier PUSH desplazado que deje un valor activo en la pila. La última sustitución desplaza un PUSH de dirección absoluta: su entrada HIGHLOW se mueve de RVA `2A665` a `37146`, conservando todas las otras reubicaciones. El directorio de reubicaciones recibe un bloque de 12 bytes dentro de su relleno previo. Se comprobaron 13.881 saltos/llamadas directos sin destinos dentro de las instrucciones desplazadas. El archivo final ocupa 225.632 bytes, SHA-256 `8f63dccd0a57aed5301c6b6924cdf850cc6d1c5ddfa4322c0c6510c55e9279fe`. Lectura del disco verificada. Copia previa completa: `disk-before-tcpip-atomics-patch.img`.
- Para repetir la prueba sin entrada física, se configuró en la copia MSDOS.SYS con BootMenuDefault=1, BootMenuDelay=3, BootSafe=0 y BootWarn=0, conservando sus atributos y tamaño. Se conserva el archivo anterior. Referencia: [Microsoft KB Q118579, copia archivada](https://ftp.zx.net.nz/pub/archive/ftp.microsoft.com/MISC/KB/en-us/118/579.HTM). El modo seguro ya alcanzó la interfaz gráfica, pero Setup solicita modo normal para detectar dispositivos.
- VMM: 832 casos comparados con Unicorn.
- NTKERN: 4.160 casos comparados con Unicorn.
- Fragmentos inline de NTKERN: 4.160 casos adicionales. Total: 9.152 pruebas de equivalencia de las sustituciones.
- SHLWAPI: 832 pruebas de contrato de API, con datos límite y aleatorios y dos bases de carga distintas. Se compara el valor de retorno, memoria, registros no volátiles y pila. Las banderas aritméticas y registros volátiles siguen el contrato de la API llamada.
- Validación real en Am386DX: se superan el reinicio inicial, los dos errores de protección de NTKERN, el fallo de Msgsrv32 en KERNEL32 y el fallo de ScanDisk en SHLWAPI. ScanDisk terminó y Setup continúa inicializando su base de controladores en «Setting up Hardware». No se ha comprobado todavía el escritorio ni un reinicio posterior con la instalación terminada.
- Casos de igualdad, desigualdad, límites enteros, datos aleatorios y ambos estados de IF.
- La conversión W3 → W4 → W3 conserva exactamente los bytes del contenedor parcheado, comprobado por SHA-256.
- Escritura FAT16 verificada mediante lectura posterior del archivo. El primer parche necesitó nueve clústeres adicionales; el segundo aprovecha esa cadena existente.
- Copias previas: `disk-before-runtime-patch.img`, `disk-before-ntkern-patch.img` y `disk-before-inline-patch.img`, dentro de la máquina de diagnóstico.
- Estos resultados verifican las sustituciones locales; no demuestran compatibilidad completa de Windows Me con 386.

## Evidencia y reproducción

- `86box70-unpatched-cmpxchg/`: traza y memoria del reinicio sin el parche de VMM.
- `86box70-after-vmm-patch/`: traza del arranque con el primer parche.
- `post-cmpxchg-live/`: memoria del segundo fallo y `saved-fault-candidates.json`.
- `86box70-after-ntkern-helpers/` y `post-ntkern-live/`: evidencia del tercer fallo.
- `86box70-after-vmm-ntkern-all/` y `kernel32-fault-live/`: evidencia del arranque gráfico y del fallo de KERNEL32.
- `runtime-patch/kernel32-dispatch-patch.json` y `runtime-patch/disk-kernel32-patch.json`: cambios de KERNEL32 y lectura posterior verificada. El original extraído sigue conservado. SHA-256 del DLL parcheado: `ac9bf4fc4f6d03e1ccc1f0a9293b3e5d196aa9d8bad825629ab533f65e804a25`.
- `runtime-patch/cmpxchg-patch.json`, `runtime-patch/ntkern-atomics-patch.json` y `runtime-patch/ntkern-inline-patch.json`: ubicaciones, bytes y pruebas.
- Scripts en la raíz del proyecto: `patch_runtime_cmpxchg70.py`, `patch_ntkern_atomics70.py`, `install_runtime_patch70.py`, `trace_boot70.py`.

La comprobación en modo seguro alcanzó la interfaz gráfica y mostró el aviso de que Setup necesita modo normal. El arranque normal automático con todos los parches completó ScanDisk y volvió a configurar hardware/Plug and Play, superando los fallos documentados de TCP/IP. La traza de CPU se detuvo para dejar continuar la instalación. Falta comprobar la terminación completa y el escritorio. Ctrl+Mayús+G libera la captura en esta compilación de 86Box.


Actualización de MSXML: se deja solo Me en ejecución en el primer diálogo de inicio de Windows. El original se volvió a comprobar por SHA-256 y conserva su contenido. La octava etapa se conserva en `runtime-patch/msxml-atomics-patch.json`, `runtime-patch/disk-msxml-patch.json` y `after-msxml70/`. Falta intervención del usuario en el cuadro de autenticación para continuar la validación real.


## Etapa MTXDM y registro Oracle

Regsvr32 mostr� MTXDM.DLL durante el registro de MSORCL32.DLL. La captura conserv� C000001D en 69A25E1D, LOCK CMPXCHG [ECX],EDX. Se sustituyeron los doce sitios RVA 5D5B, 5DBE, 5E1D, 5E61, 5EBA, 5EE2, 5F01, 5F4F, 5F90, 5FAF, 6026 y 6073. El puente com�n ocupa relleno de .text y los trampolines relleno de .reloc; esta �ltima secci�n se hace ejecutable y residente. El directorio de reubicaciones conserva exactamente sus bytes y tama�o, sin imports nuevos ni crecimiento de archivo.

Se compararon 12.288 casos, doce sitios, dos bases y dos estados de banderas, conservando registros, banderas, memoria y pila activa. Se revisaron 1.135 saltos/llamadas directos y las reubicaciones. SHA-256: 6e5d9040d7a9c824bfa546064bcee291de2bf4258d3e4b9a02cc620e9fe3ac71. Copia completa previa: disk-before-mtxdm-patch.img.

REGFIX incluye ahora cinco componentes, a�adiendo C:\WINDOWS\SYSTEM\MSORCL32.DLL. Nueve pruebas de flujo pasan; el ejecutable conserva sus 13.312 bytes y el disco se verific� despu�s de escribir. SHA-256: 0b7732cce00db9d6820de7416bbfa13a193eea5a2434d7708ea61995f494a8a1. La validaci�n real sigue pendiente mientras Setup contin�a.


## Final de la configuraci�n y prueba de fecha

Setup complet� los registros posteriores a MTXDM y sus migraciones PostRunOnce. La importaci�n WMI finaliz� en 332,740 segundos del invitado y cre� un repositorio de 2.146.275 bytes. Sus avisos 80041003/80041002 quedan pendientes de una consulta funcional; no impidieron continuar. Setup pidi� un reinicio autom�tico de 15 segundos y el siguiente arranque alcanz� el modo gr�fico y termin� otra barra de ajustes.

Despu�s, la pantalla qued� gris. La primera captura no mostró los registros de excepciones anteriores; 400 muestras de CPU repartieron la ejecuci�n entre código del núcleo, KERNEL32 y SETUPAPI, con un m�ximo de cuatro repeticiones de una direcci�n. Una captura ubic� c�digo en MSASN1.DLL. Esto descarta un bucle concentrado en esa �nica instrucci�n durante el muestreo, pero no verifica el escritorio. La lectura confirm� todos los parches y 57,28 MiB libres, con un archivo de intercambio de 24 MiB.

SFPLOG.TXT registra dos rechazos de system.cat por certificado no confiable con fecha del invitado 2026-10-05. El cat�logo conserva un firmante v�lido entre julio de 1999 y julio de 2000, una CA intermedia hasta octubre de 2005, una ra�z hasta diciembre de 2020 y una CA de sellado de tiempo hasta enero de 2004. Se cambia solo el RTC de la copia a 2000-06-15 12:00, con sincronizaci�n desactivada; la fecha NO se ha probado todav�a como causa del rechazo. Nuevas marcas FAT de SYSTEM.DAT/USER.DAT confirman la fecha del invitado. Copia completa previa disk-before-rtc-date-fix.img y NVRAM/configuraci�n conservadas en rtc-date-fix70. Se verifica que los dem�s bytes de BIOS siguen intactos.

El uso del RTC persistente con sincronizaci�n desactivada se comprob� en [el c�digo de 86Box nvr_at.c](https://github.com/86Box/86Box/blob/master/src/nvr_at.c). El significado de 80041003 es acceso denegado seg�n [Microsoft WMI Troubleshooting](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-troubleshooting); los avisos no bastan para declarar WMI averiado sin una consulta funcional.


## Inicialización Java y restauración de tarea interrumpida

La lista Close Program mostró Rundll32 y Explorer. La captura de RAM y las estructuras PDB localizaron el comando de Rundll32 para C:\WINDOWS\Java\classes\xmldso4.cab,0,0,0,0,4,282. Los clics y teclas sintéticos no cerraban el diálogo del invitado; se cerró y reinició 86Box desde su interfaz nativa. Se conserva una copia completa disk-before-java-stage-restart.img.

La lectura estructurada CREG verificó 3.879 claves activas de SYSTEM.DAT y 565 de USER.DAT, con comprobación de hashes de nombres. RunOnceEx\910 mantenía MemphisDA9 para dajava.cab y no el paquete XML interrumpido. Se restauró 386XMLRetry con el mismo comando de JavaPkgMgr_Install en los 654 bytes ya asignados a esa clave. El registro utiliza 276 bytes; no se alteraron tamaño de archivo, FAT ni otras claves/valores activos. Se verifica la comparación de todo el árbol y la lectura exacta del disco tras escribirlo, con Me detenido y copia disk-before-xml-task-restore.img.

Los paquetes Java existentes y las tareas posteriores de libreta de direcciones siguen pendientes de verificación funcional. La finalización de DllRegisterServer de los cinco módulos reparados requiere los resultados de REGFIX.BIN. No se considera verificado el escritorio ni terminada toda la instalación.


## Compatibilidad de intercambio atómico en MSJAVA

El análisis de MSJAVA.DLL encontró una rutina real en RVA 0x1860 que intercambia memoria mediante un bucle CMPXCHG (486+). Se sustituye la rutina completa de 18 bytes por intercambio XCHG de memoria, admitido en 386. Se conservan EAX, ECX, EDX, registros no volátiles, limpieza de pila y banderas finales de la comparación exitosa. 8.256 casos pasan en Unicorn, incluyendo bordes y valores aleatorios. Tamaño 954.368 bytes, sin cambios de importaciones, exportaciones ni reubicaciones. SHA-256 bba37b68a307e3394b1d16c2934da75e37791daca1e0c2bbea24f102c3d7e266. Copia completa disk-before-msjava-patch.img y verificación exacta tras escritura.

La rutina contiene dos CPUID en otra función, que se dejan intactos hasta verificar su guardia y uso efectivo. El cambio de MSJAVA es preventivo de una incompatibilidad cierta de la rutina; no se afirma que esa instrucción haya causado la pantalla gris anterior. El resultado funcional de Java queda pendiente de observar sus claves/paquetes registrados y terminar RunOnceEx.


## Reparación previa a Explorer por Class not registered

Después de ScanDisk y la tarea XML restaurada se observó el error concreto del paquete dajava.cab: Class not registered. El comando de Rundll32 se confirmó leyendo sus campos separados por NUL (JavaPkgMgr_Install y la ruta dajava.cab), mientras otra muestra ejecutaba StMgr.exe. No se afirma que StMgr cause el fallo. Tres capturas posteriores no muestran los registros de excepciones examinados; no es prueba de ausencia de cualquier fallo.

El ayudante de registro anterior estaba en WIN.INI run, que Explorer ejecuta después de RunOnceEx; por ello no llegaba a reparar las clases antes del error. Se instala C:\REGFIX.EXE temporalmente como shell en SYSTEM.INI, sin cambiar FAT, con archivo PE del mismo tamaño y copia completa disk-before-registration-shell-repair.img. El ayudante registra MSXML, MSADO15, MSDASQL, SQLOLEDB, MSORCL32 y MSJAVA. Solo si todos devuelven S_OK ejecuta secuencialmente JavaPkgMgr_Install de XMLDSO4 y DAJAVA. La devolución de esta función no se interpreta como HRESULT: se verifican valores Path no vacíos para las cuatro namespaces com.ms.xml (dso, om, parser, util) y dos com.ms.dxmedia (raíz y rawcom), según los manifiestos OSD originales extraídos de los CAB.

Quince pruebas de flujo pasan, incluyendo DLL ausente, exportación ausente, HRESULT fallido, namespace no registrado y fallo de apertura del registro de resultados. Después de registrar el resultado, el ayudante devuelve SYSTEM.INI shell=Explorer.exe, vacía WIN.INI run y lanza Explorer. También restaura el arranque normal si no puede abrir REGFIX.BIN. Los cambios se verifican por lectura exacta del disco; el programa requiere la prueba real en Me.

Etapas Java en REGFIX.BIN: 10 llamada, 11 devolución sin HRESULT, 12 resultado de validación de namespaces (0 correcto). COMPLETE etapa 9 debe resultar 0; se verifican además ZIP reales, shell normal y escritorio. Hash del ayudante af426da7bdaf2358a6af1acb1c4a1508bbab35a3f2dd0c80df22826cdb10bec6, 13.312 bytes.


## Resultado real del reparador con búsqueda de dependencias corregida

El primer intento registró cinco DLL con S_OK y falló al cargar MSDASQL con error 1157. MSDATL2.DLL estaba junto a MSDASQL; no faltaba físicamente. El ayudante se cambió a LoadLibraryExA con ruta absoluta, HANDLE nulo y LOAD_WITH_ALTERED_SEARCH_PATH (8), cuya exportación se verificó en el KERNEL32 instalado. Quince pruebas de flujo incluyen estos tres argumentos. Se conserva el disco anterior en disk-before-registration-search-path-fix.img y se verifican por lectura exacta los archivos modificados.

Referencia: https://learn.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibraryexa


Últimos checkpoints: [{"target": "C:\\WINDOWS\\SYSTEM\\MSXML.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\PROGRA~1\\COMMON~1\\SYSTEM\\ADO\\MSADO15.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\PROGRA~1\\COMMON~1\\SYSTEM\\OLEDB~1\\MSDASQL.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\PROGRA~1\\COMMON~1\\SYSTEM\\OLEDB~1\\SQLOLEDB.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\WINDOWS\\SYSTEM\\MSORCL32.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\WINDOWS\\SYSTEM\\MSJAVA.DLL", "stage": 3, "result": "0x0"}, {"target": "JAVA:XMLDSO4", "stage": 12, "result": "0x0"}, {"target": "JAVA:DAJAVA", "stage": 10, "result": "0x0"}].


Últimos checkpoints: [{"target": "C:\\WINDOWS\\SYSTEM\\MSXML.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\PROGRA~1\\COMMON~1\\SYSTEM\\ADO\\MSADO15.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\PROGRA~1\\COMMON~1\\SYSTEM\\OLEDB~1\\MSDASQL.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\PROGRA~1\\COMMON~1\\SYSTEM\\OLEDB~1\\SQLOLEDB.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\WINDOWS\\SYSTEM\\MSORCL32.DLL", "stage": 3, "result": "0x0"}, {"target": "C:\\WINDOWS\\SYSTEM\\MSJAVA.DLL", "stage": 3, "result": "0x0"}, {"target": "JAVA:XMLDSO4", "stage": 12, "result": "0x0"}, {"target": "JAVA:DAJAVA", "stage": 12, "result": "0x0"}, {"target": "COMPLETE", "stage": 9, "result": "0x0"}].


## Explorer después de la reparación COM/Java

En el disco se verificaron las seis namespaces y los ZIP PBVNHZBZ (48 entradas XML) y U331VRFJ (169 entradas DirectAnimation), sin error CRC. SYSTEM.INI volvió a shell=Explorer.exe y WIN.INI run quedó vacío. Se conserva disk-after-com-java-success.img.

FAULTLOG y captura de RAM muestran C0000005 en 78A24FFC, MSOERT2 RVA4FFC. La instrucción es MOV EAX,[78A2F484], compatible con 386; la pila retorna a DllMain durante DLL_PROCESS_DETACH. Es posible que sea un error secundario del cierre y no se atribuye a CPU todavía. No se modifica MSOERT2. Se repite un arranque normal sin cargar el reparador y se capturan primeros registros de excepción de manera de solo lectura.


## Arranque normal después de la reparación

El arranque normal usa shell=Explorer.exe y WIN.INI run vacío. ScanDisk terminó. Se leyó el PDB activo de Explorer; posteriormente el PDB de grpconv.exe, ocupado en análisis de texto con delimitadores INI y E/S, y después dlimport.exe. Hay un PDB de Rundll32 con C:\WINDOWS\INF\wmp.inf. Esto demuestra avance entre tareas: no se trata de una pantalla gris estática sin trabajo. En la primera observación de 360 segundos se capturaron dos C0000005 de rutinas KERNEL32 durante carga; no se observaron C000001D ni MSOERT2. La observación siguiente de 180 segundos no encontró registros de excepción candidatos. Son observaciones de muestras, no garantía de ausencia de cualquier excepción. Escritorio y reinicio completo siguen pendientes.


## MSOERT2 y primer escritorio normal verificado

El fallo C0000005 en MSOERT2.DLL, RVA 4FFC, se reprodujo en Explorer y después en Rundll32 durante la primera sesión normal. La instrucción MOV de cinco bytes cruza un límite de página; el registro de excepción informa FFFFFFFF aunque el operando apunta a datos del propio módulo. Esto motivó una hipótesis de fallo al obtener los bytes de la instrucción; la causa interna del emulador todavía no se ha demostrado.

Se trasladó el bloque de 26 bytes de RVA 4FEF a relleno ejecutable en E0A0, conservando ambas lecturas, comparaciones y destinos de salto. Se movieron las dos reubicaciones correspondientes y se conservan tamaño, imports y exports. Pasaron 8.624 comparaciones de registros, banderas y destinos de salto, incluyendo carga en una base distinta. Hay copia completa previa disk-before-msoert2-page-boundary.img y lectura posterior verificada. SHA-256: 56f82e0b988d227887ceb45642e882cd758c1a89bb00772e0eb73c2f2ef0f979.

El primer arranque con el parche llegó al escritorio y mostró Propiedades del sistema. El control de integridad confirmó los doce archivos comprobados. El arranque usa shell=Explorer.exe y WIN.INI run vacío; REGFIX.EXE se conserva en disco pero no se ejecuta automáticamente. Después se observó la transición del escritorio a la pantalla de Me, la carga de Explorer y un segundo escritorio completo. El reinicio queda verificado; no se observó un aviso MSOERT2 en ninguna de las dos sesiones parcheadas.


La observación inicial de 120 segundos tomó 128 muestras de RAM. Encontró dos registros candidatos de acceso inválido en KERNEL32, ambos ya presentes en la primera muestra, sin un registro candidato MSOERT2. Esto no equivale a garantizar ausencia de cualquier excepción interna. Las verificaciones concluyentes son el escritorio visible, Propiedades del sistema y el retorno al escritorio tras el reinicio.


La observación inicial de 120 segundos tomó 128 muestras de RAM. Encontró dos registros candidatos de acceso inválido en KERNEL32, ambos ya presentes en la primera muestra, sin un registro candidato MSOERT2. Esto no equivale a garantizar ausencia de cualquier excepción interna. Las verificaciones concluyentes son el escritorio visible, Propiedades del sistema y el retorno al escritorio tras el reinicio.
