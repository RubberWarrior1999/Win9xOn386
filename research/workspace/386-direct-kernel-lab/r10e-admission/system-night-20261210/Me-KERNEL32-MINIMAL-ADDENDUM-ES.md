# Adenda: restauración mínima de los cuerpos nativos de KERNEL32

Me-KERNEL32-minimal-native-window-recipe.json especifica una propuesta más limitada que restaurar toda la DLL: cuatro ventanas de código, 26 bytes, más la actualización del campo checksum. En total cambian 28 valores de byte. El resultado calculado sólo en RAM tiene SHA256 e3dc3d92a2c1ccb98da22c8eb2cbd45d130444017a9b4b1ab32aa9bfde09dd88. No existe una DLL candidata escrita ni una ISO nueva.

Se mantienen tamaño, secciones, permisos, directorios PE, SizeOfImage, recursos y todos los auxiliares originales. Los auxiliares siguen ocupados y no se certifican como libres u obsoletos. La receta elimina los cuatro desvíos públicos hacia ellos en la ruta nativa, pero no borra sus destinos. Los seis bytes NOP posteriores a los desvíos originales no eran ejecutados y no se cuentan como ciclos ahorrados.

La identificación de CPU y GetSystemInfo están fuera de las cuatro ventanas. El inicializador original, sus celdas y la selección por GetWinFlags permanecen byte-idénticos. Con WF_CPU386 correcto, las llamadas públicas ya usan la ruta lenta; no se presume ahorro por operación en el Am386. La propuesta necesita demostrar que las rutas nativas elegidas corresponden a CPU con las instrucciones requeridas. Los negativos con clasificación errónea se conservan.

Los controles locales comparan estados normales y accesos RW/RO/ausentes. No equivalen a certificación de recuperación de Windows: los PC de las operaciones nativas actuales están en auxiliares y se restaurarían a sus direcciones originales. También se conservaron diferencias de fallos sobre pila privada del selector. No se promueve por reducir instrucciones.

La alternativa de restauración completa sigue separada: podría recuperar una página de4096 bytes de archivo e imagen virtual, pero además modifica permisos de .rsrc y elimina auxiliares. Exige comprobar todas sus referencias y efectos de carga. La receta mínima no recupera bytes de archivo ni demuestra reducción del conjunto residente.

Las mediciones del selector aislado no incluyen todo el despacho de la API. Las del worker CompareExchange no incluyen el gateway ni la paginación de Windows. Se requieren frecuencias reales antes de estimar un beneficio acumulado. Strict y las ISO R6e continúan intactas.
