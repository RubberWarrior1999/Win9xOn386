# Windows 98 FE en un 386: prueba del instalador

## Instancia de 86Box 7.0

Se preparó `emulator70/86Box.exe`, versión de desarrollo 7.0 alpha build 10294, desde el ZIP oficial ya descargado para otro experimento. Se verificó el SHA-256 del ZIP y que los ejecutables y DLL copiados coinciden con su contenido. Usa el árbol ROM correspondiente a esa versión.

La máquina independiente `vm70/Windows 98 FE - 386 - 86Box 7` conserva una copia de los discos, la configuración y NVR de la máquina FE detenida. La máquina original de 5.2 permanece disponible. La instancia activa de Windows Me no se interrumpió.

El atajo observado en Preferencias → Atajos de teclado es **Ctrl + Mayús + G** para soltar la captura. Se activó Acción → Teclado requiere captura (`kbd_req_capture = 1`). Se probó capturar con un clic y soltar con ese atajo: la barra cambió de «Pulse Control+Mayúsculas+G…» a «Haga click para capturar el ratón». Para enviar teclas al invitado, hacer clic dentro de su pantalla primero.

El instalador gráfico FE volvió a arrancar en 7.0, alcanzando 14 % de la preparación en la última observación. La instalación completa sigue pendiente.

## Resultado verificado

La copia parcheada de Windows 98 FE inició el instalador gráfico en 86Box 5.2 build 8000, con AMD Am386DX a 40 MHz y 32 MB de RAM. Completó «Setup is preparing the Windows 98 Setup Wizard» y llegó a la pantalla «Product Key», esperando que el usuario introduzca la clave de Windows 98. El registro confirmó `version=262154,1998` e `Init:Setup initialization successful.` La instalación completa y el arranque de Windows instalado todavía no están verificados.

La prueba usa una máquina independiente, `vm/Windows 98 FE - 386`, con disco FAT16 de 504 MiB y un disquete DOS de Windows 98 SE para arrancar el instalador FE desde el CD. El sistema que se instala procede del CD FE, no del disquete. La máquina de Windows Me no se modifica.

## Parche

- Original: `../en_windows_98_a_101_rtm.iso`.
- SHA-1 original: `13028dca2d703066728f8a574cfdf2ca79210c58`.
- Copia: `../Windows 98 FE - 386 installer experimental.iso`.
- SHA-256 de la copia: `4193b15ddd12bea023e26b69bfa5baa35234184955d9b8968efcd3f5333dd56c`.
- Archivo interno: `WIN98/W98SETUP.BIN`.
- Cambio: offset `0x2E77`, byte `06` → `02`; offset dentro de la ISO `0x7071677`.

La máscara original comprueba las banderas de CPU 286 y 386 de `GetWinFlags` y rechaza ambas. La máscara nueva conserva el rechazo del 286 y permite el 386. Esta comprobación ocurre antes de procesar los parámetros: `/NM` por sí solo no la evita.

El disquete ejecuta `R:\WIN98\SETUP.EXE /NM /IS /IE C:\MSBATCH.INF`. `/NM` desactiva las comprobaciones posteriores de hardware. El archivo de respuestas no incluye ninguna clave de producto.

Se verificaron ocho casos de la rama original y parcheada con banderas de 286, 386 y dos variantes de 486. La comparación completa de las ISO confirmó exactamente un byte distinto y que la ISO original conserva su hash.

## Abrir la máquina

Ejecutar `emulator/86Box.exe` y abrir `Windows 98 FE - 386` en su administrador. Si ya está ejecutándose, usar su ventana existente. Evitar arrancar dos instancias que usen el mismo disco.

Los detalles reproducibles están en `patch_installer.py`, `reports/installer-patch.json` y `reports/cpu-gate.json`. Los sondeos de memoria y disco son de solo lectura y se limitan a esta máquina.
