# Windows Me en 386: segundo intento

Resultado: el asistente gráfico llega a **Welcome to Windows Me Setup** en un Am386DX de 40 MHz con 32 MB de RAM, en 86Box 5.2. La instalación completa y el arranque de Windows Me instalado todavía no están comprobados.

El ISO original permanece intacto. Se creó `C:\Users\user\Downloads\Windows Me - 386 installer experimental.iso` con un único byte modificado: en `WIN9X\W9XSETUP.BIN`, offset `0x3423`, la máscara del rechazo inicial cambia de `06` a `02`. Permite superar ese rechazo al 386 y conserva el del 286. No cambia la CPU emulada ni modifica el sistema operativo que se instalaría.

La prueba arranca desde un disquete DOS con controlador de CD-ROM y ejecuta `R:\WIN9X\SETUP.EXE /NM /IS`. El ISO no tiene arranque El Torito. El instalador detecta `GetWinFlags = 0x15`, que incluye el indicador de CPU 386, y procesa `/NM`, dejando la comprobación opcional de hardware desactivada.

El parche se verificó con ocho pruebas de ejecución de la rama para 286, 386 y 486. La comparación del ISO confirma una sola diferencia de un byte. SHA-256 del ISO experimental: `d81be503ee4340e105498a68e8e3ab06e86c2f6ce3a7c13f87e57585b565de0e`.

Captura: `guest-screen-0.png`, obtenida leyendo el búfer gráfico del invitado de la instancia de prueba, sin modificar la memoria del proceso.

Para repetir: abrir `C:\Users\user\Downloads\winme-386-audit\vm\setup-386-v1\Start test.cmd`. Esta VM usa un disco de prueba separado y el ISO experimental. El arranque ejecuta automáticamente el instalador hasta la bienvenida. A partir de ahí el asistente requiere interacción.
