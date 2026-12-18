# Investigación del 10 % de copia

El usuario introdujo la clave y avanzó hasta Copying files, 10 %. La ventana estimaba 88 minutos restantes. El disco había dejado de escribir, pero el invitado seguía trabajando.

Tres muestras de CPU mostraron código ejecutándose en `SETUPX.DLL`, selector `1027`, offsets `DF4`, `DF8` y `DFE`, con registros e índices diferentes. Al leer la pila y validar los descriptores de segmentos se identificó el llamador `0F67:0245`, que calcula un CRC de cada byte mediante una función de desplazamiento de 32 bits implementada con un bucle de instrucciones de 16 bits. El búfer de entrada coincidía con el archivo original `WIN_21.CAB`, a partir del offset `0x730000`, dentro de un archivo de 8192000 bytes.

Esto demuestra actividad de verificación en ese momento; la ausencia de escrituras no demostraba un bloqueo de CPU. No se observó una instrucción inválida ni un rechazo del 386 durante estas muestras.

Después se observó un reinicio y el mensaje `Invalid system disk`. El usuario confirmó posteriormente otro reinicio espontáneo al volver a introducir la misma clave tras recuperar el arranque. La causa técnica sigue sin identificarse. La instalación no había escrito `IO.SYS`; la carpeta WINDOWS seguía conteniendo principalmente directorios. No era un Windows Me instalado y arrancable.

Se corrigió el MBR de la VM de prueba para arrancar desde el disquete mientras no exista un `IO.SYS` con datos en la raíz. Antes usaba el cambio del sector de arranque como indicador, pero Setup escribe ese sector antes de terminar la copia. Se guardó el sector original y se conservaron la tabla de particiones y el sistema de archivos. Dos pruebas de ejecución verifican las rutas con y sin IO.SYS. No se modificó el algoritmo CRC ni la CPU emulada.

La recuperación se comprobó en la VM visible: arrancó el disquete, volvió a ejecutar Setup, terminó la preparación del asistente y llegó de nuevo a Windows Product Key. Se dejó abierta para que el usuario introduzca la clave. La instalación completa y el arranque de Windows Me siguen pendientes.
