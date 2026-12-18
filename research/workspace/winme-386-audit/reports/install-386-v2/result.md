# Segundo intento de instalación en 386

El usuario confirmó que el intento anterior se reinicia espontáneamente después de introducir la clave. El primer intento queda conservado en `vm/install-386-v1`; no se formateó ni reutilizó su disco.

Se creó `vm/install-386-v2` con un disco FAT16 vacío, el MBR de recuperación ya verificado y la misma configuración Am386DX de 40 MHz, 32 MB de RAM y el mismo ISO experimental. La clave facilitada por el usuario se incorporó al archivo de respuestas local, sin reproducirla en este informe.

Se inició la VM desde el administrador visible de 86Box. Se activó un muestreo de CPU de solo lectura para detectar el cambio de estado del mini-Windows al estado de reinicio. El cambio ordinario entre modo protegido y real para llamadas de DOS/BIOS no cuenta como reinicio. El muestreo puede omitir excepciones muy breves y no determina por sí solo su causa.

Estado observado: el asistente procesó la clave del archivo de respuestas, completó las comprobaciones de componentes y espacio, eligió la instalación compacta y llegó a la fase Copying Windows files con 4 % de progreso. No se repitió el reinicio inmediato después de la clave durante este intento. La VM quedó abierta y continuando la copia.

Esto permite descartar un rechazo incondicional de esa clave en esta configuración, pero no identifica la causa del fallo del disco anterior. Tampoco demuestra que la copia vaya a finalizar ni que el Windows Me instalado pueda arrancar en el 386. Esas etapas siguen pendientes.

El usuario informó después del avance al 10 %. La pantalla confirmó Copying Windows files, 10 %, con una estimación de 88 minutos. Dos muestras mostraron ejecución en el helper de desplazamiento de SETUPX.DLL (1027:0DFA) y su llamador CRC (0F67:0251), con índices de búfer diferentes. No se observó una excepción en esas muestras. El invitado sigue ejecutando la verificación; esto no garantiza que vaya a terminar ni excluye un fallo posterior. El disco tenía 347578368 bytes libres y todavía no había concluido la instalación.
