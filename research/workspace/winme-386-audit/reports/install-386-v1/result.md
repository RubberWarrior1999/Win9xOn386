# Windows Me en 386: instalación completa, intento 1

Estado: **pendiente de clave de producto**. No se ha completado la instalación ni se ha probado el arranque de Windows Me instalado.

86Box 5.2, ASUS 386, Am386DX 40 MHz, 32 MB, VGA, disco FAT16 separado de 528482304 bytes. Se usa el ISO experimental que permite al 386 superar el rechazo inicial. La CPU emulada permanece como 386.

El instalador se ejecutó con `/NM /IS /IE C:\MSBATCH.INF`, con un archivo de respuestas sin clave de producto. Superó la preparación del asistente y llegó a **Windows Product Key**. No se observó otro error de CPU hasta ese punto. Captura: `product-key-prompt.png`.

El intento usa `C:\Users\user\Downloads\winme-386-audit\vm\install-386-v1`, independiente de la VM que comprobó la pantalla de bienvenida. Su MBR inicial arranca el disquete DOS; cuando Setup escriba un sector de arranque real en la partición, arrancará desde el disco duro. Este segundo camino todavía no se ha probado.

La instancia de prueba se detuvo tras capturar la pantalla de clave para evitar consumir recursos mientras falta ese dato. Se conservaron el disco, el disquete, la configuración y las evidencias. El archivo de respuestas aún no contiene ninguna clave.
